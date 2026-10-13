# Differential run: `fight_events`

| | |
|---|---|
| Scenario | `fight_events` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git e49675f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 741 |
| Steps | 1655, 10629 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Brawlo | 13 / 13 |  | telnet |
| 7 | Brawlo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Pardner | 13 / 13 |  | telnet |
| 9 | Pardner: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 141000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: transfer Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Pardner: follow Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Brawlo: group Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Brawlo: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Pardner: autoassist | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: rngseed 141001 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Brawlo: up | 1 (prompt) / 1 (prompt) |  | same |
| 22 | step 11 | 11 / 11 |  | same |
| 23 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 132 / 132 | same |
| 24 | step 11 | 11 / 11 |  | same |
| 25 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 263 / 263 | same |
| 26 | step 11 | 11 / 11 |  | same |
| 27 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 377 / 377 | same |
| 28 | step 11 | 11 / 11 |  | same |
| 29 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 405 / 405 | same |
| 30 | step 11 | 11 / 11 |  | same |
| 31 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 543 / 543 | same |
| 32 | step 11 | 11 / 11 |  | same |
| 33 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 664 / 664 | same |
| 34 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 664 / 664 | same |
| 37 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: rngseed 141002 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Brawlo: up | 1 (prompt) / 1 (prompt) |  | same |
| 51 | step 11 | 11 / 11 |  | same |
| 52 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 149 / 149 | same |
| 53 | step 11 | 11 / 11 |  | same |
| 54 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 181 / 181 | same |
| 55 | step 11 | 11 / 11 |  | same |
| 56 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 297 / 297 | same |
| 57 | step 11 | 11 / 11 |  | same |
| 58 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 417 / 417 | same |
| 59 | step 11 | 11 / 11 |  | same |
| 60 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 533 / 533 | same |
| 61 | step 11 | 11 / 11 |  | same |
| 62 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 554 / 554 | same |
| 63 | step 11 | 11 / 11 |  | same |
| 64 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 679 / 679 | same |
| 65 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 679 / 679 | same |
| 68 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: rngseed 141003 | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Brawlo: up | 1 (prompt) / 1 (prompt) |  | same |
| 82 | step 11 | 11 / 11 |  | same |
| 83 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 84 | step 11 | 11 / 11 |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 212 / 212 | same |
| 86 | step 11 | 11 / 11 |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 245 / 245 | same |
| 88 | step 11 | 11 / 11 |  | same |
| 89 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 360 / 360 | same |
| 90 | step 11 | 11 / 11 |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 474 / 474 | same |
| 92 | step 11 | 11 / 11 |  | same |
| 93 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 601 / 601 | same |
| 94 | step 11 | 11 / 11 |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 623 / 623 | same |
| 96 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 710 / 710 | same |
| 99 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: rngseed 141004 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: load mob 3705 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: transfer Pardner 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Pardner: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Brawlo: up | 1 (prompt) / 1 (prompt) |  | same |
| 115 | step 11 | 11 / 11 |  | same |
| 116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 139 / 139 | same |
| 117 | step 11 | 11 / 11 |  | same |
| 118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 262 / 262 | same |
| 119 | step 11 | 11 / 11 |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 367 / 367 | same |
| 121 | step 11 | 11 / 11 |  | same |
| 122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 482 / 482 | same |
| 123 | step 11 | 11 / 11 |  | same |
| 124 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 506 / 506 | same |
| 125 | step 11 | 11 / 11 |  | same |
| 126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 619 / 619 | same |
| 127 | step 11 | 11 / 11 |  | same |
| 128 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 735 / 735 | same |
| 129 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 735 / 735 | same |
| 132 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: advance Brawlo 10 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: set skill Brawlo all 75 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: advance Pardner 10 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: set skill Pardner all 75 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Brawlo: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Brawlo: autosplit | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Brawlo: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: rngseed 141005 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: string char vagabond name foe vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: set char foe gold 37 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: set char foe silver 55 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 161 | step 11 | 11 / 11 |  | same |
| 162 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 245 / 245 | same |
| 163 | step 11 | 11 / 11 |  | same |
| 164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 273 / 273 | same |
| 165 | step 11 | 11 / 11 |  | same |
| 166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 398 / 398 | same |
| 167 | step 11 | 11 / 11 |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 526 / 526 | same |
| 169 | step 11 | 11 / 11 |  | same |
| 170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 652 / 652 | same |
| 171 | step 11 | 11 / 11 |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 696 / 696 | same |
| 173 | step 11 | 11 / 11 |  | same |
| 174 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 824 / 824 | same |
| 175 | step 11 | 11 / 11 |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 961 / 961 | same |
| 177 | step 11 | 11 / 11 |  | same |
| 178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1092 / 1092 | same |
| 179 | step 11 | 11 / 11 |  | same |
| 180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1120 / 1120 | same |
| 181 | step 11 | 11 / 11 |  | same |
| 182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1260 / 1260 | same |
| 183 | step 11 | 11 / 11 |  | same |
| 184 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1377 / 1377 | same |
| 185 | step 11 | 11 / 11 |  | same |
| 186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1501 / 1501 | same |
| 187 | step 11 | 11 / 11 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1519 / 1519 | same |
| 189 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1519 / 1519 | same |
| 191 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Brawlo: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1867 / 1867 | same |
| 203 | Harnessimp: advance Pardner 20 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Brawlo: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Brawlo: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Brawlo: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Brawlo: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: rngseed 141006 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: string char vagabond name foe vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: set char foe gold 37 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: set char foe silver 55 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 218 | step 11 | 11 / 11 |  | same |
| 219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 133 / 133 | same |
| 220 | step 11 | 11 / 11 |  | same |
| 221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 286 / 286 | same |
| 222 | step 11 | 11 / 11 |  | same |
| 223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 328 / 328 | same |
| 224 | step 11 | 11 / 11 |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 454 / 454 | same |
| 226 | step 11 | 11 / 11 |  | same |
| 227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 594 / 594 | same |
| 228 | step 11 | 11 / 11 |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 714 / 714 | same |
| 230 | step 11 | 11 / 11 |  | same |
| 231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 753 / 753 | same |
| 232 | step 11 | 11 / 11 |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 892 / 892 | same |
| 234 | step 11 | 11 / 11 |  | same |
| 235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1027 / 1027 | same |
| 236 | step 11 | 11 / 11 |  | same |
| 237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1168 / 1168 | same |
| 238 | step 11 | 11 / 11 |  | same |
| 239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1204 / 1204 | same |
| 240 | step 11 | 11 / 11 |  | same |
| 241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1331 / 1331 | same |
| 242 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1331 / 1331 | same |
| 244 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Brawlo: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1692 / 1692 | same |
| 256 | Brawlo: autoloot | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Brawlo: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Brawlo: autolist | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: rngseed 141007 | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: load mob 3064 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: string char drunk name foe drunk | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: set char foe gold 37 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: set char foe silver 55 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 268 | step 11 | 11 / 11 |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 243 / 243 | same |
| 270 | step 11 | 11 / 11 |  | same |
| 271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 278 / 278 | same |
| 272 | step 11 | 11 / 11 |  | same |
| 273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 405 / 405 | same |
| 274 | step 11 | 11 / 11 |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 542 / 542 | same |
| 276 | step 11 | 11 / 11 |  | same |
| 277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 672 / 672 | same |
| 278 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 672 / 672 | same |
| 280 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 925 / 925 | same |
| 291 | Brawlo: autogold | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Brawlo: autosac | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Brawlo: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: rngseed 141008 | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: load mob 3701 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: string char blob name foe blob | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 299 | step 11 | 11 / 11 |  | same |
| 300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 131 / 131 | same |
| 301 | step 11 | 11 / 11 |  | same |
| 302 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 164 / 164 | same |
| 303 | step 11 | 11 / 11 |  | same |
| 304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 282 / 282 | same |
| 305 | step 11 | 11 / 11 |  | same |
| 306 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 426 / 426 | same |
| 307 | step 11 | 11 / 11 |  | same |
| 308 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 554 / 554 | same |
| 309 | step 11 | 11 / 11 |  | same |
| 310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 599 / 599 | same |
| 311 | step 11 | 11 / 11 |  | same |
| 312 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 727 / 727 | same |
| 313 | step 11 | 11 / 11 |  | same |
| 314 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 857 / 857 | same |
| 315 | step 11 | 11 / 11 |  | same |
| 316 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 995 / 995 | same |
| 317 | step 11 | 11 / 11 |  | same |
| 318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1039 / 1039 | same |
| 319 | step 11 | 11 / 11 |  | same |
| 320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1169 / 1169 | same |
| 321 | step 11 | 11 / 11 |  | same |
| 322 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1315 / 1315 | same |
| 323 | step 11 | 11 / 11 |  | same |
| 324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1462 / 1462 | same |
| 325 | step 11 | 11 / 11 |  | same |
| 326 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1492 / 1492 | same |
| 327 | step 11 | 11 / 11 |  | same |
| 328 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1615 / 1615 | same |
| 329 | step 11 | 11 / 11 |  | same |
| 330 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1754 / 1754 | same |
| 331 | step 11 | 11 / 11 |  | same |
| 332 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1900 / 1900 | same |
| 333 | step 11 | 11 / 11 |  | same |
| 334 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1928 / 1928 | same |
| 335 | step 11 | 11 / 11 |  | same |
| 336 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2052 / 2052 | same |
| 337 | step 11 | 11 / 11 |  | same |
| 338 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2183 / 2183 | same |
| 339 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2183 / 2183 | same |
| 341 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2538 / 2538 | same |
| 350 | Harnessimp: rngseed 141009 | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: load mob 9512 | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: string char nabil name foe nabil | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 354 | step 11 | 11 / 11 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 356 | step 11 | 11 / 11 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 231 / 231 | same |
| 358 | step 11 | 11 / 11 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 360 | step 11 | 11 / 11 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 489 / 489 | same |
| 362 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 489 / 489 | same |
| 365 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Brawlo: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Pardner: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: rngseed 141010 | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: load mob 3066 | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: load mob 3066 | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: string char cat name foe cat | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 382 | step 11 | 11 / 11 |  | same |
| 383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 465 / 465 | same |
| 384 | step 11 | 11 / 11 |  | same |
| 385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 608 / 608 | same |
| 386 | step 11 | 11 / 11 |  | same |
| 387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 648 / 648 | same |
| 388 | step 11 | 11 / 11 |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 791 / 791 | same |
| 390 | step 11 | 11 / 11 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 900 / 900 | same |
| 392 | step 11 | 11 / 11 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 993 / 993 | same |
| 394 | step 11 | 11 / 11 |  | same |
| 395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 993 / 993 | same |
| 396 | step 11 | 11 / 11 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1097 / 1097 | same |
| 398 | step 11 | 11 / 11 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1187 / 1187 | same |
| 400 | step 11 | 11 / 11 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1280 / 1280 | same |
| 402 | step 11 | 11 / 11 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1280 / 1280 | same |
| 404 | step 11 | 11 / 11 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1382 / 1382 | same |
| 406 | step 11 | 11 / 11 |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1480 / 1480 | same |
| 408 | step 11 | 11 / 11 |  | same |
| 409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1573 / 1573 | same |
| 410 | step 11 | 11 / 11 |  | same |
| 411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1573 / 1573 | same |
| 412 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1573 / 1573 | same |
| 415 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: rngseed 141011 | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 431 | step 11 | 11 / 11 |  | same |
| 432 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 374 / 374 | same |
| 433 | step 11 | 11 / 11 |  | same |
| 434 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 445 / 445 | same |
| 435 | step 11 | 11 / 11 |  | same |
| 436 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 511 / 511 | same |
| 437 | step 11 | 11 / 11 |  | same |
| 438 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 547 / 547 | same |
| 439 | step 11 | 11 / 11 |  | same |
| 440 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 636 / 636 | same |
| 441 | step 11 | 11 / 11 |  | same |
| 442 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 706 / 706 | same |
| 443 | step 11 | 11 / 11 |  | same |
| 444 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 782 / 782 | same |
| 445 | step 11 | 11 / 11 |  | same |
| 446 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 846 / 846 | same |
| 447 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 893 / 893 | same |
| 450 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: rngseed 141012 | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: load mob 3143 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: set char foe hp 200 | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 472 | step 11 | 11 / 11 |  | same |
| 473 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 193 / 193 | same |
| 474 | step 11 | 11 / 11 |  | same |
| 475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 340 / 340 | same |
| 476 | step 11 | 11 / 11 |  | same |
| 477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 387 / 387 | same |
| 478 | step 11 | 11 / 11 |  | same |
| 479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 529 / 529 | same |
| 480 | step 11 | 11 / 11 |  | same |
| 481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 681 / 681 | same |
| 482 | step 11 | 11 / 11 |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 830 / 830 | same |
| 484 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 830 / 830 | same |
| 487 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Brawlo: wimpy | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: rngseed 141013 | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 506 | step 11 | 11 / 11 |  | same |
| 507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 192 / 192 | same |
| 508 | step 11 | 11 / 11 |  | same |
| 509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 244 / 244 | same |
| 510 | step 11 | 11 / 11 |  | same |
| 511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 392 / 392 | same |
| 512 | step 11 | 11 / 11 |  | same |
| 513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 531 / 531 | same |
| 514 | step 11 | 11 / 11 |  | same |
| 515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 689 / 689 | same |
| 516 | step 11 | 11 / 11 |  | same |
| 517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 721 / 721 | same |
| 518 | step 11 | 11 / 11 |  | same |
| 519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 865 / 865 | same |
| 520 | step 11 | 11 / 11 |  | same |
| 521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1013 / 1013 | same |
| 522 | step 11 | 11 / 11 |  | same |
| 523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1159 / 1159 | same |
| 524 | step 11 | 11 / 11 |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1210 / 1210 | same |
| 526 | step 11 | 11 / 11 |  | same |
| 527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1368 / 1368 | same |
| 528 | step 11 | 11 / 11 |  | same |
| 529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1518 / 1518 | same |
| 530 | step 11 | 11 / 11 |  | same |
| 531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1698 / 1698 | same |
| 532 | step 11 | 11 / 11 |  | same |
| 533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1714 / 1714 | same |
| 534 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1821 / 1821 | same |
| 537 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Brawlo: wimpy 0 | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: advance Pardner 40 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: rngseed 141014 | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: force foe kill Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Pardner: flee | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 151 / 151 | same |
| 561 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: rngseed 141015 | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: force foe kill Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Pardner: flee | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 44 / 44 | same |
| 583 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: rngseed 141016 | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: force foe kill Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Pardner: flee | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 166 / 166 | same |
| 605 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: rngseed 141017 | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: force foe kill Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Pardner: flee | 1 (prompt) / 1 (prompt) |  | same |
| 624 | step 11 | 11 / 11 |  | same |
| 625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 237 / 237 | same |
| 626 | Pardner: flee | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 243 / 243 | same |
| 630 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Brawlo: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: rngseed 141018 | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: load mob 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: string char monster name foe monster | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: set char foe hp 100 | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: set char foe hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 649 | step 11 | 11 / 11 |  | same |
| 650 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 178 / 178 | same |
| 651 | step 11 | 11 / 11 |  | same |
| 652 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 325 / 325 | same |
| 653 | step 11 | 11 / 11 |  | same |
| 654 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 368 / 368 | same |
| 655 | step 11 | 11 / 11 |  | same |
| 656 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 545 / 545 | same |
| 657 | step 11 | 11 / 11 |  | same |
| 658 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 726 / 726 | same |
| 659 | step 11 | 11 / 11 |  | same |
| 660 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 661 | step 11 | 11 / 11 |  | same |
| 662 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 923 / 923 | same |
| 663 | step 11 | 11 / 11 |  | same |
| 664 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1066 / 1066 | same |
| 665 | step 11 | 11 / 11 |  | same |
| 666 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1241 / 1241 | same |
| 667 | step 11 | 11 / 11 |  | same |
| 668 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1396 / 1396 | same |
| 669 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1662 / 1662 | same |
| 673 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: goto 3728 | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: rngseed 141019 | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: load mob 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: string char monster name foe monster | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: set char foe hp 100 | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: set char foe hp 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 692 | step 11 | 11 / 11 |  | same |
| 693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 156 / 156 | same |
| 694 | step 11 | 11 / 11 |  | same |
| 695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 320 / 320 | same |
| 696 | step 11 | 11 / 11 |  | same |
| 697 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 340 / 340 | same |
| 698 | step 11 | 11 / 11 |  | same |
| 699 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 473 / 473 | same |
| 700 | step 11 | 11 / 11 |  | same |
| 701 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 613 / 613 | same |
| 702 | step 11 | 11 / 11 |  | same |
| 703 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 745 / 745 | same |
| 704 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 745 / 745 | same |
| 710 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: rngseed 141020 | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: load mob 3027 | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: string char knight name foe knight | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: force foe kill Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Pardner: drop | 2 / 2 |  | same |
| 726 | step 11 | 11 / 11 |  | same |
| 727 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 325 / 325 | same |
| 728 | step 11 | 11 / 11 |  | same |
| 729 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 512 / 512 | same |
| 730 | step 11 | 11 / 11 |  | same |
| 731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 568 / 568 | same |
| 732 | step 11 | 11 / 11 |  | same |
| 733 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 759 / 759 | same |
| 734 | step 11 | 11 / 11 |  | same |
| 735 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 929 / 929 | same |
| 736 | step 11 | 11 / 11 |  | same |
| 737 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1136 / 1136 | same |
| 738 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 741 | login Pardner | 4 / 4 |  | telnet |
| 742 | Pardner: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Pardner: look | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1136 / 1136 | same |
| 746 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: transfer Pardner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: restore Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Pardner: stand | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: stat char Pardner | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Pardner: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: advance Brawlo 1 | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: set char Brawlo hp 12 | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Brawlo: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: rngseed 141021 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: set char foe hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 768 | step 11 | 11 / 11 |  | same |
| 769 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 152 / 152 | same |
| 770 | step 11 | 11 / 11 |  | same |
| 771 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 283 / 283 | same |
| 772 | step 11 | 11 / 11 |  | same |
| 773 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 413 / 413 | same |
| 774 | step 11 | 11 / 11 |  | same |
| 775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 542 / 542 | same |
| 776 | step 11 | 11 / 11 |  | same |
| 777 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 553 / 553 | same |
| 778 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 781 | step 23 | 23 / 23 |  | same |
| 782 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 782 / 782 | same |
| 783 | step 23 | 23 / 23 |  | same |
| 784 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1011 / 1011 | same |
| 785 | step 23 | 23 / 23 |  | same |
| 786 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1120 / 1120 | same |
| 787 | step 23 | 23 / 23 |  | same |
| 788 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1350 / 1350 | same |
| 789 | step 23 | 23 / 23 |  | same |
| 790 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1462 / 1462 | same |
| 791 | step 23 | 23 / 23 |  | same |
| 792 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1687 / 1687 | same |
| 793 | step 23 | 23 / 23 |  | same |
| 794 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1804 / 1804 | same |
| 795 | step 23 | 23 / 23 |  | same |
| 796 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2030 / 2030 | same |
| 797 | step 23 | 23 / 23 |  | same |
| 798 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2136 / 2136 | same |
| 799 | step 23 | 23 / 23 |  | same |
| 800 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2364 / 2364 | same |
| 801 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 803 | step 23 | 23 / 23 |  | same |
| 804 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2479 / 2479 | same |
| 805 | step 23 | 23 / 23 |  | same |
| 806 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2715 / 2715 | same |
| 807 | step 23 | 23 / 23 |  | same |
| 808 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2822 / 2822 | same |
| 809 | step 23 | 23 / 23 |  | same |
| 810 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3050 / 3050 | same |
| 811 | step 23 | 23 / 23 |  | same |
| 812 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3154 / 3154 | same |
| 813 | step 23 | 23 / 23 |  | same |
| 814 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3374 / 3374 | same |
| 815 | step 23 | 23 / 23 |  | same |
| 816 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3484 / 3484 | same |
| 817 | step 23 | 23 / 23 |  | same |
| 818 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3706 / 3706 | same |
| 819 | step 23 | 23 / 23 |  | same |
| 820 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3816 / 3816 | same |
| 821 | step 23 | 23 / 23 |  | same |
| 822 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4055 / 4055 | same |
| 823 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: set char Brawlo hp 100 | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: set char Brawlo hp 12 | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Brawlo: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: rngseed 141022 | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: set char foe hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 845 | step 11 | 11 / 11 |  | same |
| 846 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 145 / 145 | same |
| 847 | step 11 | 11 / 11 |  | same |
| 848 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 295 / 295 | same |
| 849 | step 11 | 11 / 11 |  | same |
| 850 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 318 / 318 | same |
| 851 | step 11 | 11 / 11 |  | same |
| 852 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 853 | step 11 | 11 / 11 |  | same |
| 854 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 414 / 414 | same |
| 855 | step 11 | 11 / 11 |  | same |
| 856 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 449 / 449 | same |
| 857 | step 11 | 11 / 11 |  | same |
| 858 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 460 / 460 | same |
| 859 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 862 | step 23 | 23 / 23 |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 515 / 515 | same |
| 864 | step 23 | 23 / 23 |  | same |
| 865 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 567 / 567 | same |
| 866 | step 23 | 23 / 23 |  | same |
| 867 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 591 / 591 | same |
| 868 | step 23 | 23 / 23 |  | same |
| 869 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 646 / 646 | same |
| 870 | step 23 | 23 / 23 |  | same |
| 871 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 674 / 674 | same |
| 872 | step 23 | 23 / 23 |  | same |
| 873 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 728 / 728 | same |
| 874 | step 23 | 23 / 23 |  | same |
| 875 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 756 / 756 | same |
| 876 | step 23 | 23 / 23 |  | same |
| 877 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 817 / 817 | same |
| 878 | step 23 | 23 / 23 |  | same |
| 879 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 846 / 846 | same |
| 880 | step 23 | 23 / 23 |  | same |
| 881 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 898 / 898 | same |
| 882 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 884 | step 23 | 23 / 23 |  | same |
| 885 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 924 / 924 | same |
| 886 | step 23 | 23 / 23 |  | same |
| 887 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 975 / 975 | same |
| 888 | step 23 | 23 / 23 |  | same |
| 889 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1002 / 1002 | same |
| 890 | step 23 | 23 / 23 |  | same |
| 891 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1053 / 1053 | same |
| 892 | step 23 | 23 / 23 |  | same |
| 893 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1080 / 1080 | same |
| 894 | step 23 | 23 / 23 |  | same |
| 895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1133 / 1133 | same |
| 896 | step 23 | 23 / 23 |  | same |
| 897 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1157 / 1157 | same |
| 898 | step 23 | 23 / 23 |  | same |
| 899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1214 / 1214 | same |
| 900 | step 23 | 23 / 23 |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1240 / 1240 | same |
| 902 | step 23 | 23 / 23 |  | same |
| 903 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1298 / 1298 | same |
| 904 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 906 | step 23 | 23 / 23 |  | same |
| 907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1326 / 1326 | same |
| 908 | step 23 | 23 / 23 |  | same |
| 909 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1376 / 1376 | same |
| 910 | step 23 | 23 / 23 |  | same |
| 911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1400 / 1400 | same |
| 912 | step 23 | 23 / 23 |  | same |
| 913 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1453 / 1453 | same |
| 914 | step 23 | 23 / 23 |  | same |
| 915 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1481 / 1481 | same |
| 916 | step 23 | 23 / 23 |  | same |
| 917 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1532 / 1532 | same |
| 918 | step 23 | 23 / 23 |  | same |
| 919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1559 / 1559 | same |
| 920 | step 23 | 23 / 23 |  | same |
| 921 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1622 / 1622 | same |
| 922 | step 23 | 23 / 23 |  | same |
| 923 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1649 / 1649 | same |
| 924 | step 23 | 23 / 23 |  | same |
| 925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1706 / 1706 | same |
| 926 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 928 | step 23 | 23 / 23 |  | same |
| 929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1734 / 1734 | same |
| 930 | step 23 | 23 / 23 |  | same |
| 931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1789 / 1789 | same |
| 932 | step 23 | 23 / 23 |  | same |
| 933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1816 / 1816 | same |
| 934 | step 23 | 23 / 23 |  | same |
| 935 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1869 / 1869 | same |
| 936 | step 23 | 23 / 23 |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1897 / 1897 | same |
| 938 | step 23 | 23 / 23 |  | same |
| 939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1953 / 1953 | same |
| 940 | step 23 | 23 / 23 |  | same |
| 941 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1979 / 1979 | same |
| 942 | step 23 | 23 / 23 |  | same |
| 943 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2049 / 2049 | same |
| 944 | step 23 | 23 / 23 |  | same |
| 945 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2076 / 2076 | same |
| 946 | step 23 | 23 / 23 |  | same |
| 947 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2134 / 2134 | same |
| 948 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 950 | step 23 | 23 / 23 |  | same |
| 951 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2187 / 2187 | same |
| 952 | step 23 | 23 / 23 |  | same |
| 953 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2215 / 2215 | same |
| 954 | step 23 | 23 / 23 |  | same |
| 955 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2273 / 2273 | same |
| 956 | step 23 | 23 / 23 |  | same |
| 957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2301 / 2301 | same |
| 958 | step 23 | 23 / 23 |  | same |
| 959 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2354 / 2354 | same |
| 960 | step 23 | 23 / 23 |  | same |
| 961 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2381 / 2381 | same |
| 962 | step 23 | 23 / 23 |  | same |
| 963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2440 / 2440 | same |
| 964 | step 23 | 23 / 23 |  | same |
| 965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2466 / 2466 | same |
| 966 | step 23 | 23 / 23 |  | same |
| 967 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2520 / 2520 | same |
| 968 | step 23 | 23 / 23 |  | same |
| 969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2549 / 2549 | same |
| 970 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 972 | step 23 | 23 / 23 |  | same |
| 973 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2599 / 2599 | same |
| 974 | step 23 | 23 / 23 |  | same |
| 975 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2626 / 2626 | same |
| 976 | step 23 | 23 / 23 |  | same |
| 977 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2679 / 2679 | same |
| 978 | step 23 | 23 / 23 |  | same |
| 979 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2704 / 2704 | same |
| 980 | step 23 | 23 / 23 |  | same |
| 981 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2755 / 2755 | same |
| 982 | step 23 | 23 / 23 |  | same |
| 983 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2783 / 2783 | same |
| 984 | step 23 | 23 / 23 |  | same |
| 985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2845 / 2845 | same |
| 986 | step 23 | 23 / 23 |  | same |
| 987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2870 / 2870 | same |
| 988 | step 23 | 23 / 23 |  | same |
| 989 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2923 / 2923 | same |
| 990 | step 23 | 23 / 23 |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2948 / 2948 | same |
| 992 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: set char Brawlo hp 100 | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: set char Brawlo hp 12 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Brawlo: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: rngseed 141023 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: set char foe hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | step 11 | 11 / 11 |  | same |
| 1015 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 60 / 60 | same |
| 1016 | step 11 | 11 / 11 |  | same |
| 1017 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 107 / 107 | same |
| 1018 | step 11 | 11 / 11 |  | same |
| 1019 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 152 / 152 | same |
| 1020 | step 11 | 11 / 11 |  | same |
| 1021 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 200 / 200 | same |
| 1022 | step 11 | 11 / 11 |  | same |
| 1023 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 214 / 214 | same |
| 1024 | step 11 | 11 / 11 |  | same |
| 1025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 258 / 258 | same |
| 1026 | step 11 | 11 / 11 |  | same |
| 1027 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 303 / 303 | same |
| 1028 | step 11 | 11 / 11 |  | same |
| 1029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 351 / 351 | same |
| 1030 | step 11 | 11 / 11 |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 1032 | step 11 | 11 / 11 |  | same |
| 1033 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 403 / 403 | same |
| 1034 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | step 23 | 23 / 23 |  | same |
| 1038 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 460 / 460 | same |
| 1039 | step 23 | 23 / 23 |  | same |
| 1040 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 486 / 486 | same |
| 1041 | step 23 | 23 / 23 |  | same |
| 1042 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 538 / 538 | same |
| 1043 | step 23 | 23 / 23 |  | same |
| 1044 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 563 / 563 | same |
| 1045 | step 23 | 23 / 23 |  | same |
| 1046 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 618 / 618 | same |
| 1047 | step 23 | 23 / 23 |  | same |
| 1048 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 645 / 645 | same |
| 1049 | step 23 | 23 / 23 |  | same |
| 1050 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 698 / 698 | same |
| 1051 | step 23 | 23 / 23 |  | same |
| 1052 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 725 / 725 | same |
| 1053 | step 23 | 23 / 23 |  | same |
| 1054 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 784 / 784 | same |
| 1055 | step 23 | 23 / 23 |  | same |
| 1056 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 809 / 809 | same |
| 1057 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | step 23 | 23 / 23 |  | same |
| 1060 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 1061 | step 23 | 23 / 23 |  | same |
| 1062 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 903 / 903 | same |
| 1063 | step 23 | 23 / 23 |  | same |
| 1064 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 955 / 955 | same |
| 1065 | step 23 | 23 / 23 |  | same |
| 1066 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 981 / 981 | same |
| 1067 | step 23 | 23 / 23 |  | same |
| 1068 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1038 / 1038 | same |
| 1069 | step 23 | 23 / 23 |  | same |
| 1070 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1065 / 1065 | same |
| 1071 | step 23 | 23 / 23 |  | same |
| 1072 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1118 / 1118 | same |
| 1073 | step 23 | 23 / 23 |  | same |
| 1074 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1145 / 1145 | same |
| 1075 | step 23 | 23 / 23 |  | same |
| 1076 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1201 / 1201 | same |
| 1077 | step 23 | 23 / 23 |  | same |
| 1078 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1226 / 1226 | same |
| 1079 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | step 23 | 23 / 23 |  | same |
| 1082 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1284 / 1284 | same |
| 1083 | step 23 | 23 / 23 |  | same |
| 1084 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1312 / 1312 | same |
| 1085 | step 23 | 23 / 23 |  | same |
| 1086 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1369 / 1369 | same |
| 1087 | step 23 | 23 / 23 |  | same |
| 1088 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1394 / 1394 | same |
| 1089 | step 23 | 23 / 23 |  | same |
| 1090 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1444 / 1444 | same |
| 1091 | step 23 | 23 / 23 |  | same |
| 1092 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1471 / 1471 | same |
| 1093 | step 23 | 23 / 23 |  | same |
| 1094 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1525 / 1525 | same |
| 1095 | step 23 | 23 / 23 |  | same |
| 1096 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1551 / 1551 | same |
| 1097 | step 23 | 23 / 23 |  | same |
| 1098 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1605 / 1605 | same |
| 1099 | step 23 | 23 / 23 |  | same |
| 1100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1633 / 1633 | same |
| 1101 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | step 23 | 23 / 23 |  | same |
| 1104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1696 / 1696 | same |
| 1105 | step 23 | 23 / 23 |  | same |
| 1106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1945 / 1945 | same |
| 1107 | step 23 | 23 / 23 |  | same |
| 1108 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2072 / 2072 | same |
| 1109 | step 23 | 23 / 23 |  | same |
| 1110 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2323 / 2323 | same |
| 1111 | step 23 | 23 / 23 |  | same |
| 1112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2452 / 2452 | same |
| 1113 | step 23 | 23 / 23 |  | same |
| 1114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2712 / 2712 | same |
| 1115 | step 23 | 23 / 23 |  | same |
| 1116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2847 / 2847 | same |
| 1117 | step 23 | 23 / 23 |  | same |
| 1118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3100 / 3100 | same |
| 1119 | step 23 | 23 / 23 |  | same |
| 1120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3226 / 3226 | same |
| 1121 | step 23 | 23 / 23 |  | same |
| 1122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3468 / 3468 | same |
| 1123 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | step 23 | 23 / 23 |  | same |
| 1126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3598 / 3598 | same |
| 1127 | step 23 | 23 / 23 |  | same |
| 1128 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3843 / 3843 | same |
| 1129 | step 23 | 23 / 23 |  | same |
| 1130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3965 / 3965 | same |
| 1131 | step 23 | 23 / 23 |  | same |
| 1132 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4226 / 4226 | same |
| 1133 | step 23 | 23 / 23 |  | same |
| 1134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4351 / 4351 | same |
| 1135 | step 23 | 23 / 23 |  | same |
| 1136 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4598 / 4598 | same |
| 1137 | step 23 | 23 / 23 |  | same |
| 1138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4719 / 4719 | same |
| 1139 | step 23 | 23 / 23 |  | same |
| 1140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4985 / 4985 | same |
| 1141 | step 23 | 23 / 23 |  | same |
| 1142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5101 / 5101 | same |
| 1143 | step 23 | 23 / 23 |  | same |
| 1144 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5352 / 5352 | same |
| 1145 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | step 23 | 23 / 23 |  | same |
| 1148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5492 / 5492 | same |
| 1149 | step 23 | 23 / 23 |  | same |
| 1150 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5744 / 5744 | same |
| 1151 | step 23 | 23 / 23 |  | same |
| 1152 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5873 / 5873 | same |
| 1153 | step 23 | 23 / 23 |  | same |
| 1154 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6126 / 6126 | same |
| 1155 | step 23 | 23 / 23 |  | same |
| 1156 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6256 / 6256 | same |
| 1157 | step 23 | 23 / 23 |  | same |
| 1158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6496 / 6496 | same |
| 1159 | step 23 | 23 / 23 |  | same |
| 1160 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6613 / 6613 | same |
| 1161 | step 23 | 23 / 23 |  | same |
| 1162 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6876 / 6876 | same |
| 1163 | step 23 | 23 / 23 |  | same |
| 1164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7000 / 7000 | same |
| 1165 | step 23 | 23 / 23 |  | same |
| 1166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7265 / 7265 | same |
| 1167 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: set char Brawlo hp 100 | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: advance Brawlo 5 | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: rngseed 141024 | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | step 11 | 11 / 11 |  | same |
| 1188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 169 / 169 | same |
| 1189 | step 11 | 11 / 11 |  | same |
| 1190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 306 / 306 | same |
| 1191 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Brawlo: look | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Pardner: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Pardner: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: set obj corpse timer 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | step 23 | 23 / 23 |  | same |
| 1201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 560 / 560 | same |
| 1202 | step 23 | 23 / 23 |  | same |
| 1203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 685 / 685 | same |
| 1204 | step 23 | 23 / 23 |  | same |
| 1205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 943 / 943 | same |
| 1206 | step 23 | 23 / 23 |  | same |
| 1207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1064 / 1064 | same |
| 1208 | step 23 | 23 / 23 |  | same |
| 1209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1319 / 1319 | same |
| 1210 | step 23 | 23 / 23 |  | same |
| 1211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1440 / 1440 | same |
| 1212 | step 23 | 23 / 23 |  | same |
| 1213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1710 / 1710 | same |
| 1214 | step 23 | 23 / 23 |  | same |
| 1215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1842 / 1842 | same |
| 1216 | step 23 | 23 / 23 |  | same |
| 1217 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2104 / 2104 | same |
| 1218 | step 23 | 23 / 23 |  | same |
| 1219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2226 / 2226 | same |
| 1220 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | step 23 | 23 / 23 |  | same |
| 1223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2472 / 2472 | same |
| 1224 | step 23 | 23 / 23 |  | same |
| 1225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2603 / 2603 | same |
| 1226 | step 23 | 23 / 23 |  | same |
| 1227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2848 / 2848 | same |
| 1228 | step 23 | 23 / 23 |  | same |
| 1229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2965 / 2965 | same |
| 1230 | step 23 | 23 / 23 |  | same |
| 1231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3223 / 3223 | same |
| 1232 | step 23 | 23 / 23 |  | same |
| 1233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3344 / 3344 | same |
| 1234 | step 23 | 23 / 23 |  | same |
| 1235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3601 / 3601 | same |
| 1236 | step 23 | 23 / 23 |  | same |
| 1237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3719 / 3719 | same |
| 1238 | step 23 | 23 / 23 |  | same |
| 1239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3986 / 3986 | same |
| 1240 | step 23 | 23 / 23 |  | same |
| 1241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4107 / 4107 | same |
| 1242 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Brawlo: get all | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: advance Brawlo 20 | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: rngseed 141025 | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: string char vagabond name foe vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | step 11 | 11 / 11 |  | same |
| 1262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 166 / 166 | same |
| 1263 | step 11 | 11 / 11 |  | same |
| 1264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 332 / 332 | same |
| 1265 | step 11 | 11 / 11 |  | same |
| 1266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 475 / 475 | same |
| 1267 | step 11 | 11 / 11 |  | same |
| 1268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 506 / 506 | same |
| 1269 | step 11 | 11 / 11 |  | same |
| 1270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 649 / 649 | same |
| 1271 | step 11 | 11 / 11 |  | same |
| 1272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 803 / 803 | same |
| 1273 | step 11 | 11 / 11 |  | same |
| 1274 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 969 / 969 | same |
| 1275 | step 11 | 11 / 11 |  | same |
| 1276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 991 / 991 | same |
| 1277 | step 11 | 11 / 11 |  | same |
| 1278 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1162 / 1162 | same |
| 1279 | step 11 | 11 / 11 |  | same |
| 1280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1320 / 1320 | same |
| 1281 | step 11 | 11 / 11 |  | same |
| 1282 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1467 / 1467 | same |
| 1283 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | step 23 | 23 / 23 |  | same |
| 1286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1588 / 1588 | same |
| 1287 | step 23 | 23 / 23 |  | same |
| 1288 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1779 / 1779 | same |
| 1289 | step 23 | 23 / 23 |  | same |
| 1290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1808 / 1808 | same |
| 1291 | step 23 | 23 / 23 |  | same |
| 1292 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1859 / 1859 | same |
| 1293 | step 23 | 23 / 23 |  | same |
| 1294 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1887 / 1887 | same |
| 1295 | step 23 | 23 / 23 |  | same |
| 1296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1939 / 1939 | same |
| 1297 | step 23 | 23 / 23 |  | same |
| 1298 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1966 / 1966 | same |
| 1299 | step 23 | 23 / 23 |  | same |
| 1300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2023 / 2023 | same |
| 1301 | step 23 | 23 / 23 |  | same |
| 1302 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2049 / 2049 | same |
| 1303 | step 23 | 23 / 23 |  | same |
| 1304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2100 / 2100 | same |
| 1305 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | step 23 | 23 / 23 |  | same |
| 1308 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2127 / 2127 | same |
| 1309 | step 23 | 23 / 23 |  | same |
| 1310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2194 / 2194 | same |
| 1311 | step 23 | 23 / 23 |  | same |
| 1312 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2218 / 2218 | same |
| 1313 | step 23 | 23 / 23 |  | same |
| 1314 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2267 / 2267 | same |
| 1315 | step 23 | 23 / 23 |  | same |
| 1316 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2295 / 2295 | same |
| 1317 | step 23 | 23 / 23 |  | same |
| 1318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2350 / 2350 | same |
| 1319 | step 23 | 23 / 23 |  | same |
| 1320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2377 / 2377 | same |
| 1321 | step 23 | 23 / 23 |  | same |
| 1322 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2432 / 2432 | same |
| 1323 | step 23 | 23 / 23 |  | same |
| 1324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2458 / 2458 | same |
| 1325 | step 23 | 23 / 23 |  | same |
| 1326 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2511 / 2511 | same |
| 1327 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | step 23 | 23 / 23 |  | same |
| 1330 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2565 / 2565 | same |
| 1331 | step 23 | 23 / 23 |  | same |
| 1332 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2607 / 2607 | same |
| 1333 | step 23 | 23 / 23 |  | same |
| 1334 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2664 / 2664 | same |
| 1335 | step 23 | 23 / 23 |  | same |
| 1336 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2693 / 2693 | same |
| 1337 | step 23 | 23 / 23 |  | same |
| 1338 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2745 / 2745 | same |
| 1339 | step 23 | 23 / 23 |  | same |
| 1340 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2769 / 2769 | same |
| 1341 | step 23 | 23 / 23 |  | same |
| 1342 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2828 / 2828 | same |
| 1343 | step 23 | 23 / 23 |  | same |
| 1344 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2855 / 2855 | same |
| 1345 | step 23 | 23 / 23 |  | same |
| 1346 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2906 / 2906 | same |
| 1347 | step 23 | 23 / 23 |  | same |
| 1348 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2932 / 2932 | same |
| 1349 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | step 23 | 23 / 23 |  | same |
| 1352 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2983 / 2983 | same |
| 1353 | step 23 | 23 / 23 |  | same |
| 1354 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3022 / 3022 | same |
| 1355 | step 23 | 23 / 23 |  | same |
| 1356 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3080 / 3080 | same |
| 1357 | step 23 | 23 / 23 |  | same |
| 1358 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3107 / 3107 | same |
| 1359 | step 23 | 23 / 23 |  | same |
| 1360 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3159 / 3159 | same |
| 1361 | step 23 | 23 / 23 |  | same |
| 1362 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3185 / 3185 | same |
| 1363 | step 23 | 23 / 23 |  | same |
| 1364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3235 / 3235 | same |
| 1365 | step 23 | 23 / 23 |  | same |
| 1366 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3262 / 3262 | same |
| 1367 | step 23 | 23 / 23 |  | same |
| 1368 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3316 / 3316 | same |
| 1369 | step 23 | 23 / 23 |  | same |
| 1370 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3343 / 3343 | same |
| 1371 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | step 23 | 23 / 23 |  | same |
| 1374 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3396 / 3396 | same |
| 1375 | step 23 | 23 / 23 |  | same |
| 1376 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3435 / 3435 | same |
| 1377 | step 23 | 23 / 23 |  | same |
| 1378 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3488 / 3488 | same |
| 1379 | step 23 | 23 / 23 |  | same |
| 1380 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3514 / 3514 | same |
| 1381 | step 23 | 23 / 23 |  | same |
| 1382 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3566 / 3566 | same |
| 1383 | step 23 | 23 / 23 |  | same |
| 1384 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3592 / 3592 | same |
| 1385 | step 23 | 23 / 23 |  | same |
| 1386 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3646 / 3646 | same |
| 1387 | step 23 | 23 / 23 |  | same |
| 1388 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3677 / 3677 | same |
| 1389 | step 23 | 23 / 23 |  | same |
| 1390 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3731 / 3731 | same |
| 1391 | step 23 | 23 / 23 |  | same |
| 1392 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3758 / 3758 | same |
| 1393 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | step 23 | 23 / 23 |  | same |
| 1396 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3811 / 3811 | same |
| 1397 | step 23 | 23 / 23 |  | same |
| 1398 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3848 / 3848 | same |
| 1399 | step 23 | 23 / 23 |  | same |
| 1400 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3903 / 3903 | same |
| 1401 | step 23 | 23 / 23 |  | same |
| 1402 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3931 / 3931 | same |
| 1403 | step 23 | 23 / 23 |  | same |
| 1404 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3983 / 3983 | same |
| 1405 | step 23 | 23 / 23 |  | same |
| 1406 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4009 / 4009 | same |
| 1407 | step 23 | 23 / 23 |  | same |
| 1408 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4061 / 4061 | same |
| 1409 | step 23 | 23 / 23 |  | same |
| 1410 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4086 / 4086 | same |
| 1411 | step 23 | 23 / 23 |  | same |
| 1412 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4136 / 4136 | same |
| 1413 | step 23 | 23 / 23 |  | same |
| 1414 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4164 / 4164 | same |
| 1415 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | step 23 | 23 / 23 |  | same |
| 1418 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4220 / 4220 | same |
| 1419 | step 23 | 23 / 23 |  | same |
| 1420 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4290 / 4290 | same |
| 1421 | step 23 | 23 / 23 |  | same |
| 1422 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4315 / 4315 | same |
| 1423 | step 23 | 23 / 23 |  | same |
| 1424 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4368 / 4368 | same |
| 1425 | step 23 | 23 / 23 |  | same |
| 1426 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4393 / 4393 | same |
| 1427 | step 23 | 23 / 23 |  | same |
| 1428 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4449 / 4449 | same |
| 1429 | step 23 | 23 / 23 |  | same |
| 1430 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4476 / 4476 | same |
| 1431 | step 23 | 23 / 23 |  | same |
| 1432 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4529 / 4529 | same |
| 1433 | step 23 | 23 / 23 |  | same |
| 1434 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4556 / 4556 | same |
| 1435 | step 23 | 23 / 23 |  | same |
| 1436 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4609 / 4609 | same |
| 1437 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | step 23 | 23 / 23 |  | same |
| 1440 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4635 / 4635 | same |
| 1441 | step 23 | 23 / 23 |  | same |
| 1442 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4702 / 4702 | same |
| 1443 | step 23 | 23 / 23 |  | same |
| 1444 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4731 / 4731 | same |
| 1445 | step 23 | 23 / 23 |  | same |
| 1446 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4786 / 4786 | same |
| 1447 | step 23 | 23 / 23 |  | same |
| 1448 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4811 / 4811 | same |
| 1449 | step 23 | 23 / 23 |  | same |
| 1450 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4868 / 4868 | same |
| 1451 | step 23 | 23 / 23 |  | same |
| 1452 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4895 / 4895 | same |
| 1453 | step 23 | 23 / 23 |  | same |
| 1454 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4952 / 4952 | same |
| 1455 | step 23 | 23 / 23 |  | same |
| 1456 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4979 / 4979 | same |
| 1457 | step 23 | 23 / 23 |  | same |
| 1458 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5035 / 5035 | same |
| 1459 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: rngseed 141026 | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: transfer drunk 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: transfer beggar 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: transfer cat 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: transfer crier 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: transfer sparrow 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: transfer duck 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: transfer swan 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: transfer secretary 1 | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | step 23 | 23 / 23 |  | same |
| 1475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1350 / 1350 | same |
| 1476 | step 23 | 23 / 23 |  | same |
| 1477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1414 / 1414 | same |
| 1478 | step 23 | 23 / 23 |  | same |
| 1479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1446 / 1446 | same |
| 1480 | step 23 | 23 / 23 |  | same |
| 1481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1514 / 1514 | same |
| 1482 | step 23 | 23 / 23 |  | same |
| 1483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1546 / 1546 | same |
| 1484 | step 23 | 23 / 23 |  | same |
| 1485 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1613 / 1613 | same |
| 1486 | step 23 | 23 / 23 |  | same |
| 1487 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1645 / 1645 | same |
| 1488 | step 23 | 23 / 23 |  | same |
| 1489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1708 / 1708 | same |
| 1490 | step 23 | 23 / 23 |  | same |
| 1491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1741 / 1741 | same |
| 1492 | step 23 | 23 / 23 |  | same |
| 1493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1807 / 1807 | same |
| 1494 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | step 23 | 23 / 23 |  | same |
| 1497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1863 / 1863 | same |
| 1498 | step 23 | 23 / 23 |  | same |
| 1499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1928 / 1928 | same |
| 1500 | step 23 | 23 / 23 |  | same |
| 1501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1962 / 1962 | same |
| 1502 | step 23 | 23 / 23 |  | same |
| 1503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2027 / 2027 | same |
| 1504 | step 23 | 23 / 23 |  | same |
| 1505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2058 / 2058 | same |
| 1506 | step 23 | 23 / 23 |  | same |
| 1507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2120 / 2120 | same |
| 1508 | step 23 | 23 / 23 |  | same |
| 1509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2149 / 2149 | same |
| 1510 | step 23 | 23 / 23 |  | same |
| 1511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2212 / 2212 | same |
| 1512 | step 23 | 23 / 23 |  | same |
| 1513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2243 / 2243 | same |
| 1514 | step 23 | 23 / 23 |  | same |
| 1515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2305 / 2305 | same |
| 1516 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | step 23 | 23 / 23 |  | same |
| 1519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2360 / 2360 | same |
| 1520 | step 23 | 23 / 23 |  | same |
| 1521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2421 / 2421 | same |
| 1522 | step 23 | 23 / 23 |  | same |
| 1523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2452 / 2452 | same |
| 1524 | step 23 | 23 / 23 |  | same |
| 1525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2514 / 2514 | same |
| 1526 | step 23 | 23 / 23 |  | same |
| 1527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2545 / 2545 | same |
| 1528 | step 23 | 23 / 23 |  | same |
| 1529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2606 / 2606 | same |
| 1530 | step 23 | 23 / 23 |  | same |
| 1531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2640 / 2640 | same |
| 1532 | step 23 | 23 / 23 |  | same |
| 1533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2705 / 2705 | same |
| 1534 | step 23 | 23 / 23 |  | same |
| 1535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2744 / 2744 | same |
| 1536 | step 23 | 23 / 23 |  | same |
| 1537 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2809 / 2809 | same |
| 1538 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | step 23 | 23 / 23 |  | same |
| 1541 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2891 / 2891 | same |
| 1542 | step 23 | 23 / 23 |  | same |
| 1543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2924 / 2924 | same |
| 1544 | step 23 | 23 / 23 |  | same |
| 1545 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2993 / 2993 | same |
| 1546 | step 23 | 23 / 23 |  | same |
| 1547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3024 / 3024 | same |
| 1548 | step 23 | 23 / 23 |  | same |
| 1549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3090 / 3090 | same |
| 1550 | step 23 | 23 / 23 |  | same |
| 1551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3123 / 3123 | same |
| 1552 | step 23 | 23 / 23 |  | same |
| 1553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3185 / 3185 | same |
| 1554 | step 23 | 23 / 23 |  | same |
| 1555 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3215 / 3215 | same |
| 1556 | step 23 | 23 / 23 |  | same |
| 1557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3274 / 3274 | same |
| 1558 | step 23 | 23 / 23 |  | same |
| 1559 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3304 / 3304 | same |
| 1560 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1561 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1562 | step 23 | 23 / 23 |  | same |
| 1563 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3389 / 3389 | same |
| 1564 | step 23 | 23 / 23 |  | same |
| 1565 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3420 / 3420 | same |
| 1566 | step 23 | 23 / 23 |  | same |
| 1567 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3480 / 3480 | same |
| 1568 | step 23 | 23 / 23 |  | same |
| 1569 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3515 / 3515 | same |
| 1570 | step 23 | 23 / 23 |  | same |
| 1571 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3578 / 3578 | same |
| 1572 | step 23 | 23 / 23 |  | same |
| 1573 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3609 / 3609 | same |
| 1574 | step 23 | 23 / 23 |  | same |
| 1575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3667 / 3667 | same |
| 1576 | step 23 | 23 / 23 |  | same |
| 1577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3699 / 3699 | same |
| 1578 | step 23 | 23 / 23 |  | same |
| 1579 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3760 / 3760 | same |
| 1580 | step 23 | 23 / 23 |  | same |
| 1581 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3789 / 3789 | same |
| 1582 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1583 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1584 | step 23 | 23 / 23 |  | same |
| 1585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3872 / 3872 | same |
| 1586 | step 23 | 23 / 23 |  | same |
| 1587 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3900 / 3900 | same |
| 1588 | step 23 | 23 / 23 |  | same |
| 1589 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3963 / 3963 | same |
| 1590 | step 23 | 23 / 23 |  | same |
| 1591 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3996 / 3996 | same |
| 1592 | step 23 | 23 / 23 |  | same |
| 1593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4057 / 4057 | same |
| 1594 | step 23 | 23 / 23 |  | same |
| 1595 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4087 / 4087 | same |
| 1596 | step 23 | 23 / 23 |  | same |
| 1597 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4152 / 4152 | same |
| 1598 | step 23 | 23 / 23 |  | same |
| 1599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4184 / 4184 | same |
| 1600 | step 23 | 23 / 23 |  | same |
| 1601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4244 / 4244 | same |
| 1602 | step 23 | 23 / 23 |  | same |
| 1603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4276 / 4276 | same |
| 1604 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1605 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1606 | step 23 | 23 / 23 |  | same |
| 1607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4361 / 4361 | same |
| 1608 | step 23 | 23 / 23 |  | same |
| 1609 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4389 / 4389 | same |
| 1610 | step 23 | 23 / 23 |  | same |
| 1611 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4449 / 4449 | same |
| 1612 | step 23 | 23 / 23 |  | same |
| 1613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4477 / 4477 | same |
| 1614 | step 23 | 23 / 23 |  | same |
| 1615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4538 / 4538 | same |
| 1616 | step 23 | 23 / 23 |  | same |
| 1617 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4569 / 4569 | same |
| 1618 | step 23 | 23 / 23 |  | same |
| 1619 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4627 / 4627 | same |
| 1620 | step 23 | 23 / 23 |  | same |
| 1621 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4655 / 4655 | same |
| 1622 | step 23 | 23 / 23 |  | same |
| 1623 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4712 / 4712 | same |
| 1624 | step 23 | 23 / 23 |  | same |
| 1625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4742 / 4742 | same |
| 1626 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1627 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1628 | step 23 | 23 / 23 |  | same |
| 1629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4816 / 4816 | same |
| 1630 | step 23 | 23 / 23 |  | same |
| 1631 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4875 / 4875 | same |
| 1632 | step 23 | 23 / 23 |  | same |
| 1633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4906 / 4906 | same |
| 1634 | step 23 | 23 / 23 |  | same |
| 1635 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4968 / 4968 | same |
| 1636 | step 23 | 23 / 23 |  | same |
| 1637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4999 / 4999 | same |
| 1638 | step 23 | 23 / 23 |  | same |
| 1639 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5059 / 5059 | same |
| 1640 | step 23 | 23 / 23 |  | same |
| 1641 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5089 / 5089 | same |
| 1642 | step 23 | 23 / 23 |  | same |
| 1643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5152 / 5152 | same |
| 1644 | step 23 | 23 / 23 |  | same |
| 1645 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5181 / 5181 | same |
| 1646 | step 23 | 23 / 23 |  | same |
| 1647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5260 / 5260 | same |
| 1648 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1649 | Pardner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1650 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1651 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1652 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1653 | Brawlo: score | 1 (prompt) / 1 (prompt) |  | same |
| 1654 | Pardner: score | 1 (prompt) / 1 (prompt) |  | same |
| 1655 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Brawlo`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Brawlo: stock WILL ECHO after 'Give me a password for Brawlo: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Brawlo: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo has entered the game.

<<20>>
```

</details>

#### Brawlo

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Brawlo (Y/N)? New character.
Give me a password for Brawlo:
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

### Step 7: `Brawlo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Pardner`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Pardner: stock WILL ECHO after 'Give me a password for Pardner: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Pardner: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner has entered the game.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner has entered the game.

<<20>>
```

</details>

#### Pardner

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Pardner (Y/N)? New character.
Give me a password for Pardner:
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
sword mace dagger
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
Brawlo the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Pardner: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 141000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 12: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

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

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 13: `Harnessimp: transfer Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<20>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 14: `Pardner: follow Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner now follows you.

<<20>>
```

</details>

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Brawlo.

<<20>>
```

</details>

### Step 15: `Brawlo: group Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner joins Brawlo's group.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Pardner joins your group.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

You join Brawlo's group.

<<20>>
```

</details>

### Step 16: `Brawlo: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 17: `Pardner: autoassist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now assist when needed.

<<20>>
```

</details>

### Step 18: `Harnessimp: rngseed 141001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Harnessimp: goto 3001`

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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 20: `Harnessimp: load mob 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 21: `Brawlo: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Brawlo has arrived.
Pardner has arrived.
The aggressive monster's claw misses Pardner.
The aggressive monster tries to disarm Pardner, but fails.

<<20>>
```

</details>

#### Brawlo

Same on both (17 lines).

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
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Pardner has arrived.
The aggressive monster's claw misses Pardner.
The aggressive monster tries to disarm Pardner, but fails.

<<20>>
```

</details>

#### Pardner

Same on both (21 lines).

<details><summary>output</summary>

```text

Brawlo leaves up.
You follow Brawlo.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Brawlo the Swordpupil is here.
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The aggressive monster's claw misses you.
The aggressive monster tries to disarm you, but fails.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

### Step 22: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Your slash misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

### Step 23: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 132, port 132.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 24: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 25: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 263, port 263.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 26: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 27: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 377, port 377.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 28: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 29: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 405, port 405.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 30: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash scratches the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster looks pretty hurt.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce scratches the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster looks pretty hurt.

<<20>>
```

</details>

### Step 31: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 543, port 543.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 32: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You hear the aggressive monster's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Pardner.
Pardner's pierce scratches the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 210 experience points.
You hear the aggressive monster's death cry.

<<20>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your pierce scratches the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 168 experience points.
You hear the aggressive monster's death cry.

<<20>>
```

</details>

### Step 33: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 664, port 664.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 34: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 35: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 36: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 664, port 664.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 37: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 38: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 39: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 40: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 41: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1210
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 42: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<20>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Swordpupil is here.

<<20>>
```

</details>

### Step 43: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 44: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 45: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 46: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 1168
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 48  Full: 48  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 47: `Harnessimp: rngseed 141002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 48: `Harnessimp: goto 3001`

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

### Step 49: `Harnessimp: load mob 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 50: `Brawlo: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Brawlo has arrived.
Pardner has arrived.
The aggressive monster's claw misses Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.

<<20>>
```

</details>

#### Brawlo

Same on both (18 lines).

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
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Pardner has arrived.
The aggressive monster's claw misses you.
The aggressive monster tries to disarm you, but fails.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

#### Pardner

Same on both (20 lines).

<details><summary>output</summary>

```text

Brawlo leaves up.
You follow Brawlo.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Brawlo the Swordpupil is here.
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The aggressive monster's claw misses Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.

<<20>>
```

</details>

### Step 51: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Brawlo's slash misses the aggressive monster.
Pardner's pierce scratches the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches you.
Your slash misses the aggressive monster.
Pardner's pierce scratches the aggressive monster.
The aggressive monster has some small wounds and bruises.

<<16>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Brawlo's slash misses the aggressive monster.
Your pierce scratches the aggressive monster.
The aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

### Step 52: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 149, port 149.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 53: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Pardner's pierce misses the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<16>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 54: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 181, port 181.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 55: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches you.
Pardner's pierce scratches the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<15>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Your pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 56: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 297, port 297.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 57: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches you.
Pardner's pierce misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<14>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 58: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 417, port 417.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 59: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches you.
The aggressive monster tries to disarm you, but fails.
Pardner's pierce scratches the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<10>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.
Your pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<20>>
```

</details>

### Step 60: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 533, port 533.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 61: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Pardner's pierce misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<10>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<20>>
```

</details>

### Step 62: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 554, port 554.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 63: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You hear the aggressive monster's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Pardner's pierce misses the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 225 experience points.
You hear the aggressive monster's death cry.

<<10>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 165 experience points.
You hear the aggressive monster's death cry.

<<20>>
```

</details>

### Step 64: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 679, port 679.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 65: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<10>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 66: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 67: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 679, port 679.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 68: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<10>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 69: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 70: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 71: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 72: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1435
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 73: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<20>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Swordpupil is here.

<<20>>
```

</details>

### Step 74: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 75: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 76: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 77: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 1333
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 78: `Harnessimp: rngseed 141003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 79: `Harnessimp: goto 3001`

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

### Step 80: `Harnessimp: load mob 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 81: `Brawlo: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo has arrived.
Pardner has arrived.

<<20>>
```

</details>

#### Brawlo

Same on both (15 lines).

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
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Pardner has arrived.

<<20>>
```

</details>

#### Pardner

Same on both (18 lines).

<details><summary>output</summary>

```text

Brawlo leaves up.
You follow Brawlo.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
Brawlo the Swordpupil is here.
There is an aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 82: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.

<<20>>
```

</details>

### Step 83: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 84: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Brawlo's slash misses the aggressive monster.
Pardner's pierce misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Your slash misses the aggressive monster.
Pardner's pierce misses the aggressive monster.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Brawlo's slash misses the aggressive monster.
Your pierce misses the aggressive monster.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

### Step 85: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 212, port 212.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 86: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches you.
Pardner's pierce misses the aggressive monster.
Your slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<18>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw scratches Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash scratches the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 87: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 245, port 245.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 88: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Pardner's pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Pardner's pierce misses the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<18>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Your pierce misses the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has quite a few wounds.

<<20>>
```

</details>

### Step 89: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 360, port 360.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 90: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Pardner's pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
Pardner's pierce scratches the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<18>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
Your pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster has some big nasty wounds and scratches.

<<20>>
```

</details>

### Step 91: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 474, port 474.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 92: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the aggressive monster's attack with your shield.
Pardner's pierce scratches the aggressive monster.
Your slash misses the aggressive monster.
The aggressive monster is in awful condition.

<<18>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce scratches the aggressive monster.
Brawlo's slash misses the aggressive monster.
The aggressive monster is in awful condition.

<<20>>
```

</details>

### Step 93: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 601, port 601.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 94: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.
Pardner's pierce scratches the aggressive monster.
The aggressive monster is DEAD!!
The aggressive monster spills its guts all over the floor.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses you.
The aggressive monster tries to disarm you, but fails.
Pardner's pierce scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 166 experience points.
The aggressive monster spills its guts all over the floor.

<<18>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The aggressive monster's claw misses Brawlo.
The aggressive monster tries to disarm Brawlo, but fails.
Your pierce scratches the aggressive monster.
The aggressive monster is DEAD!!
You receive 173 experience points.
The aggressive monster spills its guts all over the floor.

<<20>>
```

</details>

### Step 95: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 623, port 623.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 96: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<18>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 97: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 98: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 710, port 710.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 99: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<18>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 100: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 101: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 103: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1601
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 104: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<20>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Swordpupil is here.

<<20>>
```

</details>

### Step 105: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 106: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 107: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 108: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 1506
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 109: `Harnessimp: rngseed 141004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 110: `Harnessimp: goto 3001`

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

### Step 111: `Harnessimp: load mob 3705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 112: `Harnessimp: transfer Pardner 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.

<<20>>
```

</details>

#### Pardner

Same on both (16 lines).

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
There is a wimpy aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 113: `Pardner: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pardner goes to sleep.

<<20>>
```

</details>

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<20>>
```

</details>

### Step 114: `Brawlo: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo has arrived.
The wimpy aggressive monster's claw scratches Pardner.

<<20>>
```

</details>

#### Brawlo

Same on both (16 lines).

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
Pardner is sleeping here.
There is a wimpy aggressive monster leashed here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
The wimpy aggressive monster's claw scratches Pardner.

<<20>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches you.
The wimpy aggressive monster is in excellent condition.

<<16>>
```

</details>

### Step 115: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
Brawlo's slash scratches the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
Your slash scratches the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses you.
Your pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
Brawlo's slash scratches the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<16>>
```

</details>

### Step 116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 139, port 139.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 117: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses you.
Your pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<16>>
```

</details>

### Step 118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 262, port 262.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 119: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce misses the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches you.
Your pierce misses the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some small wounds and bruises.

<<15>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 367, port 367.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 121: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
The wimpy aggressive monster has quite a few wounds.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses you.
Your pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
The wimpy aggressive monster has quite a few wounds.

<<15>>
```

</details>

### Step 122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 482, port 482.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 123: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some big nasty wounds and scratches.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches you.
Your pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
The wimpy aggressive monster has some big nasty wounds and scratches.

<<14>>
```

</details>

### Step 124: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 506, port 506.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 125: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Your slash misses the wimpy aggressive monster.
The wimpy aggressive monster looks pretty hurt.

<<20>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw scratches you.
Your pierce scratches the wimpy aggressive monster.
Brawlo's slash misses the wimpy aggressive monster.
The wimpy aggressive monster looks pretty hurt.

<<11>>
```

</details>

### Step 126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 619, port 619.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 127: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Brawlo's slash scratches the wimpy aggressive monster.
The wimpy aggressive monster is DEAD!!
You hear the wimpy aggressive monster's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses Pardner.
Pardner's pierce scratches the wimpy aggressive monster.
Your slash scratches the wimpy aggressive monster.
The wimpy aggressive monster is DEAD!!
You receive 206 experience points.
You hear the wimpy aggressive monster's death cry.

<<20>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The wimpy aggressive monster's claw misses you.
Your pierce scratches the wimpy aggressive monster.
Brawlo's slash scratches the wimpy aggressive monster.
The wimpy aggressive monster is DEAD!!
You receive 202 experience points.
You hear the wimpy aggressive monster's death cry.

<<11>>
```

</details>

### Step 128: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 735, port 735.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 129: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<11>>
```

</details>

### Step 130: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 131: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 735, port 735.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 132: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<11>>
```

</details>

### Step 133: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 134: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 135: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 136: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1807
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 137: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<20>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Swordpupil is here.

<<11>>
```

</details>

### Step 138: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<20>>
```

</details>

### Step 139: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<20>>
```

</details>

### Step 141: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: thief  Align: 0  Gold: 0  Silver: 0  Exp: 1708
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 142: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Pilferer is here.
Brawlo the Swordpupil is here.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 143: `Harnessimp: advance Brawlo 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 144: `Harnessimp: set skill Brawlo all 75`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 146: `Harnessimp: advance Pardner 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 147: `Harnessimp: set skill Pardner all 75`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 148: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<95>>
```

</details>

### Step 149: `Brawlo: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<114>>
```

</details>

### Step 150: `Brawlo: autosplit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold splitting set.

<<114>>
```

</details>

### Step 151: `Brawlo: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       OFF
autogold       ON
autoloot       OFF
autosac        OFF
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<114>>
```

</details>

### Step 152: `Harnessimp: rngseed 141005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Harnessimp: load mob 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<95>>
```

</details>

### Step 154: `Harnessimp: string char vagabond name foe vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Harnessimp: set char foe gold 37`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 156: `Harnessimp: set char foe silver 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 157: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<95>>
```

</details>

### Step 158: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<95>>
```

</details>

### Step 159: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The vagabond wields a dagger.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<95>>
```

</details>

### Step 160: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash grazes the vagabond.
The vagabond has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.

<<95>>
```

</details>

### Step 161: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Pardner's pierce scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Your slash grazes the vagabond.
Pardner's pierce scratches the vagabond.
The vagabond has some small wounds and bruises.

<<114>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Your pierce scratches the vagabond.
The vagabond has some small wounds and bruises.

<<95>>
```

</details>

### Step 162: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 245, port 245.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 163: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce misses the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Pardner's pierce misses the vagabond.
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce misses the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond has quite a few wounds.

<<95>>
```

</details>

### Step 164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 273, port 273.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 165: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce misses the vagabond.
Your slash scratches the vagabond.
The vagabond has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has quite a few wounds.

<<95>>
```

</details>

### Step 166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 398, port 398.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 167: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce misses the vagabond.
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond has quite a few wounds.

<<95>>
```

</details>

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 526, port 526.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 169: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce misses the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the vagabond's attack with your shield.
The vagabond's stab misses you.
Pardner's pierce misses the vagabond.
Your slash scratches the vagabond.
The vagabond has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce misses the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has quite a few wounds.

<<95>>
```

</details>

### Step 170: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 652, port 652.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 171: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
Pardner's pierce scratches the vagabond.
Your slash grazes the vagabond.
Your slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<112>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<95>>
```

</details>

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 696, port 696.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
Your slash misses the vagabond.
Your slash grazes the vagabond.
The vagabond has some big nasty wounds and scratches.

<<112>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond has some big nasty wounds and scratches.

<<95>>
```

</details>

### Step 174: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 824, port 824.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 175: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Pardner's pierce scratches the vagabond.
Your slash grazes the vagabond.
The vagabond looks pretty hurt.

<<112>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond looks pretty hurt.

<<95>>
```

</details>

### Step 176: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 961, port 961.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 177: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce misses the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
You parry the vagabond's attack.
Pardner's pierce misses the vagabond.
Your slash grazes the vagabond.
Your slash scratches the vagabond.
The vagabond looks pretty hurt.

<<112>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce misses the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond looks pretty hurt.

<<95>>
```

</details>

### Step 178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1092, port 1092.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 179: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce misses the vagabond.
Your slash scratches the vagabond.
The vagabond is in awful condition.

<<112>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is in awful condition.

<<95>>
```

</details>

### Step 180: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1120, port 1120.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 181: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond's stab misses Brawlo.
The vagabond's trip misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
The vagabond's stab misses you.
The vagabond's trip misses you.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
The vagabond is in awful condition.

<<110>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond's stab misses Brawlo.
The vagabond's trip misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is in awful condition.

<<95>>
```

</details>

### Step 182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1260, port 1260.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 183: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
Your slash misses the vagabond.
The vagabond is in awful condition.

<<110>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
The vagabond is in awful condition.

<<95>>
```

</details>

### Step 184: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1377, port 1377.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 185: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce misses the vagabond.
Your slash scratches the vagabond.
The vagabond is in awful condition.

<<110>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is in awful condition.

<<95>>
```

</details>

### Step 186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1501, port 1501.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 187: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
The vagabond is DEAD!!
The vagabond's leg is sliced from his dead body.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
The vagabond is DEAD!!
You receive 1 experience points.
The vagabond's leg is sliced from his dead body.

<<110>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
The vagabond is DEAD!!
You receive 2 experience points.
The vagabond's leg is sliced from his dead body.

<<95>>
```

</details>

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1519, port 1519.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 189: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1519, port 1519.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 191: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 192: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 193: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<95>>
```

</details>

### Step 194: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<95>>
```

</details>

### Step 195: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
The corpse of the vagabond holds:
     a dagger
     55 silver coins and 37 gold coins

<<114>>
```

</details>

### Step 196: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo gets a dagger from the corpse of the vagabond.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text
You get a dagger from the corpse of the vagabond.
You get 55 silver coins and 37 gold coins from the corpse of the vagabond.
You split 55 silver coins. Your share is 28 silver.
You split 37 gold coins. Your share is 19 gold.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo gets a dagger from the corpse of the vagabond.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the vagabond.
Brawlo splits 55 silver and 37 gold coins, giving you 27 silver and 18 gold.


<<95>>
```

</details>

### Step 197: `Brawlo: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo drops a dagger.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dagger.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo drops a dagger.

<<95>>
```

</details>

### Step 198: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<95>>
```

</details>

### Step 199: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 200: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 19  Silver: 28  Exp: 10001
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autogold autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 201: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 95/95  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: thief  Align: 0  Gold: 18  Silver: 27  Exp: 10002
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
Carry number: 5  Carry weight: 12
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1867, port 1867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 203: `Harnessimp: advance Pardner 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<95>>
```

</details>

### Step 204: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 205: `Brawlo: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<114>>
```

</details>

### Step 206: `Brawlo: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse looting set.

<<114>>
```

</details>

### Step 207: `Brawlo: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic corpse sacrificing set.

<<114>>
```

</details>

### Step 208: `Brawlo: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       OFF
autogold       OFF
autoloot       ON
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<114>>
```

</details>

### Step 209: `Harnessimp: rngseed 141006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 210: `Harnessimp: load mob 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<186>>
```

</details>

### Step 211: `Harnessimp: string char vagabond name foe vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 212: `Harnessimp: set char foe gold 37`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 213: `Harnessimp: set char foe silver 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 214: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<186>>
```

</details>

### Step 215: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<186>>
```

</details>

### Step 216: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The vagabond wields a dagger.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<186>>
```

</details>

### Step 217: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses the vagabond.
The vagabond is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the vagabond.

<<186>>
```

</details>

### Step 218: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash scratches the vagabond.
Pardner's pierce misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash scratches the vagabond.
Pardner's pierce misses the vagabond.
The vagabond has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash scratches the vagabond.
Your pierce misses the vagabond.
The vagabond has a few scratches.

<<186>>
```

</details>

### Step 219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 133, port 133.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 220: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<114>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce scratches the vagabond.
Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<186>>
```

</details>

### Step 221: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 286, port 286.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 222: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond trips Brawlo, sending him to the ground.
The vagabond's trip scratches Brawlo.
Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
The vagabond trips you and you go down!
The vagabond's trip scratches you.
Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<112>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond trips Brawlo, sending him to the ground.
The vagabond's trip scratches Brawlo.
Your pierce scratches the vagabond.
Your pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond has quite a few wounds.

<<186>>
```

</details>

### Step 223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 328, port 328.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 224: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Pardner's pierce scratches the vagabond.
Your slash misses the vagabond.
The vagabond has quite a few wounds.

<<112>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
The vagabond has quite a few wounds.

<<186>>
```

</details>

### Step 225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 454, port 454.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 226: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's trip misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
The vagabond's trip misses you.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's trip misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash grazes the vagabond.
The vagabond has quite a few wounds.

<<186>>
```

</details>

### Step 227: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 594, port 594.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 228: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<186>>
```

</details>

### Step 229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 714, port 714.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 230: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<186>>
```

</details>

### Step 231: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 753, port 753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 232: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond tries to disarm Brawlo, but fails.
Pardner's pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
The vagabond tries to disarm you, but fails.
Pardner's pierce scratches the vagabond.
Your slash grazes the vagabond.
Your slash misses the vagabond.
The vagabond looks pretty hurt.

<<113>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond tries to disarm Brawlo, but fails.
Your pierce scratches the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash misses the vagabond.
The vagabond looks pretty hurt.

<<186>>
```

</details>

### Step 233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 892, port 892.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 234: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the vagabond's attack with your shield.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
The vagabond looks pretty hurt.

<<113>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond looks pretty hurt.

<<186>>
```

</details>

### Step 235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1027, port 1027.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 236: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond's trip misses Brawlo.
Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond's trip misses you.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
The vagabond looks pretty hurt.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond's trip misses Brawlo.
Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond looks pretty hurt.

<<186>>
```

</details>

### Step 237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1168, port 1168.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 238: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
Pardner's pierce scratches the vagabond.
Your slash misses the vagabond.
Your slash scratches the vagabond.
The vagabond is in awful condition.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Your pierce scratches the vagabond.
Brawlo's slash misses the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is in awful condition.

<<186>>
```

</details>

### Step 239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1204, port 1204.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 240: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is DEAD!!
You hear the vagabond's death cry.
Brawlo gets a dagger from the corpse of the vagabond.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the vagabond.
Brawlo sacrifices the corpse of the vagabond to Mota.

<<20>>
```

</details>

#### Brawlo

Same on both (15 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Pardner's pierce scratches the vagabond.
Your slash scratches the vagabond.
The vagabond is DEAD!!
You receive 1 experience points.
You hear the vagabond's death cry.
You get a dagger from the corpse of the vagabond.
You get 55 silver coins and 37 gold coins from the corpse of the vagabond.
You split 55 silver coins. Your share is 28 silver.
You split 37 gold coins. Your share is 19 gold.
Mota gives you 15 silver coins for your sacrifice.
You split 15 silver coins. Your share is 8 silver.

<<113>>
```

</details>

#### Pardner

Same on both (14 lines).

<details><summary>output</summary>

```text

Your pierce scratches the vagabond.
Brawlo's slash scratches the vagabond.
The vagabond is DEAD!!
You receive 0 experience points.
You hear the vagabond's death cry.
Brawlo gets a dagger from the corpse of the vagabond.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the vagabond.
Brawlo splits 55 silver and 37 gold coins, giving you 27 silver and 18 gold.

Brawlo splits 15 silver coins. Your share is 7 silver.
Brawlo sacrifices the corpse of the vagabond to Mota.

<<186>>
```

</details>

### Step 241: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1331, port 1331.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 242: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 243: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1331, port 1331.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 244: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 245: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 246: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 247: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 248: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<114>>
```

</details>

### Step 249: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no corpse here.

<<114>>
```

</details>

### Step 250: `Brawlo: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo drops a dagger.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dagger.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo drops a dagger.

<<186>>
```

</details>

### Step 251: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 252: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 253: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 38  Silver: 64  Exp: 10002
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 16
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autoloot autosac autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 254: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 36  Silver: 61  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 255: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1692, port 1692.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 256: `Brawlo: autoloot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Autolooting removed.

<<114>>
```

</details>

### Step 257: `Brawlo: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Automatic gold looting set.

<<114>>
```

</details>

### Step 258: `Brawlo: autolist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (16 lines).

<details><summary>output</summary>

```text
   action     status
---------------------
autoassist     ON
autoexit       OFF
autogold       ON
autoloot       OFF
autosac        ON
autosplit      ON
compact mode   OFF
prompt         ON
combine items  ON
Your corpse is safe from thieves.
You cannot be summoned.
You accept followers.

<<114>>
```

</details>

### Step 259: `Harnessimp: rngseed 141007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 260: `Harnessimp: load mob 3064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the drunk!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the drunk!

<<186>>
```

</details>

### Step 261: `Harnessimp: string char drunk name foe drunk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: set char foe gold 37`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 263: `Harnessimp: set char foe silver 55`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 264: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<186>>
```

</details>

### Step 265: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the drunk.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the drunk.

<<186>>
```

</details>

### Step 266: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The drunk wields a dagger.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The drunk wields a dagger.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The drunk wields a dagger.

<<186>>
```

</details>

### Step 267: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash scratches the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches the drunk.
The drunk has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the drunk.

<<186>>
```

</details>

### Step 268: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the drunk.
Pardner's pierce scratches the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the drunk's attack with your shield.
Your slash scratches the drunk.
Pardner's pierce scratches the drunk.
The drunk has quite a few wounds.

<<114>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the drunk.
Your pierce scratches the drunk.
The drunk has quite a few wounds.

<<186>>
```

</details>

### Step 269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 243, port 243.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 270: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the drunk.
Pardner's pierce scratches the drunk.
Brawlo's slash grazes the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the drunk's attack.
Pardner's pierce scratches the drunk.
Pardner's pierce scratches the drunk.
Your slash grazes the drunk.
The drunk has some big nasty wounds and scratches.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the drunk.
Your pierce scratches the drunk.
Brawlo's slash grazes the drunk.
The drunk has some big nasty wounds and scratches.

<<186>>
```

</details>

### Step 271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 278, port 278.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 272: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The drunk's stab misses Brawlo.
Pardner's pierce scratches the drunk.
Brawlo's slash scratches the drunk.
Brawlo's slash grazes the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The drunk's stab misses you.
Pardner's pierce scratches the drunk.
Your slash scratches the drunk.
Your slash grazes the drunk.
The drunk looks pretty hurt.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The drunk's stab misses Brawlo.
Your pierce scratches the drunk.
Brawlo's slash scratches the drunk.
Brawlo's slash grazes the drunk.
The drunk looks pretty hurt.

<<186>>
```

</details>

### Step 273: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 405, port 405.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 274: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The drunk's stab misses Brawlo.
Pardner's pierce scratches the drunk.
Brawlo's slash misses the drunk.
Brawlo's slash scratches the drunk.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The drunk's stab misses you.
Pardner's pierce scratches the drunk.
Your slash misses the drunk.
Your slash scratches the drunk.
The drunk is in awful condition.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The drunk's stab misses Brawlo.
Your pierce scratches the drunk.
Brawlo's slash misses the drunk.
Brawlo's slash scratches the drunk.
The drunk is in awful condition.

<<186>>
```

</details>

### Step 275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 542, port 542.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 276: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the drunk.
Brawlo's slash misses the drunk.
Brawlo's slash grazes the drunk.
The drunk is DEAD!!
The drunk's heart is torn from his chest.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the drunk.
Brawlo sacrifices the corpse of the drunk to Mota.

<<20>>
```

</details>

#### Brawlo

Same on both (15 lines).

<details><summary>output</summary>

```text

You parry the drunk's attack.
Pardner's pierce scratches the drunk.
Your slash misses the drunk.
Your slash grazes the drunk.
The drunk is DEAD!!
You receive 0 experience points.
The drunk's heart is torn from his chest.
You get 55 silver coins and 37 gold coins from the corpse of the drunk.
You split 55 silver coins. Your share is 28 silver.
You split 37 gold coins. Your share is 19 gold.
Mota gives you 6 silver coins for your sacrifice.
You split 6 silver coins. Your share is 3 silver.

<<114>>
```

</details>

#### Pardner

Same on both (14 lines).

<details><summary>output</summary>

```text

Your pierce scratches the drunk.
Brawlo's slash misses the drunk.
Brawlo's slash grazes the drunk.
The drunk is DEAD!!
You receive 0 experience points.
The drunk's heart is torn from his chest.
Brawlo gets 55 silver coins and 37 gold coins from the corpse of the drunk.
Brawlo splits 55 silver and 37 gold coins, giving you 27 silver and 18 gold.

Brawlo splits 6 silver coins. Your share is 3 silver.
Brawlo sacrifices the corpse of the drunk to Mota.

<<186>>
```

</details>

### Step 277: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 672, port 672.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 278: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 672, port 672.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 280: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 281: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 282: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 283: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 284: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<114>>
```

</details>

### Step 285: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no corpse here.

<<114>>
```

</details>

### Step 286: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 287: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 288: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 95  Exp: 10002
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosac autogold autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 289: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 91  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 925, port 925.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 291: `Brawlo: autogold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Autogold removed.

<<114>>
```

</details>

### Step 292: `Brawlo: autosac`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Autosacrificing removed.

<<114>>
```

</details>

### Step 293: `Brawlo: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<114>>
```

</details>

### Step 294: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 295: `Harnessimp: rngseed 141008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 296: `Harnessimp: load mob 3701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the blob!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the blob!

<<186>>
```

</details>

### Step 297: `Harnessimp: string char blob name foe blob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 298: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the blob.

<<186>>
```

</details>

### Step 299: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
Pardner's pierce misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the blob's attack.
Your slash misses the blob.
Your slash misses the blob.
Pardner's pierce misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
Your pierce misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 131, port 131.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 301: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash scratches the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches you.
Pardner's pierce misses the blob.
Your slash scratches the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches Brawlo.
You block the blob's attack with your shield.
Your pierce misses the blob.
Brawlo's slash scratches the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 302: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 164, port 164.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 303: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 282, port 282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 305: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blob's trip misses Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the blob's attack with your shield.
The blob's trip misses you.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
The blob's trip misses Brawlo.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 306: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 426, port 426.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 307: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the blob's attack with your shield.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 308: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 554, port 554.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 309: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
The blob's trip misses Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The blob's digestion misses you.
The blob's trip misses you.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
You parry the blob's attack.
The blob's trip misses Brawlo.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 599, port 599.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 311: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The blob's digestion misses you.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 312: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 727, port 727.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 313: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob is in excellent condition.

<<186>>
```

</details>

### Step 314: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 857, port 857.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 315: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce scratches the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce scratches the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 316: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 995, port 995.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 317: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash scratches the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash scratches the blob.
Your slash misses the blob.
The blob has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash scratches the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1039, port 1039.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 319: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the blob's attack with your shield.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1169, port 1169.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 321: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blob's trip misses Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
The blob's trip misses you.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the blob's attack.
The blob's trip misses Brawlo.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 322: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1315, port 1315.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 323: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches Brawlo.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches you.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

The blob's digestion scratches Brawlo.
You block the blob's attack with your shield.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1462, port 1462.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 325: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the blob's attack with your shield.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 326: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1492, port 1492.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 327: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 328: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1615, port 1615.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 329: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the blob's attack with your shield.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the blob's attack.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 330: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1754, port 1754.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 331: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 332: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1900, port 1900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 333: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
The blob's trip misses Brawlo.
Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The blob's digestion misses you.
The blob's trip misses you.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The blob's digestion misses Brawlo.
You parry the blob's attack.
The blob's trip misses Brawlo.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 334: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1928, port 1928.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 335: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Your slash misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 336: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2052, port 2052.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 337: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the blob.
Brawlo's slash misses the blob.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Pardner's pierce misses the blob.
Your slash misses the blob.
The blob has a few scratches.

<<113>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the blob's attack.
Your pierce misses the blob.
Brawlo's slash misses the blob.
The blob has a few scratches.

<<186>>
```

</details>

### Step 338: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2183, port 2183.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 339: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 340: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2183, port 2183.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 341: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 342: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 343: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 344: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 345: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 346: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 347: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 95  Exp: 10002
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 348: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 91  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2538, port 2538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 350: `Harnessimp: rngseed 141009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 351: `Harnessimp: load mob 9512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Nabil!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Nabil!

<<186>>
```

</details>

### Step 352: `Harnessimp: string char nabil name foe nabil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 353: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Nabil is unaffected by Brawlo's slash!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
Nabil is unaffected by your slash!
Nabil dodges your attack.
Nabil is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Nabil is unaffected by Brawlo's slash!

<<186>>
```

</details>

### Step 354: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds Brawlo.
Nabil is unaffected by Pardner's pierce!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds you.
Nabil parries your attack.
Nabil dodges your attack.
Nabil is unaffected by Pardner's pierce!
Nabil is in excellent condition.

<<96>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds Brawlo.
Nabil is unaffected by your pierce!
Nabil is in excellent condition.

<<186>>
```

</details>

### Step 355: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 198, port 198.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 356: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Nabil's pound injures Brawlo.
Nabil tries to disarm Brawlo, but fails.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by Brawlo's slash!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Nabil's pound injures you.
Nabil tries to disarm you, but fails.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by your slash!
Nabil is in excellent condition.

<<82>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Nabil's pound injures Brawlo.
Nabil tries to disarm Brawlo, but fails.
Nabil is unaffected by your pierce!
Nabil is unaffected by Brawlo's slash!
Nabil is in excellent condition.

<<186>>
```

</details>

### Step 357: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 231, port 231.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 358: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds Brawlo.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by Brawlo's slash!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds you.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by your slash!
Nabil is in excellent condition.

<<66>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Nabil's pound wounds Brawlo.
Nabil is unaffected by your pierce!
Nabil is unaffected by Brawlo's slash!
Nabil is in excellent condition.

<<186>>
```

</details>

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 364, port 364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 360: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Nabil's pound mauls Brawlo.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by Brawlo's slash!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Nabil's pound mauls you.
Nabil is unaffected by Pardner's pierce!
Nabil is unaffected by your slash!
Nabil is in excellent condition.

<<44>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Nabil's pound mauls Brawlo.
Nabil is unaffected by your pierce!
Nabil is unaffected by Brawlo's slash!
Nabil is in excellent condition.

<<186>>
```

</details>

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 489, port 489.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 362: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges Nabil.

<<44>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges Nabil.

<<186>>
```

</details>

### Step 363: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 489, port 489.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 365: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
Pardner the Cut-Throat is here.

<<44>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<186>>
```

</details>

### Step 366: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 367: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 368: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 369: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 95  Exp: 10002
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 370: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 371: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 372: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 373: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<186>>
```

</details>

### Step 374: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 91  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 375: `Brawlo: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<114>>
```

</details>

### Step 376: `Pardner: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard

<<186>>
```

</details>

### Step 377: `Harnessimp: rngseed 141010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 378: `Harnessimp: load mob 3066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created an alley cat!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created an alley cat!

<<186>>
```

</details>

### Step 379: `Harnessimp: load mob 3066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created an alley cat!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created an alley cat!

<<186>>
```

</details>

### Step 380: `Harnessimp: string char cat name foe cat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 381: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses an alley cat.
An alley cat is in excellent condition.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses an alley cat.

<<186>>
```

</details>

### Step 382: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches Brawlo.
An alley cat screams and attacks!
Brawlo's slash scratches an alley cat.
Brawlo's slash scratches an alley cat.
Pardner's pierce scratches an alley cat.
Pardner's pierce scratches an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (15 lines).

<details><summary>output</summary>

```text

You dodge an alley cat's attack.
An alley cat's scratch scratches you.
An alley cat screams and attacks!
You parry an alley cat's attack.
You parry an alley cat's attack.
You parry an alley cat's attack.
You block an alley cat's attack with your shield.
Your slash scratches an alley cat.
Your slash scratches an alley cat.
Pardner's pierce scratches an alley cat.
Pardner's pierce scratches an alley cat.
An alley cat is in awful condition.

<<113>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches Brawlo.
An alley cat screams and attacks!
Brawlo's slash scratches an alley cat.
Brawlo's slash scratches an alley cat.
Your pierce scratches an alley cat.
Your pierce scratches an alley cat.
An alley cat is in awful condition.

<<186>>
```

</details>

### Step 383: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 465, port 465.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 384: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches an alley cat.
An alley cat is DEAD!!
An alley cat spills his guts all over the floor.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You parry an alley cat's attack.
You block an alley cat's attack with your shield.
You dodge an alley cat's attack.
You parry an alley cat's attack.
Pardner's pierce scratches an alley cat.
An alley cat is DEAD!!
You receive 0 experience points.
An alley cat spills his guts all over the floor.

<<113>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches an alley cat.
An alley cat is DEAD!!
You receive 0 experience points.
An alley cat spills his guts all over the floor.

<<186>>
```

</details>

### Step 385: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 608, port 608.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 386: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses Brawlo.
Brawlo's slash scratches an alley cat.
Pardner's pierce scratches an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses you.
You parry an alley cat's attack.
Your slash scratches an alley cat.
Pardner's pierce scratches an alley cat.
An alley cat has quite a few wounds.

<<113>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses Brawlo.
Brawlo's slash scratches an alley cat.
Your pierce scratches an alley cat.
An alley cat has quite a few wounds.

<<186>>
```

</details>

### Step 387: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 648, port 648.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 388: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses Brawlo.
Pardner's pierce scratches an alley cat.
Brawlo's slash scratches an alley cat.
Brawlo's slash scratches an alley cat.
An alley cat is DEAD!!
You hear an alley cat's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses you.
You block an alley cat's attack with your shield.
Pardner's pierce scratches an alley cat.
Your slash scratches an alley cat.
Your slash scratches an alley cat.
An alley cat is DEAD!!
You receive 0 experience points.
You hear an alley cat's death cry.

<<113>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses Brawlo.
Your pierce scratches an alley cat.
Brawlo's slash scratches an alley cat.
Brawlo's slash scratches an alley cat.
An alley cat is DEAD!!
You receive 0 experience points.
You hear an alley cat's death cry.

<<186>>
```

</details>

### Step 389: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 791, port 791.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 390: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 900, port 900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 392: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 993, port 993.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 394: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 395: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 993, port 993.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 396: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1097, port 1097.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 398: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1187, port 1187.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 400: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1280, port 1280.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 402: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 403: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1280, port 1280.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 404: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1382, port 1382.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 406: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1480, port 1480.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 408: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 409: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1573, port 1573.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 410: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 411: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1573, port 1573.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 412: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<113>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 413: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 414: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1573, port 1573.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 415: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Cut-Throat is here.
Harnessimp the Swordpupil is here.

<<113>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<186>>
```

</details>

### Step 416: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 417: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 418: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 419: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 95  Exp: 10002
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 420: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 421: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 422: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 423: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<186>>
```

</details>

### Step 424: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 91  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 425: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 426: `Harnessimp: rngseed 141011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 427: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<186>>
```

</details>

### Step 428: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<186>>
```

</details>

### Step 429: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 430: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Brawlo's slash grazes the cityguard.
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch injures Brawlo.
The cityguard's punch injures Brawlo.
Brawlo's slash grazes the cityguard.
Brawlo's slash grazes the cityguard.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text
Your slash grazes the cityguard.
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch injures you.
The cityguard's punch injures you.
You block the cityguard's attack with your shield.
Your slash grazes the cityguard.
Your slash grazes the cityguard.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
The cityguard has a few scratches.

<<90>>
```

</details>

#### Pardner

Same on both (12 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the cityguard.
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch injures Brawlo.
The cityguard's punch injures Brawlo.
Brawlo's slash grazes the cityguard.
Brawlo's slash grazes the cityguard.
Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 431: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 432: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 374, port 374.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard falls flat on his face.
The cityguard's punch hits Brawlo.
The cityguard falls flat on her face.
Pardner's pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
You evade the cityguard's bash, causing him to fall flat on his face.
The cityguard's punch hits you.
You evade the cityguard's bash, causing her to fall flat on her face.
Pardner's pierce scratches the cityguard.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<80>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard falls flat on his face.
The cityguard's punch hits Brawlo.
The cityguard falls flat on her face.
Your pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 433: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 434: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 445, port 445.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch hits Brawlo.
The cityguard's punch grazes Brawlo.
Pardner's pierce misses the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
The cityguard's punch grazes you.
Pardner's pierce misses the cityguard.
Your slash misses the cityguard.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<61>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
The cityguard's punch grazes Brawlo.
Your pierce misses the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 435: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 436: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 511, port 511.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch injures Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch injures you.
You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<48>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch injures Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 437: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 438: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 547, port 547.

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch hits Brawlo.
The cityguard's punch hits Brawlo.
The cityguard's punch injures Brawlo.
The cityguard tries to disarm Brawlo, but fails.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
The cityguard's punch hits you.
You sure are BLEEDING!
The cityguard's punch injures you.
You sure are BLEEDING!
The cityguard tries to disarm you, but fails.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
Your slash grazes the cityguard.
The cityguard has some small wounds and bruises.

<<11>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
The cityguard's punch hits Brawlo.
The cityguard's punch injures Brawlo.
The cityguard tries to disarm Brawlo, but fails.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash grazes the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 439: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 440: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 636, port 636.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<11>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 441: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 442: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 706, port 706.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
Your slash grazes the cityguard.
The cityguard has some small wounds and bruises.

<<11>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash grazes the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 443: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 444: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 782, port 782.

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch grazes Brawlo.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The cityguard's punch grazes you.
You sure are BLEEDING!
You parry the cityguard's attack.
You parry the cityguard's attack.
You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
Your slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<3>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch grazes Brawlo.
Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 445: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 446: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 846, port 846.

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch hits Brawlo.
Brawlo is mortally wounded, and will die soon, if not aided.
The cityguard's punch hits Brawlo.
Brawlo is DEAD!!
Brawlo splatters blood on your armor.
Pardner's pierce scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits you.
You are mortally wounded, and will die soon, if not aided.
You have been KILLED!!


<<1>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits Brawlo.
Brawlo is mortally wounded, and will die soon, if not aided.
The cityguard's punch hits Brawlo.
Brawlo is DEAD!!
Brawlo splatters blood on your armor.
Your pierce scratches the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 447: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 448: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 893, port 893.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 450: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Brawlo is lying here.
Pardner the Cut-Throat is here.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo arrives from a puff of smoke.

<<186>>
```

</details>

### Step 451: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 452: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 453: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<186>>
```

</details>

### Step 454: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 95  Exp: 10051
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 0  Carry weight: 3
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 455: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Brawlo is lying here.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 456: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 457: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 458: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<186>>
```

</details>

### Step 459: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 91  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 460: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Brawlo gets a war banner from the corpse of Brawlo.
Brawlo gets a sub issue vest from the corpse of Brawlo.
Brawlo gets a sub issue sword from the corpse of Brawlo.
Brawlo gets a sub issue shield from the corpse of Brawlo.
Brawlo gets a map of the city of Midgaard from the corpse of Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You get a war banner from the corpse of Brawlo.
You get a sub issue vest from the corpse of Brawlo.
You get a sub issue sword from the corpse of Brawlo.
You get a sub issue shield from the corpse of Brawlo.
You get a map of the city of Midgaard from the corpse of Brawlo.

<<114>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo gets a war banner from the corpse of Brawlo.
Brawlo gets a sub issue vest from the corpse of Brawlo.
Brawlo gets a sub issue sword from the corpse of Brawlo.
Brawlo gets a sub issue shield from the corpse of Brawlo.
Brawlo gets a map of the city of Midgaard from the corpse of Brawlo.

<<186>>
```

</details>

### Step 461: `Brawlo: sacrifice corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo sacrifices the corpse of Brawlo to Mota.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Mota gives you 30 silver coins for your sacrifice.
You split 30 silver coins. Your share is 15 silver.

<<114>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo splits 30 silver coins. Your share is 15 silver.
Brawlo sacrifices the corpse of Brawlo to Mota.

<<186>>
```

</details>

### Step 462: `Brawlo: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo wears a sub issue shield as a shield.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue vest on his torso.
Brawlo lights a war banner and holds it.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You wear a sub issue shield as a shield.
You wield a sub issue sword.
You are skilled with a sub issue sword.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo wears a sub issue shield as a shield.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue vest on his torso.
Brawlo lights a war banner and holds it.

<<186>>
```

</details>

### Step 463: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<114>>
```

</details>

### Step 464: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 465: `Harnessimp: rngseed 141012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 466: `Harnessimp: load mob 3143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the mayor!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the mayor!

<<186>>
```

</details>

### Step 467: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<186>>
```

</details>

### Step 468: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 469: `Harnessimp: set char foe hp 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 470: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 471: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo's slash scratches the beggar.
Brawlo's slash grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
Your slash scratches the beggar.
Your slash grazes the beggar.
The beggar has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the beggar.
Brawlo's slash grazes the beggar.

<<186>>
```

</details>

### Step 472: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo's slash scratches the beggar.
Pardner's pierce scratches the beggar.
Pardner's pierce scratches the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
Your slash scratches the beggar.
Pardner's pierce scratches the beggar.
Pardner's pierce scratches the beggar.
The beggar has a few scratches.

<<111>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo's slash scratches the beggar.
Your pierce scratches the beggar.
Your pierce scratches the beggar.
The beggar has a few scratches.

<<186>>
```

</details>

### Step 473: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 193, port 193.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 474: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the beggar.
Brawlo's slash grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
Pardner's pierce misses the beggar.
Your slash grazes the beggar.
The beggar has a few scratches.

<<111>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the beggar.
Brawlo's slash grazes the beggar.
The beggar has a few scratches.

<<186>>
```

</details>

### Step 475: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 340, port 340.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 476: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the beggar.
Brawlo's slash scratches the beggar.
Brawlo's slash grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
Pardner's pierce scratches the beggar.
Your slash scratches the beggar.
Your slash grazes the beggar.
The beggar has some small wounds and bruises.

<<111>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the beggar.
Brawlo's slash scratches the beggar.
Brawlo's slash grazes the beggar.
The beggar has some small wounds and bruises.

<<186>>
```

</details>

### Step 477: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 387, port 387.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 478: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the beggar.
Pardner's pierce scratches the beggar.
Brawlo's slash misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
Pardner's pierce scratches the beggar.
Pardner's pierce scratches the beggar.
Your slash misses the beggar.
The beggar has some small wounds and bruises.

<<111>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the beggar.
Your pierce scratches the beggar.
Brawlo's slash misses the beggar.
The beggar has some small wounds and bruises.

<<186>>
```

</details>

### Step 479: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 529, port 529.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 480: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Brawlo.
Pardner's pierce scratches the beggar.
Brawlo's slash grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the beggar's attack.
The beggar's trip misses you.
Pardner's pierce scratches the beggar.
Your slash grazes the beggar.
The beggar has some small wounds and bruises.

<<111>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Brawlo.
Your pierce scratches the beggar.
Brawlo's slash grazes the beggar.
The beggar has some small wounds and bruises.

<<186>>
```

</details>

### Step 481: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 681, port 681.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 482: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Pardner's pierce scratches the beggar.
Brawlo's slash misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
Pardner's pierce scratches the beggar.
Your slash misses the beggar.
The beggar has some small wounds and bruises.

<<111>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Your pierce scratches the beggar.
Brawlo's slash misses the beggar.
The beggar has some small wounds and bruises.

<<186>>
```

</details>

### Step 483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 830, port 830.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 484: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<111>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 485: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 486: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 830, port 830.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 487: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Cut-Throat is here.
Harnessimp the Swordpupil is here.

<<111>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<186>>
```

</details>

### Step 488: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 489: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 490: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 491: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10051
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 492: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 493: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 494: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 495: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<186>>
```

</details>

### Step 496: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 497: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<186>>
```

</details>

### Step 498: `Brawlo: wimpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Wimpy set to 22 hit points.

<<114>>
```

</details>

### Step 499: `Harnessimp: rngseed 141013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 500: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<186>>
```

</details>

### Step 501: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 502: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<186>>
```

</details>

### Step 503: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<186>>
```

</details>

### Step 504: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<186>>
```

</details>

### Step 505: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
Your slash misses the cityguard.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.

<<186>>
```

</details>

### Step 506: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard gets a wild look in her eyes.
Brawlo's slash grazes the cityguard.
Pardner's pierce scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
The cityguard gets a wild look in her eyes.
Your slash grazes the cityguard.
Pardner's pierce scratches the cityguard.
The cityguard has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard gets a wild look in her eyes.
Brawlo's slash grazes the cityguard.
Your pierce scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 192, port 192.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 508: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
The cityguard tries to disarm Brawlo, but fails.
Pardner's pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
The cityguard's pound injures you.
The cityguard tries to disarm you, but fails.
Pardner's pierce scratches the cityguard.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<99>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
The cityguard tries to disarm Brawlo, but fails.
Your pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 509: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 244, port 244.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 510: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<91>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 511: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 392, port 392.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 512: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<91>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard parries your attack.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 531, port 531.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 514: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
Pardner's pierce scratches the cityguard.
The cityguard parries your attack.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<75>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 689, port 689.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 516: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
Pardner's pierce scratches the cityguard.
Your slash grazes the cityguard.
The cityguard has a few scratches.

<<62>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash grazes the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 721, port 721.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 518: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner's pierce misses the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
Pardner's pierce misses the cityguard.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<62>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Your pierce misses the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 865, port 865.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 520: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<48>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 521: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1013, port 1013.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 522: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has a few scratches.

<<48>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has a few scratches.

<<186>>
```

</details>

### Step 523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1159, port 1159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 524: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound misses Brawlo.
The cityguard's pound injures Brawlo.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's pound misses you.
The cityguard's pound injures you.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Your slash scratches the cityguard.
The cityguard has some small wounds and bruises.

<<35>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's pound misses Brawlo.
The cityguard's pound injures Brawlo.
Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1210, port 1210.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 526: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
Your slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<35>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the cityguard.
The cityguard parries your attack.
Brawlo's slash misses the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1368, port 1368.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 528: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You sure are BLEEDING!
PANIC! You couldn't escape!
Pardner's pierce scratches the cityguard.
Your slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<19>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 529: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1518, port 1518.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 530: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Your slash scratches the cityguard.
Your slash scratches the cityguard.
The cityguard has some small wounds and bruises.

<<19>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash scratches the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 531: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1698, port 1698.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 532: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo leaves up.
Brawlo has fled!
Pardner's pierce scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (17 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
You sure are BLEEDING!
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
You flee from combat!
You lost 10 exp.

<<3>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo leaves up.
Brawlo has fled!
Your pierce scratches the cityguard.
The cityguard has some small wounds and bruises.

<<186>>
```

</details>

### Step 533: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1714, port 1714.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 534: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<186>>
```

</details>

### Step 535: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 536: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1821, port 1821.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 537: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Cut-Throat is here.
Harnessimp the Swordpupil is here.

<<3>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo arrives from a puff of smoke.

<<186>>
```

</details>

### Step 538: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 539: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 540: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 541: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 22
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 542: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<186>>
```

</details>

### Step 543: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<186>>
```

</details>

### Step 544: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<186>>
```

</details>

### Step 545: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<186>>
```

</details>

### Step 546: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 186/186  Mana: 138/138  Move: 214/214  Practices: 24
Lv: 20  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 20000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 547: `Brawlo: wimpy 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Wimpy set to 0 hit points.

<<114>>
```

</details>

### Step 548: `Harnessimp: advance Pardner 40`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 40.

<<186>>
```

</details>

### Step 549: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 550: `Harnessimp: rngseed 141014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 551: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<363>>
```

</details>

### Step 552: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 553: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<363>>
```

</details>

### Step 554: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<363>>
```

</details>

### Step 555: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<363>>
```

</details>

### Step 556: `Harnessimp: force foe kill Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
The cityguard is in excellent condition.

<<363>>
```

</details>

### Step 557: `Pardner: flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner leaves up.
Pardner has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner leaves up.
Pardner has fled!

<<114>>
```

</details>

#### Pardner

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
Hassan is here, waiting to dispense some justice.
You flee from combat!
You snuck away safely.

<<363>>
```

</details>

### Step 558: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<114>>
```

</details>

### Step 559: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 560: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 151, port 151.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 561: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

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

<<114>>
```

</details>

### Step 562: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 563: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 564: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 565: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 566: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 567: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 568: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 569: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 570: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 40000
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 571: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 572: `Harnessimp: rngseed 141015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 573: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<363>>
```

</details>

### Step 574: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 575: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<363>>
```

</details>

### Step 576: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<363>>
```

</details>

### Step 577: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<363>>
```

</details>

### Step 578: `Harnessimp: force foe kill Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard tries to disarm Pardner, but fails.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard tries to disarm Pardner, but fails.

<<114>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You parry the cityguard's attack.
The cityguard tries to disarm you, but fails.
The cityguard is in excellent condition.

<<363>>
```

</details>

### Step 579: `Pardner: flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner leaves up.
Pardner has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner leaves up.
Pardner has fled!

<<114>>
```

</details>

#### Pardner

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
Hassan is here, waiting to dispense some justice.
You flee from combat!
You lost 10 exp.

<<363>>
```

</details>

### Step 580: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<114>>
```

</details>

### Step 581: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 582: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 44, port 44.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 583: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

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

<<114>>
```

</details>

### Step 584: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 585: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 586: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 587: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 588: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 589: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 590: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 591: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 592: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 593: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 594: `Harnessimp: rngseed 141016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 595: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<363>>
```

</details>

### Step 596: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 597: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<363>>
```

</details>

### Step 598: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<363>>
```

</details>

### Step 599: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<363>>
```

</details>

### Step 600: `Harnessimp: force foe kill Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard tries to disarm Pardner, but fails.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard tries to disarm Pardner, but fails.

<<114>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
The cityguard tries to disarm you, but fails.
The cityguard is in excellent condition.

<<363>>
```

</details>

### Step 601: `Pardner: flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner leaves up.
Pardner has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner leaves up.
Pardner has fled!

<<114>>
```

</details>

#### Pardner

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
Hassan is here, waiting to dispense some justice.
You flee from combat!
You snuck away safely.

<<363>>
```

</details>

### Step 602: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<114>>
```

</details>

### Step 603: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 604: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 166, port 166.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 605: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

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

<<114>>
```

</details>

### Step 606: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 607: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 608: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 609: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 610: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 611: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 612: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 613: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 614: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 615: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 616: `Harnessimp: rngseed 141017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 617: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!

<<363>>
```

</details>

### Step 618: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 619: `Harnessimp: load obj 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a mace!

<<363>>
```

</details>

### Step 620: `Harnessimp: give mace foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a mace to the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a mace to the cityguard.

<<363>>
```

</details>

### Step 621: `Harnessimp: force foe wield mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard wields a mace.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard wields a mace.

<<363>>
```

</details>

### Step 622: `Harnessimp: force foe kill Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cityguard's attack.
You parry the cityguard's attack.
The cityguard is in excellent condition.

<<363>>
```

</details>

### Step 623: `Pardner: flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text
PANIC! You couldn't escape!
The cityguard is in excellent condition.

<<363>>
```

</details>

### Step 624: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
Pardner's pierce scratches the cityguard.
The cityguard dodges your attack.
Your slash misses the cityguard.
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Your pierce scratches the cityguard.
Brawlo's slash misses the cityguard.
Brawlo's slash scratches the cityguard.
The cityguard has a few scratches.

<<363>>
```

</details>

### Step 625: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 237, port 237.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 626: `Pardner: flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner leaves up.
Pardner has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Pardner leaves up.
Pardner has fled!
The cityguard has a few scratches.

<<114>>
```

</details>

#### Pardner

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
Hassan is here, waiting to dispense some justice.
You flee from combat!
You snuck away safely.

<<363>>
```

</details>

### Step 627: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the cityguard.

<<114>>
```

</details>

### Step 628: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 629: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 243, port 243.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 630: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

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

<<114>>
```

</details>

### Step 631: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 632: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 633: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 634: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 635: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 636: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 637: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 638: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 639: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 640: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 641: `Brawlo: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo stops using a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stops using a sub issue sword.

<<363>>
```

</details>

### Step 642: `Harnessimp: rngseed 141018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 643: `Harnessimp: load mob 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<363>>
```

</details>

### Step 644: `Harnessimp: string char monster name foe monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 645: `Harnessimp: set char foe hp 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 646: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 647: `Harnessimp: set char foe hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 648: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the wimpy monster.

<<363>>
```

</details>

### Step 649: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Brawlo grazes the wimpy monster.
Brawlo grazes the wimpy monster.
Pardner's pierce scratches the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches you.
You graze the wimpy monster.
You graze the wimpy monster.
Pardner's pierce scratches the wimpy monster.
The wimpy monster is in awful condition.

<<113>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Brawlo grazes the wimpy monster.
Brawlo grazes the wimpy monster.
Your pierce scratches the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 650: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 178, port 178.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 651: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<113>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 652: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 325, port 325.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 653: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce misses the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches you.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce misses the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<112>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Your pierce scratches the wimpy monster.
Your pierce misses the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 654: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 368, port 368.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 655: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches you.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<110>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 656: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 545, port 545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 657: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the wimpy monster's attack.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<110>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 658: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 726, port 726.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 659: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches you.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<109>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw scratches Brawlo.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 660: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 873, port 873.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 661: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Brawlo misses the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the wimpy monster's attack with your shield.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
You miss the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<109>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Brawlo misses the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 662: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 923, port 923.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 663: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
Brawlo misses the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
You miss the wimpy monster.
The wimpy monster is in awful condition.

<<109>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
Brawlo misses the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 664: `Harnessimp: rngstat`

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

### Step 665: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the wimpy monster's attack with your shield.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<109>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is in awful condition.

<<363>>
```

</details>

### Step 666: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1241, port 1241.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 667: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is DEAD!!
You hear the wimpy monster's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
Pardner's pierce scratches the wimpy monster.
Pardner's pierce scratches the wimpy monster.
You graze the wimpy monster.
The wimpy monster is DEAD!!
You receive 0 experience points.
You hear the wimpy monster's death cry.

<<109>>
```

</details>

#### Pardner

Same on both (10 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Your pierce scratches the wimpy monster.
Your pierce scratches the wimpy monster.
Brawlo grazes the wimpy monster.
The wimpy monster is DEAD!!
You receive 0 experience points.
You hear the wimpy monster's death cry.

<<363>>
```

</details>

### Step 668: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1396, port 1396.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 669: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<109>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 670: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 671: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 672: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1662, port 1662.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 673: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Master Thief is here.
Harnessimp the Swordpupil is here.

<<109>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 674: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 675: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 676: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 677: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 678: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 679: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 680: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 681: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 682: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 683: `Harnessimp: goto 3728`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<363>>
```

</details>

### Step 684: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.

<<363>>
```

</details>

### Step 685: `Harnessimp: rngseed 141019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 686: `Harnessimp: load mob 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy monster!

<<114>>
```

</details>

### Step 687: `Harnessimp: string char monster name foe monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 688: `Harnessimp: set char foe hp 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 689: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 690: `Harnessimp: set char foe hp 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 691: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 692: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 693: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 156, port 156.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 694: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the wimpy monster.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the wimpy monster's attack with your shield.
You graze the wimpy monster.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 695: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 320, port 320.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 696: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the wimpy monster's attack with your shield.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 697: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 340, port 340.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 698: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the wimpy monster.
Brawlo misses the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the wimpy monster's attack with your shield.
You graze the wimpy monster.
You miss the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 699: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 473, port 473.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 700: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Brawlo grazes the wimpy monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
You graze the wimpy monster.
The wimpy monster is in awful condition.

<<114>>
```

</details>

### Step 701: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 613, port 613.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 702: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses Brawlo.
Brawlo grazes the wimpy monster.
The wimpy monster leaves north.
The wimpy monster has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The wimpy monster's claw misses you.
You graze the wimpy monster.
The wimpy monster leaves north.
The wimpy monster has fled!

<<114>>
```

</details>

### Step 703: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 745, port 745.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 704: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 705: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

### Step 706: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the wimpy monster.

<<114>>
```

</details>

### Step 707: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Master Thief is here.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<363>>
```

</details>

### Step 708: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 709: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 745, port 745.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 710: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.
Pardner the Master Thief is here.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 711: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 712: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 713: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 714: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 715: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<363>>
```

</details>

### Step 716: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 717: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 718: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 719: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 720: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo wields a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You wield a sub issue sword.
You are skilled with a sub issue sword.

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wields a sub issue sword.

<<363>>
```

</details>

### Step 721: `Harnessimp: rngseed 141020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 722: `Harnessimp: load mob 3027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the knight!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the knight!

<<363>>
```

</details>

### Step 723: `Harnessimp: string char knight name foe knight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 724: `Harnessimp: force foe kill Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ok.
The knight's punch MUTILATES Pardner!
The knight sends Pardner sprawling with a powerful bash.
Pardner's pierce scratches the knight.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The knight's punch MUTILATES Pardner!
The knight sends Pardner sprawling with a powerful bash.
Pardner's pierce scratches the knight.
The knight parries your attack.
The knight dodges your attack.
The knight parries your attack.
The knight has a few scratches.

<<114>>
```

</details>

#### Pardner

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the knight's attack.
You dodge the knight's attack.
You dodge the knight's attack.
You dodge the knight's attack.
The knight's punch MUTILATES you!
You parry the knight's attack.
You parry the knight's attack.
The knight sends you sprawling with a powerful bash!
Your pierce scratches the knight.
The knight has a few scratches.

<<315>>
```

</details>

### Step 725: `Pardner: drop`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Pardner has lost his link.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner has lost his link.
The knight has a few scratches.

<<114>>
```

</details>

### Step 726: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The knight's punch DISEMBOWELS Brawlo!
Pardner's pierce misses the knight.
Brawlo's slash misses the knight.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The knight's punch DISEMBOWELS you!
That really did HURT!
Pardner's pierce misses the knight.
Your slash misses the knight.
The knight has a few scratches.

<<73>>
```

</details>

### Step 727: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 325, port 325.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 728: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The knight's punch DISEMBOWELS Pardner!
Pardner prays for transportation!
The knight's punch DISEMBOWELS Brawlo!
Pardner's pierce misses the knight.
Brawlo's slash misses the knight.
Brawlo's slash misses the knight.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The knight's punch DISEMBOWELS Pardner!
Pardner prays for transportation!
The knight's punch DISEMBOWELS you!
That really did HURT!
Pardner's pierce misses the knight.
Your slash misses the knight.
Your slash misses the knight.
The knight has a few scratches.

<<31>>
```

</details>

### Step 729: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 512, port 512.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 730: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The knight's punch MUTILATES Brawlo!
Brawlo is mortally wounded, and will die soon, if not aided.
Pardner's pierce misses the knight.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The knight's punch MUTILATES you!
You are mortally wounded, and will die soon, if not aided.

<<-8>>
```

</details>

### Step 731: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 568, port 568.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 732: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner's pierce scratches the knight.

<<20>>
```

</details>

### Step 733: `Harnessimp: rngstat`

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

### Step 734: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The knight's punch MUTILATES Pardner!
Pardner prays for transportation!
The knight's punch MUTILATES Pardner!
Pardner's pierce misses the knight.

<<20>>
```

</details>

### Step 735: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 929, port 929.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 736: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The knight tries to disarm Pardner, but fails.
Pardner's pierce scratches the knight.

<<20>>
```

</details>

### Step 737: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1136, port 1136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 738: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 739: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 740: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 197/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 741: `login Pardner`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Pardner: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner has reconnected.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<197>>
```

</details>

### Step 742: `Pardner: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<197>>
```

</details>

### Step 743: `Pardner: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo is mortally wounded.
Harnessimp the Swordpupil is here.

<<197>>
```

</details>

### Step 744: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 745: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1136, port 1136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 746: `Harnessimp: transfer Brawlo 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't see anything but stars!

<<-8>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<197>>
```

</details>

### Step 747: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<114>>
```

</details>

### Step 748: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<114>>
```

</details>

### Step 749: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<114>>
```

</details>

### Step 750: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 114/114  Mana: 118/118  Move: 154/154  Practices: 14
Lv: 10  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 10041
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 751: `Harnessimp: transfer Pardner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

Pardner disappears in a mushroom cloud.
Pardner arrives from a puff of smoke.

<<114>>
```

</details>

#### Pardner

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Combatant is here.
Harnessimp the Swordpupil is here.

<<197>>
```

</details>

### Step 752: `Harnessimp: restore Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<363>>
```

</details>

### Step 753: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 754: `Pardner: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<363>>
```

</details>

### Step 755: `Harnessimp: stat char Pardner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Pardner
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
Hp: 363/363  Mana: 178/178  Move: 334/334  Practices: 44
Lv: 40  Class: thief  Align: 0  Gold: 54  Silver: 106  Exp: 39990
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
Hit: 1  Dam: 0  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 15
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: Brawlo  Leader: Brawlo  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 756: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<114>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 757: `Pardner: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Pardner stops following you.

<<114>>
```

</details>

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Brawlo.

<<363>>
```

</details>

### Step 758: `Harnessimp: advance Brawlo 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Lowering a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  NNNNOOOO ****
You are now level 1.

<<10>>
```

</details>

### Step 759: `Harnessimp: set char Brawlo hp 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 760: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<12>>
```

</details>

### Step 761: `Brawlo: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo stops using a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stops using a sub issue sword.

<<363>>
```

</details>

### Step 762: `Harnessimp: rngseed 141021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 763: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<363>>
```

</details>

### Step 764: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 765: `Harnessimp: set char foe hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 766: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 767: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating scratches Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
The beggar is in excellent condition.

<<11>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.

<<363>>
```

</details>

### Step 768: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
The beggar's trip misses Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
The beggar's trip misses you.
You miss the beggar.
The beggar is in excellent condition.

<<11>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
The beggar's trip misses Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 769: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 152, port 152.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 770: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You miss the beggar.
The beggar is in excellent condition.

<<11>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 771: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 283, port 283.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 772: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
That really did HURT!
You graze the beggar.
The beggar has a few scratches.

<<7>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 773: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 413, port 413.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 774: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
That really did HURT!
You sure are BLEEDING!
You miss the beggar.
The beggar has a few scratches.

<<2>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 775: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 542, port 542.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 776: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You are stunned, but will probably recover.

<<-2>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<363>>
```

</details>

### Step 777: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 553, port 553.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 778: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 779: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<363>>
```

</details>

### Step 780: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: -2/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: stunned  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 781: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 782: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 782, port 782.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 783: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 784: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1011, port 1011.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 785: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 786: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1120, port 1120.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 787: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 788: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1350, port 1350.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 789: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 790: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1462, port 1462.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 791: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 792: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1687, port 1687.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 793: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 794: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1804, port 1804.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 795: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 796: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2030, port 2030.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 797: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 798: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2136, port 2136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 799: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 800: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2364, port 2364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 801: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<1>>
```

</details>

### Step 802: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 803: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 804: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2479, port 2479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 805: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 806: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2715, port 2715.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 807: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 808: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2822, port 2822.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 809: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 810: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3050, port 3050.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 811: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 812: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3154, port 3154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 813: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 814: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3374, port 3374.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 815: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 816: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3484, port 3484.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 817: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 818: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3706, port 3706.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 819: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 820: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3816, port 3816.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 821: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 822: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4055, port 4055.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 823: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<4>>
```

</details>

### Step 824: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 825: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 4/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 37  Hunger: 37  Full: 26  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 826: `Harnessimp: set char Brawlo hp 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 827: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Pardner the Master Thief is here.
Harnessimp the Swordpupil is here.

<<4>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 828: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<100>>
```

</details>

### Step 829: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<100>>
```

</details>

### Step 830: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<100>>
```

</details>

### Step 831: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no corpse here.

<<100>>
```

</details>

### Step 832: `Brawlo: sacrifice corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find it.

<<100>>
```

</details>

### Step 833: `Brawlo: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wields a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You wield a sub issue sword.
You are skilled with a sub issue sword.

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wields a sub issue sword.

<<363>>
```

</details>

### Step 834: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<100>>
```

</details>

### Step 835: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 836: `Harnessimp: set char Brawlo hp 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 837: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<12>>
```

</details>

### Step 838: `Brawlo: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo stops using a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stops using a sub issue sword.

<<363>>
```

</details>

### Step 839: `Harnessimp: rngseed 141022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 840: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<363>>
```

</details>

### Step 841: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 842: `Harnessimp: set char foe hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 843: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 844: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating grazes Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
That really did HURT!
The beggar is in excellent condition.

<<7>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.

<<363>>
```

</details>

### Step 845: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<7>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 846: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 145, port 145.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 847: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
That really did HURT!
You sure are BLEEDING!
You miss the beggar.
The beggar has a few scratches.

<<4>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 848: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 295, port 295.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 849: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You sure are BLEEDING!
You graze the beggar.
The beggar has a few scratches.

<<1>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 850: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 318, port 318.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 851: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<1>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 852: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 364, port 364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 853: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
You miss the beggar.
The beggar has a few scratches.

<<1>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the beggar.

<<363>>
```

</details>

### Step 854: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 414, port 414.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 855: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You are stunned, but will probably recover.

<<-1>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<363>>
```

</details>

### Step 856: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 449, port 449.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 857: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are incapacitated and will slowly die, if not aided.

<<-3>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.

<<363>>
```

</details>

### Step 858: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 460, port 460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 859: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 860: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<363>>
```

</details>

### Step 861: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: -3/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: incapacitated  Wimpy: 0
Fighting: (none)
Thirst: 36  Hunger: 36  Full: 24  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 1
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 862: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 515, port 515.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 864: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 865: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 567, port 567.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 866: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 867: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 591, port 591.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 868: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 869: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 646, port 646.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 870: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 871: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 674, port 674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 872: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 873: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 728, port 728.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 874: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 875: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 756, port 756.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 876: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 877: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 817, port 817.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 878: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 879: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 846, port 846.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 880: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 881: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 898, port 898.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 882: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-3>>
```

</details>

### Step 883: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 884: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 885: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 924, port 924.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 886: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 887: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 975, port 975.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 888: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 889: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1002, port 1002.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 890: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 891: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1053, port 1053.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 892: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 893: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1080, port 1080.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 894: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 895: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1133, port 1133.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 896: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 897: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1157, port 1157.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 898: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is incapacitated and will slowly die, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are incapacitated and will slowly die, if not aided.

<<-4>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is incapacitated and will slowly die, if not aided.

<<363>>
```

</details>

### Step 899: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1214, port 1214.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 900: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1240, port 1240.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 902: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 903: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1298, port 1298.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 904: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-4>>
```

</details>

### Step 905: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 906: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 907: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1326, port 1326.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 908: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 909: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1376, port 1376.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 910: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 911: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1400, port 1400.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 912: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 913: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1453, port 1453.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 914: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 915: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1481, port 1481.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 916: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 917: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1532, port 1532.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 918: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 919: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1559, port 1559.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 920: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is incapacitated and will slowly die, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are incapacitated and will slowly die, if not aided.

<<-5>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is incapacitated and will slowly die, if not aided.

<<363>>
```

</details>

### Step 921: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1622, port 1622.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 922: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 923: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1649, port 1649.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 924: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 925: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1706, port 1706.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 926: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-5>>
```

</details>

### Step 927: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 928: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 929: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1734, port 1734.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 930: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 931: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1789, port 1789.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 932: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 933: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1816, port 1816.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 934: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 935: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1869, port 1869.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 936: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1897, port 1897.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 938: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 939: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1953, port 1953.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 940: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 941: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1979, port 1979.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 942: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 943: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2049, port 2049.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 944: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 945: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2076, port 2076.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 946: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 947: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2134, port 2134.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 948: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-5>>
```

</details>

### Step 949: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 950: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 951: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2187, port 2187.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 952: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 953: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2215, port 2215.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 954: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 955: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2273, port 2273.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 956: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 957: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2301, port 2301.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 958: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 959: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2354, port 2354.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 960: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 961: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2381, port 2381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 962: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-6>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 963: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2440, port 2440.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 964: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 965: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2466, port 2466.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 966: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 967: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2520, port 2520.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 968: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 969: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2549, port 2549.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 970: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-6>>
```

</details>

### Step 971: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 972: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 973: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2599, port 2599.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 974: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 975: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2626, port 2626.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 976: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 977: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2679, port 2679.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 978: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 979: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2704, port 2704.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 980: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 981: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2755, port 2755.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 982: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 983: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2783, port 2783.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 984: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-7>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 985: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2845, port 2845.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 986: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 987: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2870, port 2870.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 988: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 989: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2923, port 2923.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 990: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 991: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2948, port 2948.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 992: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-7>>
```

</details>

### Step 993: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 994: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: -7/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: mortally wounded  Wimpy: 0
Fighting: (none)
Thirst: 30  Hunger: 30  Full: 12  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 995: `Harnessimp: set char Brawlo hp 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 996: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You can't see anything but stars!

<<-7>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo disappears in a mushroom cloud.
Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 997: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<100>>
```

</details>

### Step 998: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<100>>
```

</details>

### Step 999: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<100>>
```

</details>

### Step 1000: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no corpse here.

<<100>>
```

</details>

### Step 1001: `Brawlo: sacrifice corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't find it.

<<100>>
```

</details>

### Step 1002: `Brawlo: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wields a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You wield a sub issue sword.
You are skilled with a sub issue sword.

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wields a sub issue sword.

<<363>>
```

</details>

### Step 1003: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<100>>
```

</details>

### Step 1004: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 1005: `Harnessimp: set char Brawlo hp 12`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1006: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<12>>
```

</details>

### Step 1007: `Brawlo: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo stops using a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stops using a sub issue sword.

<<363>>
```

</details>

### Step 1008: `Harnessimp: rngseed 141023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1009: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<363>>
```

</details>

### Step 1010: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1011: `Harnessimp: set char foe hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1012: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1013: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar's beating grazes Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes you.
That really did HURT!
The beggar is in excellent condition.

<<7>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.

<<363>>
```

</details>

### Step 1014: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<7>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 1015: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 60, port 60.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1016: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You miss the beggar.
The beggar has a few scratches.

<<5>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 1017: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 107, port 107.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1018: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
The beggar's trip misses you.
You miss the beggar.
The beggar has a few scratches.

<<5>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's trip misses Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 1019: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 152, port 152.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1020: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You miss the beggar.
The beggar has a few scratches.

<<3>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo misses the beggar.

<<363>>
```

</details>

### Step 1021: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 200, port 200.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1022: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
You miss the beggar.
The beggar has a few scratches.

<<3>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the beggar.

<<363>>
```

</details>

### Step 1023: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 214, port 214.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1024: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The beggar's beating misses you.
You graze the beggar.
The beggar has a few scratches.

<<3>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating misses Brawlo.
Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 1025: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 258, port 258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1026: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
You graze the beggar.
The beggar has a few scratches.

<<3>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 1027: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 303, port 303.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1028: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the beggar's attack with your shield.
You graze the beggar.
The beggar has a few scratches.

<<3>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the beggar.

<<363>>
```

</details>

### Step 1029: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 351, port 351.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1030: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches you.
You are stunned, but will probably recover.

<<-1>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<363>>
```

</details>

### Step 1031: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 364, port 364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1032: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-7>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The beggar's beating grazes Brawlo.
Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 1033: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 403, port 403.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1034: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1035: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<363>>
```

</details>

### Step 1036: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: -7/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: mortally wounded  Wimpy: 0
Fighting: (none)
Thirst: 30  Hunger: 30  Full: 12  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 1037: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-8>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 1038: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 460, port 460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1039: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1040: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 486, port 486.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1041: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1042: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 538, port 538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1043: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1044: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 563, port 563.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1045: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1046: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 618, port 618.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1047: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1048: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 645, port 645.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1049: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1050: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 698, port 698.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1051: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1052: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 725, port 725.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1053: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1054: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 784, port 784.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1055: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1056: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 809, port 809.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1057: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-8>>
```

</details>

### Step 1058: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1059: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-9>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 1060: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 873, port 873.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1061: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1062: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 903, port 903.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1063: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1064: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 955, port 955.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1065: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1066: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 981, port 981.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1067: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1068: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1038, port 1038.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1069: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1070: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1065, port 1065.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1071: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1072: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1118, port 1118.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1073: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1074: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1145, port 1145.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1075: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1076: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1201, port 1201.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1077: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1078: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1226, port 1226.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1079: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-9>>
```

</details>

### Step 1080: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1081: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are mortally wounded, and will die soon, if not aided.

<<-10>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo is mortally wounded, and will die soon, if not aided.

<<363>>
```

</details>

### Step 1082: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1284, port 1284.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1083: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1084: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1312, port 1312.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1085: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1086: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1369, port 1369.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1087: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1088: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1394, port 1394.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1089: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1090: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1444, port 1444.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1091: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1092: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1471, port 1471.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1093: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1094: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1525, port 1525.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1095: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1096: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1551, port 1551.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1097: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1098: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1605, port 1605.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1099: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1633, port 1633.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1101: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<-10>>
```

</details>

### Step 1102: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1103: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo is DEAD!!
You hear Brawlo's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You have been KILLED!!


<<1>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo is DEAD!!
You hear Brawlo's death cry.

<<363>>
```

</details>

### Step 1104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1696, port 1696.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1105: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<1>>
```

</details>

### Step 1106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1945, port 1945.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1107: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1108: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2072, port 2072.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1109: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1110: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2323, port 2323.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1111: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1112: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2452, port 2452.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1113: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2712, port 2712.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1115: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<1>>
```

</details>

### Step 1116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2847, port 2847.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1117: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<1>>
```

</details>

### Step 1118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3100, port 3100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1119: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3226, port 3226.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1121: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3468, port 3468.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1123: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<1>>
```

</details>

### Step 1124: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1125: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.
You feel better!

<<12>>
```

</details>

### Step 1126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3598, port 3598.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1127: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.
You feel someone protecting you.

<<12>>
```

</details>

### Step 1128: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3843, port 3843.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1129: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3965, port 3965.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1131: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<12>>
```

</details>

### Step 1132: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4226, port 4226.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1133: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4351, port 4351.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1135: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.
You feel better!

<<12>>
```

</details>

### Step 1136: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4598, port 4598.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1137: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4719, port 4719.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1139: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4985, port 4985.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1141: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5101, port 5101.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1143: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<12>>
```

</details>

### Step 1144: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5352, port 5352.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1145: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<12>>
```

</details>

### Step 1146: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1147: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1148: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5492, port 5492.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1149: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus noselacri'.

<<12>>
```

</details>

### Step 1150: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5744, port 5744.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1151: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<12>>
```

</details>

### Step 1152: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5873, port 5873.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1153: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1154: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6126, port 6126.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1155: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1156: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6256, port 6256.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1157: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6496, port 6496.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1159: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1160: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6613, port 6613.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1161: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the word 'fido'.
You feel righteous.

<<12>>
```

</details>

### Step 1162: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6876, port 6876.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1163: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7000, port 7000.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1165: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7265, port 7265.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1167: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<12>>
```

</details>

### Step 1168: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1169: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 12/12  Mana: 102/102  Move: 106/106  Practices: 14
Lv: 1  Class: warrior  Align: 0  Gold: 57  Silver: 110  Exp: 1000
Armor: pierce: 80  bash: 80  slash: 80  magic: 80
Hit: 6  Dam: 2  Saves: -5  Size: medium  Position: resting  Wimpy: 0
Fighting: (none)
Thirst: 24  Hunger: 24  Full: 0  Drunk: 0
Carry number: 0  Carry weight: 3
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'bless' modifies save vs spell by -5 for 46 hours with bits none, level 40.
Spell: 'bless' modifies hit roll by 5 for 46 hours with bits none, level 40.
Spell: 'armor' modifies armor class by -20 for 23 hours with bits none, level 40.

<<20>>
```

</details>

### Step 1170: `Harnessimp: set char Brawlo hp 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1171: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Brawlo is lying here.
Pardner the Master Thief is here.
Harnessimp the Swordpupil is here.

<<12>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 1172: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<100>>
```

</details>

### Step 1173: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<100>>
```

</details>

### Step 1174: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<363>>
```

</details>

### Step 1175: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo gets a war banner from the corpse of Brawlo.
Brawlo gets a sub issue vest from the corpse of Brawlo.
Brawlo gets a sub issue sword from the corpse of Brawlo.
Brawlo gets a sub issue shield from the corpse of Brawlo.
Brawlo gets a map of the city of Midgaard from the corpse of Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You get a war banner from the corpse of Brawlo.
You get a sub issue vest from the corpse of Brawlo.
You get a sub issue sword from the corpse of Brawlo.
You get a sub issue shield from the corpse of Brawlo.
You get a map of the city of Midgaard from the corpse of Brawlo.

<<100>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo gets a war banner from the corpse of Brawlo.
Brawlo gets a sub issue vest from the corpse of Brawlo.
Brawlo gets a sub issue sword from the corpse of Brawlo.
Brawlo gets a sub issue shield from the corpse of Brawlo.
Brawlo gets a map of the city of Midgaard from the corpse of Brawlo.

<<363>>
```

</details>

### Step 1176: `Brawlo: sacrifice corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo sacrifices the corpse of Brawlo to Mota.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota gives you 3 silver coins for your sacrifice.

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo sacrifices the corpse of Brawlo to Mota.

<<363>>
```

</details>

### Step 1177: `Brawlo: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo wears a sub issue shield as a shield.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue vest on his torso.
Brawlo lights a war banner and holds it.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You wear a sub issue shield as a shield.
You wield a sub issue sword.
You are skilled with a sub issue sword.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<100>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo wears a sub issue shield as a shield.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue vest on his torso.
Brawlo lights a war banner and holds it.

<<363>>
```

</details>

### Step 1178: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<100>>
```

</details>

### Step 1179: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<100>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 1180: `Harnessimp: advance Brawlo 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 5.

<<100>>
```

</details>

### Step 1181: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<143>>
```

</details>

### Step 1182: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 143/143  Mana: 110/110  Move: 130/130  Practices: 18
Lv: 5  Class: warrior  Align: 0  Gold: 57  Silver: 113  Exp: 5000
Armor: pierce: 75  bash: 75  slash: 75  magic: 79
Hit: 7  Dam: 2  Saves: -6  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 23  Hunger: 23  Full: 0  Drunk: 0
Carry number: 5  Carry weight: 17
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'bless' modifies save vs spell by -5 for 45 hours with bits none, level 40.
Spell: 'bless' modifies hit roll by 5 for 45 hours with bits none, level 40.
Spell: 'armor' modifies armor class by -20 for 22 hours with bits none, level 40.

<<20>>
```

</details>

### Step 1183: `Harnessimp: rngseed 141024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1184: `Harnessimp: load mob 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan!

<<143>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created Hassan!

<<363>>
```

</details>

### Step 1185: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1186: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Hassan dodges your attack.
Hassan is in excellent condition.

<<143>>
```

</details>

### Step 1187: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan gets a wild look in his eyes.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
That really did HURT!
Hassan's crush DISMEMBERS you!
That really did HURT!
Hassan gets a wild look in his eyes.
Hassan parries your attack.
Hassan parries your attack.
Hassan is in excellent condition.

<<47>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan gets a wild look in his eyes.

<<363>>
```

</details>

### Step 1188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 169, port 169.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1189: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Brawlo is mortally wounded, and will die soon, if not aided.
Hassan's crush MANGLES Brawlo!
Brawlo is DEAD!!
Brawlo's heart is torn from his chest.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES you!
You are mortally wounded, and will die soon, if not aided.
You have been KILLED!!


<<1>>
The healer utters the word 'fido'.
You feel righteous.

<<1>>
```

</details>

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Brawlo is mortally wounded, and will die soon, if not aided.
Hassan's crush MANGLES Brawlo!
Brawlo is DEAD!!
Brawlo's heart is torn from his chest.

<<363>>
```

</details>

### Step 1190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 306, port 306.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1191: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1192: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges Hassan.

<<363>>
```

</details>

### Step 1193: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<1>>
```

</details>

### Step 1194: `Brawlo: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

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

<<1>>
```

</details>

### Step 1195: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 1/143  Mana: 110/110  Move: 130/130  Practices: 18
Lv: 5  Class: warrior  Align: 0  Gold: 57  Silver: 113  Exp: 5000
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 6  Dam: 2  Saves: -5  Size: medium  Position: resting  Wimpy: 0
Fighting: (none)
Thirst: 23  Hunger: 23  Full: 0  Drunk: 0
Carry number: 0  Carry weight: 3
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player autoassist autosplit no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'bless' modifies save vs spell by -5 for 46 hours with bits none, level 40.
Spell: 'bless' modifies hit roll by 5 for 46 hours with bits none, level 40.

<<20>>
```

</details>

### Step 1196: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Brawlo is lying here.
     The torn-out heart of Brawlo is lying here.
Pardner the Master Thief is here.

<<20>>
```

</details>

### Step 1197: `Pardner: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<363>>
```

</details>

### Step 1198: `Pardner: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<363>>
```

</details>

### Step 1199: `Harnessimp: set obj corpse timer 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1200: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1201: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 560, port 560.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1202: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1203: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 685, port 685.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1204: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus sausabru'.

<<1>>
```

</details>

### Step 1205: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 943, port 943.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1206: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.
You feel someone protecting you.

<<1>>
```

</details>

### Step 1207: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1064, port 1064.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1208: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1209: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1319, port 1319.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1210: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1211: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1440, port 1440.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1212: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1213: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1710, port 1710.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1214: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1842, port 1842.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1216: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The corpse of Brawlo decays into dust.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.
You feel better!

<<28>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The corpse of Brawlo decays into dust.

<<363>>
```

</details>

### Step 1217: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2104, port 2104.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1218: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2226, port 2226.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1220: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<28>>
```

</details>

### Step 1221: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1222: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2472, port 2472.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1224: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2603, port 2603.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1226: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus noselacri'.

<<28>>
```

</details>

### Step 1227: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2848, port 2848.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1228: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2965, port 2965.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1230: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus sausabru'.

<<28>>
```

</details>

### Step 1231: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3223, port 3223.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1232: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3344, port 3344.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1234: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3601, port 3601.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1236: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'fido'.

<<28>>
```

</details>

### Step 1237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3719, port 3719.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1238: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<36>>
```

</details>

### Step 1239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3986, port 3986.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1240: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<36>>
```

</details>

### Step 1241: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4107, port 4107.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1242: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<36>>
```

</details>

### Step 1243: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1244: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A rolled up map is here.
     You see a sub issue shield here.
     You see a sub issue sword here.
     You see a sub issue vest here.
     (Glowing) A war banner is on the floor here.
     The torn-out heart of Brawlo is lying here.
Pardner the Master Thief is here.

<<20>>
```

</details>

### Step 1245: `Harnessimp: transfer Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (17 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A rolled up map is here.
     You see a sub issue shield here.
     You see a sub issue sword here.
     You see a sub issue vest here.
     (Glowing) A war banner is on the floor here.
     The torn-out heart of Brawlo is lying here.
Pardner the Master Thief is here.
Harnessimp the Swordpupil is here.

<<36>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo arrives from a puff of smoke.

<<363>>
```

</details>

### Step 1246: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<143>>
```

</details>

### Step 1247: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<143>>
```

</details>

### Step 1248: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You stand up.

<<143>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo stands up.

<<363>>
```

</details>

### Step 1249: `Brawlo: get all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo gets a map of the city of Midgaard.
Brawlo gets a sub issue shield.
Brawlo gets a sub issue sword.
Brawlo gets a sub issue vest.
Brawlo gets a war banner.
Brawlo gets the heart of Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
You get a map of the city of Midgaard.
You get a sub issue shield.
You get a sub issue sword.
You get a sub issue vest.
You get a war banner.
You get the heart of Brawlo.

<<143>>
```

</details>

#### Pardner

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo gets a map of the city of Midgaard.
Brawlo gets a sub issue shield.
Brawlo gets a sub issue sword.
Brawlo gets a sub issue vest.
Brawlo gets a war banner.
Brawlo gets the heart of Brawlo.

<<363>>
```

</details>

### Step 1250: `Brawlo: wear all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo lights a war banner and holds it.
Brawlo wears a sub issue vest on his torso.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue shield as a shield.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You light a war banner and hold it.
You wear a sub issue vest on your torso.
You wield a sub issue sword.
You are skilled with a sub issue sword.
You wear a sub issue shield as a shield.

<<143>>
```

</details>

#### Pardner

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo lights a war banner and holds it.
Brawlo wears a sub issue vest on his torso.
Brawlo wields a sub issue sword.
Brawlo wears a sub issue shield as a shield.

<<363>>
```

</details>

### Step 1251: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<143>>
```

</details>

### Step 1252: `Harnessimp: advance Brawlo 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 20.

<<143>>
```

</details>

### Step 1253: `Harnessimp: restore Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<303>>
```

</details>

### Step 1254: `Harnessimp: rngseed 141025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1255: `Harnessimp: load mob 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the vagabond!

<<363>>
```

</details>

### Step 1256: `Harnessimp: string char vagabond name foe vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1257: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a dagger!

<<363>>
```

</details>

### Step 1258: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a dagger to the vagabond.

<<363>>
```

</details>

### Step 1259: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The vagabond wields a dagger.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The vagabond wields a dagger.

<<363>>
```

</details>

### Step 1260: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo's slash scratches the vagabond.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
Your slash scratches the vagabond.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<303>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the vagabond.
Brawlo's slash misses the vagabond.

<<363>>
```

</details>

### Step 1261: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo's slash misses the vagabond.

<<363>>
```

</details>

### Step 1262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 166, port 166.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1263: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the vagabond's attack.
Your slash grazes the vagabond.
Your slash scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<301>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<363>>
```

</details>

### Step 1264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 332, port 332.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1265: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash grazes the vagabond.

<<363>>
```

</details>

### Step 1266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 475, port 475.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1267: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash grazes the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash grazes the vagabond.
You have become better at sword!
Your slash grazes the vagabond.
The vagabond has quite a few wounds.

<<301>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash grazes the vagabond.
Brawlo's slash grazes the vagabond.

<<363>>
```

</details>

### Step 1268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 506, port 506.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1269: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond tries to disarm Brawlo, but fails.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
The vagabond tries to disarm you, but fails.
Your slash scratches the vagabond.
The vagabond has quite a few wounds.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond tries to disarm Brawlo, but fails.
Brawlo's slash scratches the vagabond.

<<363>>
```

</details>

### Step 1270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 649, port 649.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1271: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Your slash scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<363>>
```

</details>

### Step 1272: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 803, port 803.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1273: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Your slash scratches the vagabond.
Your slash scratches the vagabond.
The vagabond has some big nasty wounds and scratches.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the vagabond.
Brawlo's slash scratches the vagabond.

<<363>>
```

</details>

### Step 1274: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 969, port 969.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1275: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the vagabond's attack.
Your slash grazes the vagabond.
The vagabond has some big nasty wounds and scratches.

<<301>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.

<<363>>
```

</details>

### Step 1276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 991, port 991.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1277: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the vagabond's attack.
Your slash grazes the vagabond.
Your slash grazes the vagabond.
Your slash scratches the vagabond.
The vagabond is in awful condition.

<<301>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
Brawlo's slash grazes the vagabond.
Brawlo's slash scratches the vagabond.

<<363>>
```

</details>

### Step 1278: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1162, port 1162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1279: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the vagabond.
Brawlo's slash grazes the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the vagabond's attack.
Your slash misses the vagabond.
Your slash grazes the vagabond.
The vagabond is in awful condition.

<<301>>
```

</details>

#### Pardner

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the vagabond.
Brawlo's slash grazes the vagabond.

<<363>>
```

</details>

### Step 1280: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1320, port 1320.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1281: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
The vagabond is DEAD!!
You hear the vagabond's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the vagabond's attack.
You parry the vagabond's attack.
Your slash grazes the vagabond.
The vagabond is DEAD!!
You receive 0 experience points.
You hear the vagabond's death cry.

<<301>>
```

</details>

#### Pardner

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the vagabond.
The vagabond is DEAD!!
You hear the vagabond's death cry.

<<363>>
```

</details>

### Step 1282: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1467, port 1467.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1283: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1284: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of the vagabond is lying here.
Brawlo the Knight is here.
Pardner the Master Thief is here.

<<20>>
```

</details>

### Step 1285: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1588, port 1588.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1287: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1288: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1779, port 1779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1289: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1808, port 1808.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1291: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1292: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1859, port 1859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1293: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1294: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1887, port 1887.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1295: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1939, port 1939.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1297: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1298: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1966, port 1966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1299: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2023, port 2023.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1301: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1302: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2049, port 2049.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1303: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2100, port 2100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1305: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1306: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1307: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1308: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2127, port 2127.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1309: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2194, port 2194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1311: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1312: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2218, port 2218.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1313: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1314: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2267, port 2267.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1315: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1316: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2295, port 2295.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1317: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2350, port 2350.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1319: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2377, port 2377.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1321: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1322: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2432, port 2432.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1323: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2458, port 2458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1325: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1326: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2511, port 2511.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1327: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1328: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1329: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1330: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2565, port 2565.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1331: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1332: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2607, port 2607.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1333: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1334: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2664, port 2664.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1335: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1336: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2693, port 2693.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1337: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1338: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2745, port 2745.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1339: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1340: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2769, port 2769.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1341: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1342: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2828, port 2828.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1343: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1344: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2855, port 2855.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1345: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1346: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2906, port 2906.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1347: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1348: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2932, port 2932.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1349: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1350: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1351: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1352: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2983, port 2983.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1353: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The heart of Brawlo decomposes.

<<303>>
```

</details>

### Step 1354: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3022, port 3022.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1355: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1356: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3080, port 3080.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1357: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1358: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3107, port 3107.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1359: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1360: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3159, port 3159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1361: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1362: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3185, port 3185.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1363: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3235, port 3235.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1365: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1366: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3262, port 3262.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1367: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1368: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3316, port 3316.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1369: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1370: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3343, port 3343.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1371: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1372: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1373: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1374: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3396, port 3396.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1375: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1376: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3435, port 3435.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1377: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1378: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3488, port 3488.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1379: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1380: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3514, port 3514.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1381: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1382: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3566, port 3566.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1383: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1384: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3592, port 3592.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1385: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1386: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3646, port 3646.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1387: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1388: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3677, port 3677.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1389: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1390: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3731, port 3731.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1391: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1392: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3758, port 3758.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1393: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1394: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1395: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1396: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3811, port 3811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1397: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The corpse of the vagabond decays into dust.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The corpse of the vagabond decays into dust.

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

The corpse of the vagabond decays into dust.

<<363>>
```

</details>

### Step 1398: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3848, port 3848.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1399: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1400: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3903, port 3903.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1401: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1402: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3931, port 3931.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1403: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1404: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3983, port 3983.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1405: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1406: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4009, port 4009.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1407: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1408: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4061, port 4061.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1409: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1410: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4086, port 4086.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1411: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1412: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4136, port 4136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1413: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1414: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4164, port 4164.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1415: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1416: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1417: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1418: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4220, port 4220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1419: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1420: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4290, port 4290.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1421: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1422: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4315, port 4315.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1423: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1424: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4368, port 4368.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1425: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1426: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4393, port 4393.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1427: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1428: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4449, port 4449.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1429: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1430: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4476, port 4476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1431: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1432: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4529, port 4529.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1433: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1434: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4556, port 4556.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1435: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1436: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4609, port 4609.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1437: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1438: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1439: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1440: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4635, port 4635.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1441: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1442: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4702, port 4702.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1443: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1444: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4731, port 4731.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1445: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1446: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4786, port 4786.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1447: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1448: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4811, port 4811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1449: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1450: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4868, port 4868.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1451: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1452: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4895, port 4895.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1453: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1454: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4952, port 4952.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1455: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1456: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4979, port 4979.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1457: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1458: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5035, port 5035.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1459: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1460: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1461: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Knight is here.
Pardner the Master Thief is here.

<<20>>
```

</details>

### Step 1462: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<363>>
```

</details>

### Step 1463: `Harnessimp: rngseed 141026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 141026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1464: `Harnessimp: goto 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Void
  You are floating in nothing.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<363>>
```

</details>

### Step 1465: `Harnessimp: transfer drunk 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The drunk arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1466: `Harnessimp: transfer beggar 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A beggar arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1467: `Harnessimp: transfer cat 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Azreal arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1468: `Harnessimp: transfer crier 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The town crier arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1469: `Harnessimp: transfer sparrow 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sparrow arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1470: `Harnessimp: transfer duck 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The duck arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1471: `Harnessimp: transfer swan 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The swan arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1472: `Harnessimp: transfer secretary 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Secretary of Hell arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

### Step 1473: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Void
  You are floating in nothing.
The Secretary of Hell sits here, watching the phones ring.
A swan is swimming around in the pond.
A duck is here, quacking happily.
A sparrow is flapping around on the ground.
The town crier is here, weeping quietly.
Azreal is here, licking himself.
A grubby beggar sits here in the filth.
A singing, happy drunk wanders around, singing about Moria.

<<20>>
```

</details>

### Step 1474: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1475: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1350, port 1350.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1476: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1477: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1414, port 1414.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1478: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1479: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1446, port 1446.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1480: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1481: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1514, port 1514.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1482: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1546, port 1546.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1484: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1485: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1613, port 1613.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1486: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1487: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1645, port 1645.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1488: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1489: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1708, port 1708.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1490: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1741, port 1741.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1492: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1493: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1807, port 1807.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1494: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1495: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1496: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sparrow wanders on home.

<<20>>
```

</details>

### Step 1497: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1863, port 1863.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1498: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1499: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1928, port 1928.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1500: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1501: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1962, port 1962.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1502: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1503: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2027, port 2027.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1504: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1505: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2058, port 2058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1506: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2120, port 2120.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1508: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1509: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2149, port 2149.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1510: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1511: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2212, port 2212.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1512: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2243, port 2243.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1514: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2305, port 2305.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1516: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1517: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1518: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2360, port 2360.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1520: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1521: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2421, port 2421.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1522: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2452, port 2452.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1524: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2514, port 2514.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1526: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2545, port 2545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1528: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1529: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2606, port 2606.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1530: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1531: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2640, port 2640.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1532: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1533: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2705, port 2705.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1534: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1535: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2744, port 2744.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1536: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1537: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2809, port 2809.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1538: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1539: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1540: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1541: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2891, port 2891.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1542: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1543: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2924, port 2924.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1544: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1545: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2993, port 2993.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1546: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3024, port 3024.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1548: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3090, port 3090.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1550: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1551: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3123, port 3123.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1552: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3185, port 3185.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1554: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1555: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3215, port 3215.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1556: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1557: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3274, port 3274.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1558: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1559: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3304, port 3304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1560: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1561: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1562: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1563: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3389, port 3389.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1564: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1565: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3420, port 3420.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1566: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1567: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3480, port 3480.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1568: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1569: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3515, port 3515.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1570: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1571: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3578, port 3578.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1572: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1573: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3609, port 3609.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1574: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3667, port 3667.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1576: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1577: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3699, port 3699.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1578: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1579: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3760, port 3760.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1580: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1581: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3789, port 3789.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1582: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1583: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1584: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1585: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3872, port 3872.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1586: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1587: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3900, port 3900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1588: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1589: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3963, port 3963.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1590: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1591: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3996, port 3996.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1592: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1593: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4057, port 4057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1594: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1595: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4087, port 4087.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1596: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1597: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4152, port 4152.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1598: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1599: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4184, port 4184.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1600: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1601: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4244, port 4244.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1602: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4276, port 4276.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1604: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1605: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1606: `step 23`

Passes: stock 23, port 23 (ran 23).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The town crier wanders on home.

<<20>>
```

</details>

### Step 1607: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4361, port 4361.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1608: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1609: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4389, port 4389.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1610: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1611: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4449, port 4449.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1612: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1613: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4477, port 4477.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1614: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1615: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4538, port 4538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1616: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1617: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4569, port 4569.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1618: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1619: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4627, port 4627.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1620: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1621: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4655, port 4655.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1622: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1623: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4712, port 4712.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1624: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1625: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4742, port 4742.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1626: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1627: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1628: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1629: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4816, port 4816.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1630: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1631: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4875, port 4875.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1632: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1633: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4906, port 4906.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1634: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1635: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4968, port 4968.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1636: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4999, port 4999.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1638: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1639: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5059, port 5059.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1640: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1641: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5089, port 5089.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1642: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1643: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5152, port 5152.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1644: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1645: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5181, port 5181.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1646: `step 23`

Passes: stock 23, port 23 (ran 23).

No output.

### Step 1647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5260, port 5260.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1648: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<303>>
```

</details>

### Step 1649: `Pardner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<363>>
```

</details>

### Step 1650: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Void
  You are floating in nothing.
The Secretary of Hell sits here, watching the phones ring.
A swan is swimming around in the pond.
A duck is here, quacking happily.
Azreal is here, licking himself.
A grubby beggar sits here in the filth.
A singing, happy drunk wanders around, singing about Moria.

<<20>>
```

</details>

### Step 1651: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1652: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Knight is here.
Pardner the Master Thief is here.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<303>>
```

</details>

#### Pardner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<363>>
```

</details>

### Step 1653: `Brawlo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (18 lines).

<details><summary>output</summary>

```text
You are Brawlo the Knight, level 20, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 303/303 hit, 140/140 mana, 220/220 movement.
You have 33 practices and 32 training sessions.
You are carrying 5/65 items with weight 17/215 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 20004 exp, and have 57 gold and 113 silver coins.
You need 996 exp to level.
Wimpy set to 0 hit points.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are barely protected from magic.
Hitroll: 7  Damroll: 2.
Alignment: 0.  You are neutral.

<<303>>
```

</details>

### Step 1654: `Pardner: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pardner

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Pardner the Master Thief, level 40, 17 years old (0 hours).
Race: human  Sex: male  Class: thief
You have 363/363 hit, 178/178 mana, 334/334 movement.
You have 44 practices and 42 training sessions.
You are carrying 5/91 items with weight 15/230 pounds.
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 16(16)  Con: 13(13)
You have scored 39990 exp, and have 54 gold and 106 silver coins.
You need 1010 exp to level.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 80  bash: 80  slash: 80  magic: 84
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 1  Damroll: 0.
Alignment: 0.  You are neutral.

<<363>>
```

</details>

### Step 1655: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Allowed in this run

None.

### Lagged steps

None.

### Fixed before this run (Task 14)

An earlier run of this sweep (at 5a126ff) found this hunk. It is a port bug, fixed test-first; the final run above has none.

| Hunk then | Step | Stock | Port | Class | Fix |
|---|---|---|---|---|---|
| 832.1 | Harnessimp: stat char Pardner (after Pardner's link dropped in the knight's fight) | Age: 17  Played: 0  Last Level: 0  Timer: 0 | Age: 17  Played: 0  Last Level: 0  Timer: 1 | DIVERGENCE | Stock game_loop_unix resets the idle timer for every descriptor in in_set (comm.c 736-738); a socket at end of file is readable, so the reset runs before read_from_descriptor fails and the link closes (739-746). The port closed a client its poll had found dead with no reset. Commit b74fed3, tests/gameplay/test_diff_fight_events.py. |

The Task 14 report (.superpowers/sdd/2026-10-12-parity-wave-4/task-14-report.md) lists each claimed branch's own text with its count in this report, and the planted divergences the sweeps caught.
