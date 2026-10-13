# Differential run: `fight_specs`

| | |
|---|---|
| Scenario | `fight_specs` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git e49675f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6 |
| Steps | 1530, 6910 passes |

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
| 8 | Harnessimp: rngseed 142000 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: advance Brawlo 30 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: set skill Brawlo all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: set char Brawlo hp 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 108 / 108 | same |
| 17 | Harnessimp: rngseed 142001 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: load mob 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: string char sorcerer name foe sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 23 | step 11 | 11 / 11 |  | same |
| 24 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 76 / 76 | same |
| 25 | step 11 | 11 / 11 |  | same |
| 26 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 142 / 142 | same |
| 27 | step 11 | 11 / 11 |  | same |
| 28 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 190 / 190 | same |
| 29 | step 11 | 11 / 11 |  | same |
| 30 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 258 / 258 | same |
| 31 | step 11 | 11 / 11 |  | same |
| 32 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 300 / 300 | same |
| 33 | step 11 | 11 / 11 |  | same |
| 34 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 374 / 374 | same |
| 35 | step 11 | 11 / 11 |  | same |
| 36 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 437 / 437 | same |
| 37 | step 11 | 11 / 11 |  | same |
| 38 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 499 / 499 | same |
| 39 | step 11 | 11 / 11 |  | same |
| 40 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 528 / 528 | same |
| 41 | step 11 | 11 / 11 |  | same |
| 42 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 576 / 576 | same |
| 43 | step 11 | 11 / 11 |  | same |
| 44 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 668 / 668 | same |
| 45 | step 11 | 11 / 11 |  | same |
| 46 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 773 / 773 | same |
| 47 | step 11 | 11 / 11 |  | same |
| 48 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 823 / 823 | same |
| 49 | step 11 | 11 / 11 |  | same |
| 50 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 872 / 872 | same |
| 51 | step 11 | 11 / 11 |  | same |
| 52 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 925 / 925 | same |
| 53 | step 11 | 11 / 11 |  | same |
| 54 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1014 / 1014 | same |
| 55 | step 11 | 11 / 11 |  | same |
| 56 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1051 / 1051 | same |
| 57 | step 11 | 11 / 11 |  | same |
| 58 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1102 / 1102 | same |
| 59 | step 11 | 11 / 11 |  | same |
| 60 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1148 / 1148 | same |
| 61 | step 11 | 11 / 11 |  | same |
| 62 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1218 / 1218 | same |
| 63 | step 11 | 11 / 11 |  | same |
| 64 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1243 / 1243 | same |
| 65 | step 11 | 11 / 11 |  | same |
| 66 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1303 / 1303 | same |
| 67 | step 11 | 11 / 11 |  | same |
| 68 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1363 / 1363 | same |
| 69 | step 11 | 11 / 11 |  | same |
| 70 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1405 / 1405 | same |
| 71 | step 11 | 11 / 11 |  | same |
| 72 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1428 / 1428 | same |
| 73 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1428 / 1428 | same |
| 75 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Brawlo: get sword | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1447 / 1447 | same |
| 85 | Harnessimp: rngseed 142002 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: load mob 2203 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: string char mage name foe mage | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 91 | step 11 | 11 / 11 |  | same |
| 92 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 146 / 146 | same |
| 93 | step 11 | 11 / 11 |  | same |
| 94 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 185 / 185 | same |
| 95 | step 11 | 11 / 11 |  | same |
| 96 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 236 / 236 | same |
| 97 | step 11 | 11 / 11 |  | same |
| 98 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 267 / 267 | same |
| 99 | step 11 | 11 / 11 |  | same |
| 100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 337 / 337 | same |
| 101 | step 11 | 11 / 11 |  | same |
| 102 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 379 / 379 | same |
| 103 | step 11 | 11 / 11 |  | same |
| 104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 415 / 415 | same |
| 105 | step 11 | 11 / 11 |  | same |
| 106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 442 / 442 | same |
| 107 | step 11 | 11 / 11 |  | same |
| 108 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 531 / 531 | same |
| 109 | step 11 | 11 / 11 |  | same |
| 110 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 600 / 600 | same |
| 111 | step 11 | 11 / 11 |  | same |
| 112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 646 / 646 | same |
| 113 | step 11 | 11 / 11 |  | same |
| 114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 668 / 668 | same |
| 115 | step 11 | 11 / 11 |  | same |
| 116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 718 / 718 | same |
| 117 | step 11 | 11 / 11 |  | same |
| 118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 808 / 808 | same |
| 119 | step 11 | 11 / 11 |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 855 / 855 | same |
| 121 | step 11 | 11 / 11 |  | same |
| 122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 880 / 880 | same |
| 123 | step 11 | 11 / 11 |  | same |
| 124 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 936 / 936 | same |
| 125 | step 11 | 11 / 11 |  | same |
| 126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 979 / 979 | same |
| 127 | step 11 | 11 / 11 |  | same |
| 128 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1026 / 1026 | same |
| 129 | step 11 | 11 / 11 |  | same |
| 130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1045 / 1045 | same |
| 131 | step 11 | 11 / 11 |  | same |
| 132 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1093 / 1093 | same |
| 133 | step 11 | 11 / 11 |  | same |
| 134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1140 / 1140 | same |
| 135 | step 11 | 11 / 11 |  | same |
| 136 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1196 / 1196 | same |
| 137 | step 11 | 11 / 11 |  | same |
| 138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1218 / 1218 | same |
| 139 | step 11 | 11 / 11 |  | same |
| 140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1260 / 1260 | same |
| 141 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1260 / 1260 | same |
| 143 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1284 / 1284 | same |
| 151 | Harnessimp: rngseed 142003 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: load mob 7201 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: string char senior name foe senior | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 157 | step 11 | 11 / 11 |  | same |
| 158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 159 | step 11 | 11 / 11 |  | same |
| 160 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 139 / 139 | same |
| 161 | step 11 | 11 / 11 |  | same |
| 162 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 157 / 157 | same |
| 163 | step 11 | 11 / 11 |  | same |
| 164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 229 / 229 | same |
| 165 | step 11 | 11 / 11 |  | same |
| 166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 273 / 273 | same |
| 167 | step 11 | 11 / 11 |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 320 / 320 | same |
| 169 | step 11 | 11 / 11 |  | same |
| 170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 338 / 338 | same |
| 171 | step 11 | 11 / 11 |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 393 / 393 | same |
| 173 | step 11 | 11 / 11 |  | same |
| 174 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 440 / 440 | same |
| 175 | step 11 | 11 / 11 |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 477 / 477 | same |
| 177 | step 11 | 11 / 11 |  | same |
| 178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 494 / 494 | same |
| 179 | step 11 | 11 / 11 |  | same |
| 180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 546 / 546 | same |
| 181 | step 11 | 11 / 11 |  | same |
| 182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 597 / 597 | same |
| 183 | step 11 | 11 / 11 |  | same |
| 184 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 642 / 642 | same |
| 185 | step 11 | 11 / 11 |  | same |
| 186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 673 / 673 | same |
| 187 | step 11 | 11 / 11 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 724 / 724 | same |
| 189 | step 11 | 11 / 11 |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 775 / 775 | same |
| 191 | step 11 | 11 / 11 |  | same |
| 192 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 816 / 816 | same |
| 193 | step 11 | 11 / 11 |  | same |
| 194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 835 / 835 | same |
| 195 | step 11 | 11 / 11 |  | same |
| 196 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 888 / 888 | same |
| 197 | step 11 | 11 / 11 |  | same |
| 198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 946 / 946 | same |
| 199 | step 11 | 11 / 11 |  | same |
| 200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1010 / 1010 | same |
| 201 | step 11 | 11 / 11 |  | same |
| 202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1031 / 1031 | same |
| 203 | step 11 | 11 / 11 |  | same |
| 204 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1096 / 1096 | same |
| 205 | step 11 | 11 / 11 |  | same |
| 206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1145 / 1145 | same |
| 207 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1172 / 1172 | same |
| 209 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1196 / 1196 | same |
| 217 | Harnessimp: rngseed 142004 | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: load mob 9202 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: string char cyclops name foe cyclops | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 223 | step 11 | 11 / 11 |  | same |
| 224 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 133 / 133 | same |
| 225 | step 11 | 11 / 11 |  | same |
| 226 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 166 / 166 | same |
| 227 | step 11 | 11 / 11 |  | same |
| 228 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 216 / 216 | same |
| 229 | step 11 | 11 / 11 |  | same |
| 230 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 267 / 267 | same |
| 231 | step 11 | 11 / 11 |  | same |
| 232 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 331 / 331 | same |
| 233 | step 11 | 11 / 11 |  | same |
| 234 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 358 / 358 | same |
| 235 | step 11 | 11 / 11 |  | same |
| 236 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 413 / 413 | same |
| 237 | step 11 | 11 / 11 |  | same |
| 238 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 468 / 468 | same |
| 239 | step 11 | 11 / 11 |  | same |
| 240 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 530 / 530 | same |
| 241 | step 11 | 11 / 11 |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 564 / 564 | same |
| 243 | step 11 | 11 / 11 |  | same |
| 244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 624 / 624 | same |
| 245 | step 11 | 11 / 11 |  | same |
| 246 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 697 / 697 | same |
| 247 | step 11 | 11 / 11 |  | same |
| 248 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 759 / 759 | same |
| 249 | step 11 | 11 / 11 |  | same |
| 250 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 793 / 793 | same |
| 251 | step 11 | 11 / 11 |  | same |
| 252 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 866 / 866 | same |
| 253 | step 11 | 11 / 11 |  | same |
| 254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 924 / 924 | same |
| 255 | step 11 | 11 / 11 |  | same |
| 256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1007 / 1007 | same |
| 257 | step 11 | 11 / 11 |  | same |
| 258 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1040 / 1040 | same |
| 259 | step 11 | 11 / 11 |  | same |
| 260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1103 / 1103 | same |
| 261 | step 11 | 11 / 11 |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1161 / 1161 | same |
| 263 | step 11 | 11 / 11 |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1218 / 1218 | same |
| 265 | step 11 | 11 / 11 |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1256 / 1256 | same |
| 267 | step 11 | 11 / 11 |  | same |
| 268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1310 / 1310 | same |
| 269 | step 11 | 11 / 11 |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1374 / 1374 | same |
| 271 | step 11 | 11 / 11 |  | same |
| 272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1439 / 1439 | same |
| 273 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1439 / 1439 | same |
| 275 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1439 / 1439 | same |
| 283 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: rngseed 142005 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: load mob 3405 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: string char priest name foe priest | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 290 | step 11 | 11 / 11 |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 140 / 140 | same |
| 292 | step 11 | 11 / 11 |  | same |
| 293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 168 / 168 | same |
| 294 | step 11 | 11 / 11 |  | same |
| 295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 226 / 226 | same |
| 296 | step 11 | 11 / 11 |  | same |
| 297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 281 / 281 | same |
| 298 | step 11 | 11 / 11 |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 329 / 329 | same |
| 300 | step 11 | 11 / 11 |  | same |
| 301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 352 / 352 | same |
| 302 | step 11 | 11 / 11 |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 399 / 399 | same |
| 304 | step 11 | 11 / 11 |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 445 / 445 | same |
| 306 | step 11 | 11 / 11 |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 491 / 491 | same |
| 308 | step 11 | 11 / 11 |  | same |
| 309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 523 / 523 | same |
| 310 | step 11 | 11 / 11 |  | same |
| 311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 578 / 578 | same |
| 312 | step 11 | 11 / 11 |  | same |
| 313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 626 / 626 | same |
| 314 | step 11 | 11 / 11 |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 669 / 669 | same |
| 316 | step 11 | 11 / 11 |  | same |
| 317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 704 / 704 | same |
| 318 | step 11 | 11 / 11 |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 764 / 764 | same |
| 320 | step 11 | 11 / 11 |  | same |
| 321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 823 / 823 | same |
| 322 | step 11 | 11 / 11 |  | same |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 872 / 872 | same |
| 324 | step 11 | 11 / 11 |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 898 / 898 | same |
| 326 | step 11 | 11 / 11 |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 953 / 953 | same |
| 328 | step 11 | 11 / 11 |  | same |
| 329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1000 / 1000 | same |
| 330 | step 11 | 11 / 11 |  | same |
| 331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1058 / 1058 | same |
| 332 | step 11 | 11 / 11 |  | same |
| 333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1090 / 1090 | same |
| 334 | step 11 | 11 / 11 |  | same |
| 335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1141 / 1141 | same |
| 336 | step 11 | 11 / 11 |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1204 / 1204 | same |
| 338 | step 11 | 11 / 11 |  | same |
| 339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1255 / 1255 | same |
| 340 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1255 / 1255 | same |
| 342 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1255 / 1255 | same |
| 350 | Harnessimp: rngseed 142006 | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: load mob 7042 | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: string char naga name foe naga | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 356 | step 11 | 11 / 11 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 358 | step 11 | 11 / 11 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 136 / 136 | same |
| 360 | step 11 | 11 / 11 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 187 / 187 | same |
| 362 | step 11 | 11 / 11 |  | same |
| 363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 242 / 242 | same |
| 364 | step 11 | 11 / 11 |  | same |
| 365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 273 / 273 | same |
| 366 | step 11 | 11 / 11 |  | same |
| 367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 322 / 322 | same |
| 368 | step 11 | 11 / 11 |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 377 / 377 | same |
| 370 | step 11 | 11 / 11 |  | same |
| 371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 424 / 424 | same |
| 372 | step 11 | 11 / 11 |  | same |
| 373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 452 / 452 | same |
| 374 | step 11 | 11 / 11 |  | same |
| 375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 517 / 517 | same |
| 376 | step 11 | 11 / 11 |  | same |
| 377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 572 / 572 | same |
| 378 | step 11 | 11 / 11 |  | same |
| 379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 620 / 620 | same |
| 380 | step 11 | 11 / 11 |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 647 / 647 | same |
| 382 | step 11 | 11 / 11 |  | same |
| 383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 703 / 703 | same |
| 384 | step 11 | 11 / 11 |  | same |
| 385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 748 / 748 | same |
| 386 | step 11 | 11 / 11 |  | same |
| 387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 802 / 802 | same |
| 388 | step 11 | 11 / 11 |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 826 / 826 | same |
| 390 | step 11 | 11 / 11 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 878 / 878 | same |
| 392 | step 11 | 11 / 11 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 928 / 928 | same |
| 394 | step 11 | 11 / 11 |  | same |
| 395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 987 / 987 | same |
| 396 | step 11 | 11 / 11 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1008 / 1008 | same |
| 398 | step 11 | 11 / 11 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1056 / 1056 | same |
| 400 | step 11 | 11 / 11 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1114 / 1114 | same |
| 402 | step 11 | 11 / 11 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1173 / 1173 | same |
| 404 | step 11 | 11 / 11 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1196 / 1196 | same |
| 406 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1196 / 1196 | same |
| 408 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1222 / 1222 | same |
| 416 | Harnessimp: rngseed 142007 | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: load mob 3404 | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: string char vampire name foe vampire | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 422 | step 11 | 11 / 11 |  | same |
| 423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 424 | step 11 | 11 / 11 |  | same |
| 425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 171 / 171 | same |
| 426 | step 11 | 11 / 11 |  | same |
| 427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 229 / 229 | same |
| 428 | step 11 | 11 / 11 |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 251 / 251 | same |
| 430 | step 11 | 11 / 11 |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 309 / 309 | same |
| 432 | step 11 | 11 / 11 |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 366 / 366 | same |
| 434 | step 11 | 11 / 11 |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 414 / 414 | same |
| 436 | step 11 | 11 / 11 |  | same |
| 437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 442 / 442 | same |
| 438 | step 11 | 11 / 11 |  | same |
| 439 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 505 / 505 | same |
| 440 | step 11 | 11 / 11 |  | same |
| 441 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 571 / 571 | same |
| 442 | step 11 | 11 / 11 |  | same |
| 443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 631 / 631 | same |
| 444 | step 11 | 11 / 11 |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 653 / 653 | same |
| 446 | step 11 | 11 / 11 |  | same |
| 447 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 703 / 703 | same |
| 448 | step 11 | 11 / 11 |  | same |
| 449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 761 / 761 | same |
| 450 | step 11 | 11 / 11 |  | same |
| 451 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 826 / 826 | same |
| 452 | step 11 | 11 / 11 |  | same |
| 453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 856 / 856 | same |
| 454 | step 11 | 11 / 11 |  | same |
| 455 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 919 / 919 | same |
| 456 | step 11 | 11 / 11 |  | same |
| 457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 988 / 988 | same |
| 458 | step 11 | 11 / 11 |  | same |
| 459 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1051 / 1051 | same |
| 460 | step 11 | 11 / 11 |  | same |
| 461 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1084 / 1084 | same |
| 462 | step 11 | 11 / 11 |  | same |
| 463 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1144 / 1144 | same |
| 464 | step 11 | 11 / 11 |  | same |
| 465 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1200 / 1200 | same |
| 466 | step 11 | 11 / 11 |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1249 / 1249 | same |
| 468 | step 11 | 11 / 11 |  | same |
| 469 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1274 / 1274 | same |
| 470 | step 11 | 11 / 11 |  | same |
| 471 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1339 / 1339 | same |
| 472 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1339 / 1339 | same |
| 474 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Brawlo: get sword | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1365 / 1365 | same |
| 484 | Harnessimp: rngseed 142008 | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: load mob 2014 | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: string char necromancer name foe necromancer | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 490 | step 11 | 11 / 11 |  | same |
| 491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 492 | step 11 | 11 / 11 |  | same |
| 493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 159 / 159 | same |
| 494 | step 11 | 11 / 11 |  | same |
| 495 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 183 / 183 | same |
| 496 | step 11 | 11 / 11 |  | same |
| 497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 236 / 236 | same |
| 498 | step 11 | 11 / 11 |  | same |
| 499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 288 / 288 | same |
| 500 | step 11 | 11 / 11 |  | same |
| 501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 340 / 340 | same |
| 502 | step 11 | 11 / 11 |  | same |
| 503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 364 / 364 | same |
| 504 | step 11 | 11 / 11 |  | same |
| 505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 419 / 419 | same |
| 506 | step 11 | 11 / 11 |  | same |
| 507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 473 / 473 | same |
| 508 | step 11 | 11 / 11 |  | same |
| 509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 538 / 538 | same |
| 510 | step 11 | 11 / 11 |  | same |
| 511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 568 / 568 | same |
| 512 | step 11 | 11 / 11 |  | same |
| 513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 651 / 651 | same |
| 514 | step 11 | 11 / 11 |  | same |
| 515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 708 / 708 | same |
| 516 | step 11 | 11 / 11 |  | same |
| 517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 767 / 767 | same |
| 518 | step 11 | 11 / 11 |  | same |
| 519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 800 / 800 | same |
| 520 | step 11 | 11 / 11 |  | same |
| 521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 846 / 846 | same |
| 522 | step 11 | 11 / 11 |  | same |
| 523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 895 / 895 | same |
| 524 | step 11 | 11 / 11 |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 955 / 955 | same |
| 526 | step 11 | 11 / 11 |  | same |
| 527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 980 / 980 | same |
| 528 | step 11 | 11 / 11 |  | same |
| 529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1038 / 1038 | same |
| 530 | step 11 | 11 / 11 |  | same |
| 531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1096 / 1096 | same |
| 532 | step 11 | 11 / 11 |  | same |
| 533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1150 / 1150 | same |
| 534 | step 11 | 11 / 11 |  | same |
| 535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1176 / 1176 | same |
| 536 | step 11 | 11 / 11 |  | same |
| 537 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1227 / 1227 | same |
| 538 | step 11 | 11 / 11 |  | same |
| 539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1282 / 1282 | same |
| 540 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1282 / 1282 | same |
| 542 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1308 / 1308 | same |
| 550 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: rngseed 142009 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: load mob 7041 | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: string char hag name foe hag | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 557 | step 11 | 11 / 11 |  | same |
| 558 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 86 / 86 | same |
| 559 | step 11 | 11 / 11 |  | same |
| 560 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 116 / 116 | same |
| 561 | step 11 | 11 / 11 |  | same |
| 562 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 166 / 166 | same |
| 563 | step 11 | 11 / 11 |  | same |
| 564 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 225 / 225 | same |
| 565 | step 11 | 11 / 11 |  | same |
| 566 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 287 / 287 | same |
| 567 | step 11 | 11 / 11 |  | same |
| 568 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 316 / 316 | same |
| 569 | step 11 | 11 / 11 |  | same |
| 570 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 369 / 369 | same |
| 571 | step 11 | 11 / 11 |  | same |
| 572 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 427 / 427 | same |
| 573 | step 11 | 11 / 11 |  | same |
| 574 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 471 / 471 | same |
| 575 | step 11 | 11 / 11 |  | same |
| 576 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 504 / 504 | same |
| 577 | step 11 | 11 / 11 |  | same |
| 578 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 548 / 548 | same |
| 579 | step 11 | 11 / 11 |  | same |
| 580 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 603 / 603 | same |
| 581 | step 11 | 11 / 11 |  | same |
| 582 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 652 / 652 | same |
| 583 | step 11 | 11 / 11 |  | same |
| 584 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 675 / 675 | same |
| 585 | step 11 | 11 / 11 |  | same |
| 586 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 723 / 723 | same |
| 587 | step 11 | 11 / 11 |  | same |
| 588 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 779 / 779 | same |
| 589 | step 11 | 11 / 11 |  | same |
| 590 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 831 / 831 | same |
| 591 | step 11 | 11 / 11 |  | same |
| 592 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 865 / 865 | same |
| 593 | step 11 | 11 / 11 |  | same |
| 594 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 924 / 924 | same |
| 595 | step 11 | 11 / 11 |  | same |
| 596 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 980 / 980 | same |
| 597 | step 11 | 11 / 11 |  | same |
| 598 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1024 / 1024 | same |
| 599 | step 11 | 11 / 11 |  | same |
| 600 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1054 / 1054 | same |
| 601 | step 11 | 11 / 11 |  | same |
| 602 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1096 / 1096 | same |
| 603 | step 11 | 11 / 11 |  | same |
| 604 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1154 / 1154 | same |
| 605 | step 11 | 11 / 11 |  | same |
| 606 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1211 / 1211 | same |
| 607 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1211 / 1211 | same |
| 609 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1211 / 1211 | same |
| 617 | Harnessimp: rngseed 142010 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: load mob 8006 | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: string char judge name foe judge | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 623 | step 11 | 11 / 11 |  | same |
| 624 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 625 | step 11 | 11 / 11 |  | same |
| 626 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 140 / 140 | same |
| 627 | step 11 | 11 / 11 |  | same |
| 628 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 200 / 200 | same |
| 629 | step 11 | 11 / 11 |  | same |
| 630 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 260 / 260 | same |
| 631 | step 11 | 11 / 11 |  | same |
| 632 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 283 / 283 | same |
| 633 | step 11 | 11 / 11 |  | same |
| 634 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 332 / 332 | same |
| 635 | step 11 | 11 / 11 |  | same |
| 636 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 388 / 388 | same |
| 637 | step 11 | 11 / 11 |  | same |
| 638 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 460 / 460 | same |
| 639 | step 11 | 11 / 11 |  | same |
| 640 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 488 / 488 | same |
| 641 | step 11 | 11 / 11 |  | same |
| 642 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 548 / 548 | same |
| 643 | step 11 | 11 / 11 |  | same |
| 644 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 599 / 599 | same |
| 645 | step 11 | 11 / 11 |  | same |
| 646 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 659 / 659 | same |
| 647 | step 11 | 11 / 11 |  | same |
| 648 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 686 / 686 | same |
| 649 | step 11 | 11 / 11 |  | same |
| 650 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 731 / 731 | same |
| 651 | step 11 | 11 / 11 |  | same |
| 652 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 791 / 791 | same |
| 653 | step 11 | 11 / 11 |  | same |
| 654 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 840 / 840 | same |
| 655 | step 11 | 11 / 11 |  | same |
| 656 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 860 / 860 | same |
| 657 | step 11 | 11 / 11 |  | same |
| 658 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 910 / 910 | same |
| 659 | step 11 | 11 / 11 |  | same |
| 660 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 972 / 972 | same |
| 661 | step 11 | 11 / 11 |  | same |
| 662 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1035 / 1035 | same |
| 663 | step 11 | 11 / 11 |  | same |
| 664 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1061 / 1061 | same |
| 665 | step 11 | 11 / 11 |  | same |
| 666 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1108 / 1108 | same |
| 667 | step 11 | 11 / 11 |  | same |
| 668 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1172 / 1172 | same |
| 669 | step 11 | 11 / 11 |  | same |
| 670 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1218 / 1218 | same |
| 671 | step 11 | 11 / 11 |  | same |
| 672 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1244 / 1244 | same |
| 673 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1272 / 1272 | same |
| 675 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1272 / 1272 | same |
| 683 | Harnessimp: rngseed 142011 | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: load mob 7040 | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: string char dragon name foe dragon | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 689 | step 11 | 11 / 11 |  | same |
| 690 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 130 / 130 | same |
| 691 | step 11 | 11 / 11 |  | same |
| 692 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 180 / 180 | same |
| 693 | step 11 | 11 / 11 |  | same |
| 694 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 238 / 238 | same |
| 695 | step 11 | 11 / 11 |  | same |
| 696 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 269 / 269 | same |
| 697 | step 11 | 11 / 11 |  | same |
| 698 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 320 / 320 | same |
| 699 | step 11 | 11 / 11 |  | same |
| 700 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 384 / 384 | same |
| 701 | step 11 | 11 / 11 |  | same |
| 702 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 437 / 437 | same |
| 703 | step 11 | 11 / 11 |  | same |
| 704 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 472 / 472 | same |
| 705 | step 11 | 11 / 11 |  | same |
| 706 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 534 / 534 | same |
| 707 | step 11 | 11 / 11 |  | same |
| 708 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 584 / 584 | same |
| 709 | step 11 | 11 / 11 |  | same |
| 710 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 642 / 642 | same |
| 711 | step 11 | 11 / 11 |  | same |
| 712 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 660 / 660 | same |
| 713 | step 11 | 11 / 11 |  | same |
| 714 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 733 / 733 | same |
| 715 | step 11 | 11 / 11 |  | same |
| 716 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 794 / 794 | same |
| 717 | step 11 | 11 / 11 |  | same |
| 718 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 841 / 841 | same |
| 719 | step 11 | 11 / 11 |  | same |
| 720 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 866 / 866 | same |
| 721 | step 11 | 11 / 11 |  | same |
| 722 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 915 / 915 | same |
| 723 | step 11 | 11 / 11 |  | same |
| 724 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 970 / 970 | same |
| 725 | step 11 | 11 / 11 |  | same |
| 726 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1028 / 1028 | same |
| 727 | step 11 | 11 / 11 |  | same |
| 728 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1059 / 1059 | same |
| 729 | step 11 | 11 / 11 |  | same |
| 730 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1115 / 1115 | same |
| 731 | step 11 | 11 / 11 |  | same |
| 732 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1170 / 1170 | same |
| 733 | step 11 | 11 / 11 |  | same |
| 734 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1281 / 1281 | same |
| 735 | step 11 | 11 / 11 |  | same |
| 736 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1314 / 1314 | same |
| 737 | step 11 | 11 / 11 |  | same |
| 738 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1368 / 1368 | same |
| 739 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1401 / 1401 | same |
| 741 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Brawlo: get sword | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1431 / 1431 | same |
| 751 | Harnessimp: rngseed 142012 | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: load mob 4150 | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: string char blue name foe blue | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 757 | step 11 | 11 / 11 |  | same |
| 758 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 77 / 77 | same |
| 759 | step 11 | 11 / 11 |  | same |
| 760 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 138 / 138 | same |
| 761 | step 11 | 11 / 11 |  | same |
| 762 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 206 / 206 | same |
| 763 | step 11 | 11 / 11 |  | same |
| 764 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 236 / 236 | same |
| 765 | step 11 | 11 / 11 |  | same |
| 766 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 304 / 304 | same |
| 767 | step 11 | 11 / 11 |  | same |
| 768 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 381 / 381 | same |
| 769 | step 11 | 11 / 11 |  | same |
| 770 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 432 / 432 | same |
| 771 | step 11 | 11 / 11 |  | same |
| 772 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 457 / 457 | same |
| 773 | step 11 | 11 / 11 |  | same |
| 774 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 525 / 525 | same |
| 775 | step 11 | 11 / 11 |  | same |
| 776 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 581 / 581 | same |
| 777 | step 11 | 11 / 11 |  | same |
| 778 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 640 / 640 | same |
| 779 | step 11 | 11 / 11 |  | same |
| 780 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 684 / 684 | same |
| 781 | step 11 | 11 / 11 |  | same |
| 782 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 733 / 733 | same |
| 783 | step 11 | 11 / 11 |  | same |
| 784 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 833 / 833 | same |
| 785 | step 11 | 11 / 11 |  | same |
| 786 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 896 / 896 | same |
| 787 | step 11 | 11 / 11 |  | same |
| 788 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 930 / 930 | same |
| 789 | step 11 | 11 / 11 |  | same |
| 790 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1009 / 1009 | same |
| 791 | step 11 | 11 / 11 |  | same |
| 792 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1074 / 1074 | same |
| 793 | step 11 | 11 / 11 |  | same |
| 794 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1132 / 1132 | same |
| 795 | step 11 | 11 / 11 |  | same |
| 796 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1165 / 1165 | same |
| 797 | step 11 | 11 / 11 |  | same |
| 798 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1219 / 1219 | same |
| 799 | step 11 | 11 / 11 |  | same |
| 800 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1281 / 1281 | same |
| 801 | step 11 | 11 / 11 |  | same |
| 802 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1342 / 1342 | same |
| 803 | step 11 | 11 / 11 |  | same |
| 804 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1372 / 1372 | same |
| 805 | step 11 | 11 / 11 |  | same |
| 806 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1421 / 1421 | same |
| 807 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1421 / 1421 | same |
| 809 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1454 / 1454 | same |
| 817 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: rngseed 142013 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: load mob 4152 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: string char green name foe green | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 824 | step 11 | 11 / 11 |  | same |
| 825 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 826 | step 11 | 11 / 11 |  | same |
| 827 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 181 / 181 | same |
| 828 | step 11 | 11 / 11 |  | same |
| 829 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 213 / 213 | same |
| 830 | step 11 | 11 / 11 |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 291 / 291 | same |
| 832 | step 11 | 11 / 11 |  | same |
| 833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 369 / 369 | same |
| 834 | step 11 | 11 / 11 |  | same |
| 835 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 439 / 439 | same |
| 836 | step 11 | 11 / 11 |  | same |
| 837 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 477 / 477 | same |
| 838 | step 11 | 11 / 11 |  | same |
| 839 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 542 / 542 | same |
| 840 | step 11 | 11 / 11 |  | same |
| 841 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 635 / 635 | same |
| 842 | step 11 | 11 / 11 |  | same |
| 843 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 699 / 699 | same |
| 844 | step 11 | 11 / 11 |  | same |
| 845 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 729 / 729 | same |
| 846 | step 11 | 11 / 11 |  | same |
| 847 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 818 / 818 | same |
| 848 | step 11 | 11 / 11 |  | same |
| 849 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 897 / 897 | same |
| 850 | step 11 | 11 / 11 |  | same |
| 851 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 961 / 961 | same |
| 852 | step 11 | 11 / 11 |  | same |
| 853 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 992 / 992 | same |
| 854 | step 11 | 11 / 11 |  | same |
| 855 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1081 / 1081 | same |
| 856 | step 11 | 11 / 11 |  | same |
| 857 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1166 / 1166 | same |
| 858 | step 11 | 11 / 11 |  | same |
| 859 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1241 / 1241 | same |
| 860 | step 11 | 11 / 11 |  | same |
| 861 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1258 / 1258 | same |
| 862 | step 11 | 11 / 11 |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1341 / 1341 | same |
| 864 | step 11 | 11 / 11 |  | same |
| 865 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1412 / 1412 | same |
| 866 | step 11 | 11 / 11 |  | same |
| 867 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1499 / 1499 | same |
| 868 | step 11 | 11 / 11 |  | same |
| 869 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1544 / 1544 | same |
| 870 | step 11 | 11 / 11 |  | same |
| 871 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1615 / 1615 | same |
| 872 | step 11 | 11 / 11 |  | same |
| 873 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1690 / 1690 | same |
| 874 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1690 / 1690 | same |
| 876 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1722 / 1722 | same |
| 884 | Harnessimp: rngseed 142014 | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: load mob 4153 | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: string char white name foe white | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 890 | step 11 | 11 / 11 |  | same |
| 891 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 75 / 75 | same |
| 892 | step 11 | 11 / 11 |  | same |
| 893 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 894 | step 11 | 11 / 11 |  | same |
| 895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 158 / 158 | same |
| 896 | step 11 | 11 / 11 |  | same |
| 897 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 210 / 210 | same |
| 898 | step 11 | 11 / 11 |  | same |
| 899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 272 / 272 | same |
| 900 | step 11 | 11 / 11 |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 293 / 293 | same |
| 902 | step 11 | 11 / 11 |  | same |
| 903 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 351 / 351 | same |
| 904 | step 11 | 11 / 11 |  | same |
| 905 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 415 / 415 | same |
| 906 | step 11 | 11 / 11 |  | same |
| 907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 473 / 473 | same |
| 908 | step 11 | 11 / 11 |  | same |
| 909 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 497 / 497 | same |
| 910 | step 11 | 11 / 11 |  | same |
| 911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 555 / 555 | same |
| 912 | step 11 | 11 / 11 |  | same |
| 913 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 608 / 608 | same |
| 914 | step 11 | 11 / 11 |  | same |
| 915 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 672 / 672 | same |
| 916 | step 11 | 11 / 11 |  | same |
| 917 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 700 / 700 | same |
| 918 | step 11 | 11 / 11 |  | same |
| 919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 760 / 760 | same |
| 920 | step 11 | 11 / 11 |  | same |
| 921 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 811 / 811 | same |
| 922 | step 11 | 11 / 11 |  | same |
| 923 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 877 / 877 | same |
| 924 | step 11 | 11 / 11 |  | same |
| 925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 900 / 900 | same |
| 926 | step 11 | 11 / 11 |  | same |
| 927 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 963 / 963 | same |
| 928 | step 11 | 11 / 11 |  | same |
| 929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1016 / 1016 | same |
| 930 | step 11 | 11 / 11 |  | same |
| 931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1085 / 1085 | same |
| 932 | step 11 | 11 / 11 |  | same |
| 933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1104 / 1104 | same |
| 934 | step 11 | 11 / 11 |  | same |
| 935 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1165 / 1165 | same |
| 936 | step 11 | 11 / 11 |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1224 / 1224 | same |
| 938 | step 11 | 11 / 11 |  | same |
| 939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1298 / 1298 | same |
| 940 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1298 / 1298 | same |
| 942 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1298 / 1298 | same |
| 950 | Harnessimp: rngseed 142015 | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: load mob 4154 | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: string char black name foe black | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 956 | step 11 | 11 / 11 |  | same |
| 957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 66 / 66 | same |
| 958 | step 11 | 11 / 11 |  | same |
| 959 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 114 / 114 | same |
| 960 | step 11 | 11 / 11 |  | same |
| 961 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 182 / 182 | same |
| 962 | step 11 | 11 / 11 |  | same |
| 963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 244 / 244 | same |
| 964 | step 11 | 11 / 11 |  | same |
| 965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 284 / 284 | same |
| 966 | step 11 | 11 / 11 |  | same |
| 967 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 362 / 362 | same |
| 968 | step 11 | 11 / 11 |  | same |
| 969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 432 / 432 | same |
| 970 | step 11 | 11 / 11 |  | same |
| 971 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 490 / 490 | same |
| 972 | step 11 | 11 / 11 |  | same |
| 973 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 526 / 526 | same |
| 974 | step 11 | 11 / 11 |  | same |
| 975 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 581 / 581 | same |
| 976 | step 11 | 11 / 11 |  | same |
| 977 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 632 / 632 | same |
| 978 | step 11 | 11 / 11 |  | same |
| 979 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 690 / 690 | same |
| 980 | step 11 | 11 / 11 |  | same |
| 981 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 720 / 720 | same |
| 982 | step 11 | 11 / 11 |  | same |
| 983 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 777 / 777 | same |
| 984 | step 11 | 11 / 11 |  | same |
| 985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 854 / 854 | same |
| 986 | step 11 | 11 / 11 |  | same |
| 987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 911 / 911 | same |
| 988 | step 11 | 11 / 11 |  | same |
| 989 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 933 / 933 | same |
| 990 | step 11 | 11 / 11 |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1009 / 1009 | same |
| 992 | step 11 | 11 / 11 |  | same |
| 993 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1072 / 1072 | same |
| 994 | step 11 | 11 / 11 |  | same |
| 995 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1123 / 1123 | same |
| 996 | step 11 | 11 / 11 |  | same |
| 997 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1158 / 1158 | same |
| 998 | step 11 | 11 / 11 |  | same |
| 999 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1214 / 1214 | same |
| 1000 | step 11 | 11 / 11 |  | same |
| 1001 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1265 / 1265 | same |
| 1002 | step 11 | 11 / 11 |  | same |
| 1003 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1318 / 1318 | same |
| 1004 | step 11 | 11 / 11 |  | same |
| 1005 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1342 / 1342 | same |
| 1006 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1366 / 1366 | same |
| 1008 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1366 / 1366 | same |
| 1016 | Harnessimp: rngseed 142016 | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: load mob 7043 | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: string char basilisk name foe basilisk | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | step 11 | 11 / 11 |  | same |
| 1023 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 91 / 91 | same |
| 1024 | step 11 | 11 / 11 |  | same |
| 1025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 152 / 152 | same |
| 1026 | step 11 | 11 / 11 |  | same |
| 1027 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 205 / 205 | same |
| 1028 | step 11 | 11 / 11 |  | same |
| 1029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 230 / 230 | same |
| 1030 | step 11 | 11 / 11 |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 311 / 311 | same |
| 1032 | step 11 | 11 / 11 |  | same |
| 1033 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 370 / 370 | same |
| 1034 | step 11 | 11 / 11 |  | same |
| 1035 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 418 / 418 | same |
| 1036 | step 11 | 11 / 11 |  | same |
| 1037 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 452 / 452 | same |
| 1038 | step 11 | 11 / 11 |  | same |
| 1039 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 530 / 530 | same |
| 1040 | step 11 | 11 / 11 |  | same |
| 1041 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 577 / 577 | same |
| 1042 | step 11 | 11 / 11 |  | same |
| 1043 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 625 / 625 | same |
| 1044 | step 11 | 11 / 11 |  | same |
| 1045 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 646 / 646 | same |
| 1046 | step 11 | 11 / 11 |  | same |
| 1047 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 699 / 699 | same |
| 1048 | step 11 | 11 / 11 |  | same |
| 1049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 754 / 754 | same |
| 1050 | step 11 | 11 / 11 |  | same |
| 1051 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 805 / 805 | same |
| 1052 | step 11 | 11 / 11 |  | same |
| 1053 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 835 / 835 | same |
| 1054 | step 11 | 11 / 11 |  | same |
| 1055 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 887 / 887 | same |
| 1056 | step 11 | 11 / 11 |  | same |
| 1057 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 966 / 966 | same |
| 1058 | step 11 | 11 / 11 |  | same |
| 1059 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1024 / 1024 | same |
| 1060 | step 11 | 11 / 11 |  | same |
| 1061 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1052 / 1052 | same |
| 1062 | step 11 | 11 / 11 |  | same |
| 1063 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1114 / 1114 | same |
| 1064 | step 11 | 11 / 11 |  | same |
| 1065 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1167 / 1167 | same |
| 1066 | step 11 | 11 / 11 |  | same |
| 1067 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1239 / 1239 | same |
| 1068 | step 11 | 11 / 11 |  | same |
| 1069 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1267 / 1267 | same |
| 1070 | step 11 | 11 / 11 |  | same |
| 1071 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1323 / 1323 | same |
| 1072 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1323 / 1323 | same |
| 1074 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1351 / 1351 | same |
| 1082 | Brawlo: affects | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: rngseed 142017 | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: load mob 9235 | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: string char rainbow name foe rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | step 11 | 11 / 11 |  | same |
| 1090 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 84 / 84 | same |
| 1091 | step 11 | 11 / 11 |  | same |
| 1092 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 161 / 161 | same |
| 1093 | step 11 | 11 / 11 |  | same |
| 1094 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 187 / 187 | same |
| 1095 | step 11 | 11 / 11 |  | same |
| 1096 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 261 / 261 | same |
| 1097 | step 11 | 11 / 11 |  | same |
| 1098 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 318 / 318 | same |
| 1099 | step 11 | 11 / 11 |  | same |
| 1100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 372 / 372 | same |
| 1101 | step 11 | 11 / 11 |  | same |
| 1102 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 391 / 391 | same |
| 1103 | step 11 | 11 / 11 |  | same |
| 1104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 441 / 441 | same |
| 1105 | step 11 | 11 / 11 |  | same |
| 1106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 488 / 488 | same |
| 1107 | step 11 | 11 / 11 |  | same |
| 1108 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 543 / 543 | same |
| 1109 | step 11 | 11 / 11 |  | same |
| 1110 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 567 / 567 | same |
| 1111 | step 11 | 11 / 11 |  | same |
| 1112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 623 / 623 | same |
| 1113 | step 11 | 11 / 11 |  | same |
| 1114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 674 / 674 | same |
| 1115 | step 11 | 11 / 11 |  | same |
| 1116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 775 / 775 | same |
| 1117 | step 11 | 11 / 11 |  | same |
| 1118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 795 / 795 | same |
| 1119 | step 11 | 11 / 11 |  | same |
| 1120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 867 / 867 | same |
| 1121 | step 11 | 11 / 11 |  | same |
| 1122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 913 / 913 | same |
| 1123 | step 11 | 11 / 11 |  | same |
| 1124 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 970 / 970 | same |
| 1125 | step 11 | 11 / 11 |  | same |
| 1126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 991 / 991 | same |
| 1127 | step 11 | 11 / 11 |  | same |
| 1128 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1036 / 1036 | same |
| 1129 | step 11 | 11 / 11 |  | same |
| 1130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1139 / 1139 | same |
| 1131 | step 11 | 11 / 11 |  | same |
| 1132 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1211 / 1211 | same |
| 1133 | step 11 | 11 / 11 |  | same |
| 1134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1229 / 1229 | same |
| 1135 | step 11 | 11 / 11 |  | same |
| 1136 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1284 / 1284 | same |
| 1137 | step 11 | 11 / 11 |  | same |
| 1138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1355 / 1355 | same |
| 1139 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1355 / 1355 | same |
| 1141 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1382 / 1382 | same |
| 1149 | Harnessimp: rngseed 142018 | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: load mob 7006 | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: string char snake name foe snake | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | step 11 | 11 / 11 |  | same |
| 1156 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 74 / 74 | same |
| 1157 | step 11 | 11 / 11 |  | same |
| 1158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 1159 | step 11 | 11 / 11 |  | same |
| 1160 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 161 / 161 | same |
| 1161 | step 11 | 11 / 11 |  | same |
| 1162 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 209 / 209 | same |
| 1163 | step 11 | 11 / 11 |  | same |
| 1164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 273 / 273 | same |
| 1165 | step 11 | 11 / 11 |  | same |
| 1166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 306 / 306 | same |
| 1167 | step 11 | 11 / 11 |  | same |
| 1168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 368 / 368 | same |
| 1169 | step 11 | 11 / 11 |  | same |
| 1170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 426 / 426 | same |
| 1171 | step 11 | 11 / 11 |  | same |
| 1172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 484 / 484 | same |
| 1173 | step 11 | 11 / 11 |  | same |
| 1174 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 501 / 501 | same |
| 1175 | step 11 | 11 / 11 |  | same |
| 1176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 547 / 547 | same |
| 1177 | step 11 | 11 / 11 |  | same |
| 1178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 595 / 595 | same |
| 1179 | step 11 | 11 / 11 |  | same |
| 1180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 644 / 644 | same |
| 1181 | step 11 | 11 / 11 |  | same |
| 1182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 673 / 673 | same |
| 1183 | step 11 | 11 / 11 |  | same |
| 1184 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 730 / 730 | same |
| 1185 | step 11 | 11 / 11 |  | same |
| 1186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 776 / 776 | same |
| 1187 | step 11 | 11 / 11 |  | same |
| 1188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 834 / 834 | same |
| 1189 | step 11 | 11 / 11 |  | same |
| 1190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 863 / 863 | same |
| 1191 | step 11 | 11 / 11 |  | same |
| 1192 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 924 / 924 | same |
| 1193 | step 11 | 11 / 11 |  | same |
| 1194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 977 / 977 | same |
| 1195 | step 11 | 11 / 11 |  | same |
| 1196 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1024 / 1024 | same |
| 1197 | step 11 | 11 / 11 |  | same |
| 1198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1045 / 1045 | same |
| 1199 | step 11 | 11 / 11 |  | same |
| 1200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1097 / 1097 | same |
| 1201 | step 11 | 11 / 11 |  | same |
| 1202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1153 / 1153 | same |
| 1203 | step 11 | 11 / 11 |  | same |
| 1204 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1206 / 1206 | same |
| 1205 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1206 / 1206 | same |
| 1207 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1206 / 1206 | same |
| 1215 | Harnessimp: rngseed 142019 | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: load mob 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: string char sorcerer name foe sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: force foe kill Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | step 11 | 11 / 11 |  | same |
| 1222 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 97 / 97 | same |
| 1223 | Harnessimp: switch foe | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: cast teleport | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 1226 | Harnessimp: return | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | step 11 | 11 / 11 |  | same |
| 1228 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 1229 | step 11 | 11 / 11 |  | same |
| 1230 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 275 / 275 | same |
| 1231 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: stat char foe | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 275 / 275 | same |
| 1235 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 300 / 300 | same |
| 1243 | Harnessimp: flag char Brawlo plr killer | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: rngseed 142020 | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | step 11 | 11 / 11 |  | same |
| 1252 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 65 / 65 | same |
| 1253 | step 11 | 11 / 11 |  | same |
| 1254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 115 / 115 | same |
| 1255 | step 11 | 11 / 11 |  | same |
| 1256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 1257 | step 11 | 11 / 11 |  | same |
| 1258 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 200 / 200 | same |
| 1259 | step 11 | 11 / 11 |  | same |
| 1260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 257 / 257 | same |
| 1261 | step 11 | 11 / 11 |  | same |
| 1262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 321 / 321 | same |
| 1263 | step 11 | 11 / 11 |  | same |
| 1264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 358 / 358 | same |
| 1265 | step 11 | 11 / 11 |  | same |
| 1266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 405 / 405 | same |
| 1267 | step 11 | 11 / 11 |  | same |
| 1268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 447 / 447 | same |
| 1269 | Harnessimp: pardon Brawlo killer | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 479 / 479 | same |
| 1272 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 507 / 507 | same |
| 1280 | Harnessimp: flag char Brawlo plr thief | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: rngseed 142021 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | step 11 | 11 / 11 |  | same |
| 1286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 103 / 103 | same |
| 1287 | step 11 | 11 / 11 |  | same |
| 1288 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 135 / 135 | same |
| 1289 | step 11 | 11 / 11 |  | same |
| 1290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 208 / 208 | same |
| 1291 | step 11 | 11 / 11 |  | same |
| 1292 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 271 / 271 | same |
| 1293 | step 11 | 11 / 11 |  | same |
| 1294 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 342 / 342 | same |
| 1295 | step 11 | 11 / 11 |  | same |
| 1296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 375 / 375 | same |
| 1297 | step 11 | 11 / 11 |  | same |
| 1298 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 444 / 444 | same |
| 1299 | step 11 | 11 / 11 |  | same |
| 1300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 499 / 499 | same |
| 1301 | step 11 | 11 / 11 |  | same |
| 1302 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 551 / 551 | same |
| 1303 | step 11 | 11 / 11 |  | same |
| 1304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 585 / 585 | same |
| 1305 | step 11 | 11 / 11 |  | same |
| 1306 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 646 / 646 | same |
| 1307 | step 11 | 11 / 11 |  | same |
| 1308 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 710 / 710 | same |
| 1309 | step 11 | 11 / 11 |  | same |
| 1310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 789 / 789 | same |
| 1311 | step 11 | 11 / 11 |  | same |
| 1312 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 846 / 846 | same |
| 1313 | step 11 | 11 / 11 |  | same |
| 1314 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 913 / 913 | same |
| 1315 | step 11 | 11 / 11 |  | same |
| 1316 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 974 / 974 | same |
| 1317 | step 11 | 11 / 11 |  | same |
| 1318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1056 / 1056 | same |
| 1319 | step 11 | 11 / 11 |  | same |
| 1320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1086 / 1086 | same |
| 1321 | step 11 | 11 / 11 |  | same |
| 1322 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1147 / 1147 | same |
| 1323 | step 11 | 11 / 11 |  | same |
| 1324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1212 / 1212 | same |
| 1325 | step 11 | 11 / 11 |  | same |
| 1326 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1271 / 1271 | same |
| 1327 | step 11 | 11 / 11 |  | same |
| 1328 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1313 / 1313 | same |
| 1329 | step 11 | 11 / 11 |  | same |
| 1330 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1390 / 1390 | same |
| 1331 | step 11 | 11 / 11 |  | same |
| 1332 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1458 / 1458 | same |
| 1333 | step 11 | 11 / 11 |  | same |
| 1334 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1541 / 1541 | same |
| 1335 | Harnessimp: pardon Brawlo thief | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1541 / 1541 | same |
| 1338 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1541 / 1541 | same |
| 1346 | Harnessimp: set char Brawlo align -800 | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: rngseed 142022 | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: set char foe align 0 | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | step 11 | 11 / 11 |  | same |
| 1356 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 109 / 109 | same |
| 1357 | step 11 | 11 / 11 |  | same |
| 1358 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 1359 | step 11 | 11 / 11 |  | same |
| 1360 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 211 / 211 | same |
| 1361 | step 11 | 11 / 11 |  | same |
| 1362 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 278 / 278 | same |
| 1363 | step 11 | 11 / 11 |  | same |
| 1364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 344 / 344 | same |
| 1365 | step 11 | 11 / 11 |  | same |
| 1366 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 378 / 378 | same |
| 1367 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 444 / 444 | same |
| 1370 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 444 / 444 | same |
| 1378 | Harnessimp: set char Brawlo align 800 | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: rngseed 142023 | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: string char beggar name foe beggar | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: set char foe hp 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: restore foe | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: set char foe align -900 | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | step 11 | 11 / 11 |  | same |
| 1388 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 77 / 77 | same |
| 1389 | step 11 | 11 / 11 |  | same |
| 1390 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 152 / 152 | same |
| 1391 | step 11 | 11 / 11 |  | same |
| 1392 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 212 / 212 | same |
| 1393 | step 11 | 11 / 11 |  | same |
| 1394 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 279 / 279 | same |
| 1395 | step 11 | 11 / 11 |  | same |
| 1396 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 301 / 301 | same |
| 1397 | step 11 | 11 / 11 |  | same |
| 1398 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 366 / 366 | same |
| 1399 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 366 / 366 | same |
| 1402 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 393 / 393 | same |
| 1410 | Harnessimp: set char Brawlo align 0 | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: advance Brawlo 35 | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: set char Brawlo hp 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: set char Brawlo gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: goto 3728 | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: rngseed 142024 | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | step 11 | 11 / 11 |  | same |
| 1424 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 36 / 36 | same |
| 1425 | step 11 | 11 / 11 |  | same |
| 1426 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 115 / 115 | same |
| 1427 | step 11 | 11 / 11 |  | same |
| 1428 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 153 / 153 | same |
| 1429 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 153 / 153 | same |
| 1436 | Harnessimp: rngseed 142025 | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | step 11 | 11 / 11 |  | same |
| 1444 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 66 / 66 | same |
| 1445 | step 11 | 11 / 11 |  | same |
| 1446 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 92 / 92 | same |
| 1447 | step 11 | 11 / 11 |  | same |
| 1448 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 145 / 145 | same |
| 1449 | step 11 | 11 / 11 |  | same |
| 1450 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 201 / 201 | same |
| 1451 | step 11 | 11 / 11 |  | same |
| 1452 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 258 / 258 | same |
| 1453 | step 11 | 11 / 11 |  | same |
| 1454 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 286 / 286 | same |
| 1455 | step 11 | 11 / 11 |  | same |
| 1456 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 332 / 332 | same |
| 1457 | step 11 | 11 / 11 |  | same |
| 1458 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 386 / 386 | same |
| 1459 | step 11 | 11 / 11 |  | same |
| 1460 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 445 / 445 | same |
| 1461 | step 11 | 11 / 11 |  | same |
| 1462 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 467 / 467 | same |
| 1463 | step 11 | 11 / 11 |  | same |
| 1464 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 530 / 530 | same |
| 1465 | step 11 | 11 / 11 |  | same |
| 1466 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 585 / 585 | same |
| 1467 | step 11 | 11 / 11 |  | same |
| 1468 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 642 / 642 | same |
| 1469 | step 11 | 11 / 11 |  | same |
| 1470 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 671 / 671 | same |
| 1471 | step 11 | 11 / 11 |  | same |
| 1472 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 729 / 729 | same |
| 1473 | step 11 | 11 / 11 |  | same |
| 1474 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 773 / 773 | same |
| 1475 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 773 / 773 | same |
| 1482 | Harnessimp: rngseed 142026 | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | step 11 | 11 / 11 |  | same |
| 1490 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 1491 | step 11 | 11 / 11 |  | same |
| 1492 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 88 / 88 | same |
| 1493 | step 11 | 11 / 11 |  | same |
| 1494 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 143 / 143 | same |
| 1495 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 143 / 143 | same |
| 1502 | Harnessimp: rngseed 142027 | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: string char thief name foe thief | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | step 11 | 11 / 11 |  | same |
| 1507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 37 / 37 | same |
| 1508 | step 11 | 11 / 11 |  | same |
| 1509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 111 / 111 | same |
| 1510 | step 11 | 11 / 11 |  | same |
| 1511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 173 / 173 | same |
| 1512 | step 11 | 11 / 11 |  | same |
| 1513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 234 / 234 | same |
| 1514 | step 11 | 11 / 11 |  | same |
| 1515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 287 / 287 | same |
| 1516 | step 11 | 11 / 11 |  | same |
| 1517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 365 / 365 | same |
| 1518 | step 11 | 11 / 11 |  | same |
| 1519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 431 / 431 | same |
| 1520 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Harnessimp: transfer Brawlo 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 431 / 431 | same |
| 1527 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 1529 | Brawlo: score | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | final drain | 60 / 60 |  | same |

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

### Step 8: `Harnessimp: rngseed 142000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 9: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 10: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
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

### Step 11: `Harnessimp: transfer Brawlo`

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

### Step 12: `Harnessimp: advance Brawlo 30`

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
You are now level 30.

<<20>>
```

</details>

### Step 13: `Harnessimp: set skill Brawlo all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 14: `Harnessimp: set char Brawlo hp 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 15: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 16: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 108, port 108.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 17: `Harnessimp: rngseed 142001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 18: `Harnessimp: load mob 3024`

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

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 19: `Harnessimp: string char sorcerer name foe sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 22: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sorcerer fades into existence.
The sorcerer's magic DISEMBOWELS Brawlo!
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer fades into existence.
The sorcerer's magic DISEMBOWELS you!
The sorcerer is in excellent condition.

<<4959>>
```

</details>

### Step 23: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims Brawlo!
Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims you!
Your slash misses the sorcerer.
The sorcerer is in excellent condition.

<<4926>>
```

</details>

### Step 24: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 76, port 76.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 25: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the sorcerer.
Brawlo's slash grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
You parry the sorcerer's attack.
Your slash misses the sorcerer.
Your slash grazes the sorcerer.
The sorcerer has a few scratches.

<<4926>>
```

</details>

### Step 26: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 142, port 142.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 27: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
Your slash misses the sorcerer.
The sorcerer has a few scratches.

<<4926>>
```

</details>

### Step 28: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 190, port 190.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 29: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES Brawlo!
Brawlo's slash grazes the sorcerer.
Brawlo's slash grazes the sorcerer.
Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES you!
You parry the sorcerer's attack.
Your slash grazes the sorcerer.
Your slash grazes the sorcerer.
Your slash misses the sorcerer.
The sorcerer has a few scratches.

<<4889>>
```

</details>

### Step 30: `Harnessimp: rngstat`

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

### Step 31: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
You parry the sorcerer's attack.
Your slash misses the sorcerer.
The sorcerer has a few scratches.

<<4889>>
```

</details>

### Step 32: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 300, port 300.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 33: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims Brawlo!
Brawlo's slash grazes the sorcerer.
Brawlo's slash scratches the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims you!
You parry the sorcerer's attack.
Your slash grazes the sorcerer.
Your slash scratches the sorcerer.
The sorcerer has a few scratches.

<<4853>>
```

</details>

### Step 34: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 374, port 374.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 35: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES Brawlo!
Brawlo's slash misses the sorcerer.
Brawlo's slash scratches the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
The sorcerer's magic MUTILATES you!
Your slash misses the sorcerer.
Your slash scratches the sorcerer.
The sorcerer has a few scratches.

<<4816>>
```

</details>

### Step 36: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 437, port 437.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 37: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's colour spray DISEMBOWELS Brawlo!
Brawlo's slash misses the sorcerer.
Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The sorcerer's colour spray DISEMBOWELS you!
You dodge the sorcerer's attack.
You parry the sorcerer's attack.
Your slash misses the sorcerer.
Your slash misses the sorcerer.
The sorcerer has a few scratches.

<<4775>>
```

</details>

### Step 38: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 499, port 499.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 39: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the sorcerer.
Brawlo's slash misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sorcerer's attack.
Your slash misses the sorcerer.
Your slash misses the sorcerer.
The sorcerer has a few scratches.

<<4775>>
```

</details>

### Step 40: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 528, port 528.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 41: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS Brawlo!
Brawlo's slash grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS you!
Your slash grazes the sorcerer.
The sorcerer has a few scratches.

<<4732>>
```

</details>

### Step 42: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 576, port 576.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 43: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The sorcerer's acid blast === OBLITERATES === Brawlo!

<<20>>
The sorcerer's magic DISEMBOWELS Brawlo!
Brawlo's slash grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The sorcerer's acid blast === OBLITERATES === you!
The sorcerer has a few scratches.

<<4640>>
The sorcerer's magic DISEMBOWELS you!
Your slash grazes the sorcerer.
The sorcerer has a few scratches.

<<4598>>
```

</details>

### Step 44: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 668, port 668.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 45: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's acid blast *** DEVASTATES *** Brawlo!
The sorcerer disarms Brawlo!
Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The sorcerer's acid blast *** DEVASTATES *** you!
You parry the sorcerer's attack.
You parry the sorcerer's attack.
The sorcerer DISARMS you and sends your weapon flying!
You graze the sorcerer.
The sorcerer has a few scratches.

<<4533>>
```

</details>

### Step 46: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 773, port 773.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 47: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo mauls the sorcerer.
Brawlo decimates the sorcerer!
Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You block the sorcerer's attack with your shield.
You maul the sorcerer.
You decimate the sorcerer!
You graze the sorcerer.
The sorcerer has a few scratches.

<<4533>>
```

</details>

### Step 48: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 823, port 823.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 49: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the sorcerer.
Brawlo hits the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You miss the sorcerer.
You hit the sorcerer.
The sorcerer has a few scratches.

<<4533>>
```

</details>

### Step 50: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 872, port 872.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 51: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS Brawlo!
Brawlo hits the sorcerer.
Brawlo wounds the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS you!
You hit the sorcerer.
You wound the sorcerer.
The sorcerer has a few scratches.

<<4492>>
```

</details>

### Step 52: `Harnessimp: rngstat`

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

### Step 53: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the sorcerer.
Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You dodge the sorcerer's attack.
You dodge the sorcerer's attack.
You injure the sorcerer.
You graze the sorcerer.
The sorcerer has a few scratches.

<<4499>>
```

</details>

### Step 54: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1014, port 1014.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The sorcerer's magic maims Brawlo!
Brawlo misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
The sorcerer's magic maims you!
You miss the sorcerer.
The sorcerer has a few scratches.

<<4463>>
```

</details>

### Step 56: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1051, port 1051.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits the sorcerer.
Brawlo mauls the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You hit the sorcerer.
You maul the sorcerer.
The sorcerer has a few scratches.

<<4463>>
```

</details>

### Step 58: `Harnessimp: rngstat`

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

### Step 59: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You miss the sorcerer.
The sorcerer has a few scratches.

<<4463>>
```

</details>

### Step 60: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1148, port 1148.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the sorcerer.
Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You block the sorcerer's attack with your shield.
You wound the sorcerer.
You graze the sorcerer.
The sorcerer has a few scratches.

<<4463>>
```

</details>

### Step 62: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1218, port 1218.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the sorcerer's attack with your shield.
You hit the sorcerer.
The sorcerer has a few scratches.

<<4463>>
```

</details>

### Step 64: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1243, port 1243.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 65: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer's magic MUTILATES Brawlo!
Brawlo wounds the sorcerer.
Brawlo misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
The sorcerer's magic MUTILATES you!
You wound the sorcerer.
You miss the sorcerer.
The sorcerer has a few scratches.

<<4424>>
```

</details>

### Step 66: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1303, port 1303.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 67: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS Brawlo!
Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sorcerer's magic DISEMBOWELS you!
You dodge the sorcerer's attack.
You graze the sorcerer.
The sorcerer has a few scratches.

<<4382>>
```

</details>

### Step 68: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1363, port 1363.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 69: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You miss the sorcerer.
The sorcerer has a few scratches.

<<4382>>
```

</details>

### Step 70: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1405, port 1405.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 71: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You graze the sorcerer.
The sorcerer has a few scratches.

<<4382>>
```

</details>

### Step 72: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1428, port 1428.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 73: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 74: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1428, port 1428.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 75: `Harnessimp: transfer Brawlo`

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

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     You see a sub issue sword here.
A sorcerer is guarding the entrance.
Harnessimp the Swordpupil is here.

<<4382>>
```

</details>

### Step 76: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 77: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 78: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 79: `Brawlo: get sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo gets a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a sub issue sword.

<<5000>>
```

</details>

### Step 80: `Brawlo: wield sword`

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
A sub issue sword feels like a part of you!

<<5000>>
```

</details>

### Step 81: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 82: `Harnessimp: purge foe`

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

Harnessimp purges the sorcerer.

<<5000>>
```

</details>

### Step 83: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 47  Hunger: 47  Full: 46  Drunk: 0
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

### Step 84: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1447, port 1447.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 85: `Harnessimp: rngseed 142002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `Harnessimp: load mob 2203`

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

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 87: `Harnessimp: string char mage name foe mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 88: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 89: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 90: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A powerful mage fades into existence.
Ok.
A powerful mage's acid blast MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A powerful mage fades into existence.
You parry a powerful mage's attack.
A powerful mage's acid blast MASSACRES you!
A powerful mage is in excellent condition.

<<4948>>
```

</details>

### Step 91: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash grazes a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4948>>
```

</details>

### Step 92: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 146, port 146.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 93: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4948>>
```

</details>

### Step 94: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 185, port 185.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 95: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

A powerful mage's pierce injures Brawlo.
Brawlo's slash scratches a powerful mage.

<<20>>
A powerful mage's fireball maims Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

A powerful mage's pierce injures you.
Your slash scratches a powerful mage.
A powerful mage dodges your attack.
A powerful mage has a few scratches.

<<4934>>
A powerful mage's fireball maims you!
A powerful mage has a few scratches.

<<4898>>
```

</details>

### Step 96: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 236, port 236.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 97: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4898>>
```

</details>

### Step 98: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 267, port 267.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
A powerful mage's acid blast MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

A powerful mage's acid blast MASSACRES you!
A powerful mage has a few scratches.

<<4846>>
```

</details>

### Step 99: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4846>>
```

</details>

### Step 100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 337, port 337.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 101: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4846>>
```

</details>

### Step 102: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 379, port 379.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 103: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4846>>
```

</details>

### Step 104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 415, port 415.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 105: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage dodges your attack.
A powerful mage has a few scratches.

<<4846>>
```

</details>

### Step 106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 442, port 442.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
A powerful mage's acid blast *** DEMOLISHES *** Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

A powerful mage's acid blast *** DEMOLISHES *** you!
A powerful mage has a few scratches.

<<4786>>
```

</details>

### Step 107: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4786>>
```

</details>

### Step 108: `Harnessimp: rngstat`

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

### Step 109: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4793>>
```

</details>

### Step 110: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 600, port 600.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 111: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4793>>
```

</details>

### Step 112: `Harnessimp: rngstat`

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

### Step 113: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A powerful mage's pierce injures Brawlo.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A powerful mage's pierce injures you.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4780>>
```

</details>

### Step 114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 668, port 668.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You feel a momentary chill.
A powerful mage has a few scratches.

<<4780>>
```

</details>

### Step 115: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a powerful mage's attack.
A powerful mage dodges your attack.
Your slash grazes a powerful mage.
A powerful mage has a few scratches.

<<4780>>
```

</details>

### Step 116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 718, port 718.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

A powerful mage's acid blast MASSACRES Brawlo!
Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

A powerful mage's acid blast MASSACRES you!
You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 808, port 808.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 855, port 855.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 880, port 880.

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

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 124: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 936, port 936.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 979, port 979.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash grazes a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 128: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1026, port 1026.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 129: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1045, port 1045.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 131: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 132: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1093, port 1093.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 133: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a powerful mage.
Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash grazes a powerful mage.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1140, port 1140.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 135: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block a powerful mage's attack with your shield.
A powerful mage dodges your attack.
A powerful mage dodges your attack.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 136: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1196, port 1196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 137: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1218, port 1218.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 139: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a powerful mage.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a powerful mage's attack.
Your slash scratches a powerful mage.
A powerful mage has a few scratches.

<<4729>>
```

</details>

### Step 140: `Harnessimp: rngstat`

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

### Step 141: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 142: `Harnessimp: rngstat`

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

### Step 143: `Harnessimp: transfer Brawlo`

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
(White Aura) A man is here, studying some books.
Harnessimp the Swordpupil is here.

<<4729>>
```

</details>

### Step 144: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 145: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 146: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 147: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 148: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 149: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 46  Full: 44  Drunk: 0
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

### Step 150: `Harnessimp: rngstat`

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

### Step 151: `Harnessimp: rngseed 142003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 152: `Harnessimp: load mob 7201`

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

Harnessimp has created the senior mindflayer!

<<5000>>
```

</details>

### Step 153: `Harnessimp: string char senior name foe senior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 154: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 155: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 156: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ok.
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 157: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 159: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 160: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 139, port 139.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 161: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 162: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 157, port 157.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash grazes the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 163: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 229, port 229.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash hits the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 165: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 273, port 273.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 167: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 320, port 320.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 169: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 170: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 338, port 338.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 171: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 393, port 393.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 173: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 174: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 440, port 440.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 175: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 176: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 477, port 477.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 177: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 494, port 494.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 179: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 180: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 546, port 546.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash hits the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 181: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 597, port 597.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 183: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 184: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 642, port 642.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash misses the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash misses the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 185: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 673, port 673.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 187: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 724, port 724.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the senior mindflayer's attack.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 189: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 775, port 775.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 191: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 192: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 816, port 816.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 193: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 835, port 835.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the senior mindflayer's attack.
Your slash hits the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 195: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 196: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 888, port 888.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash grazes the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 197: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 198: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 946, port 946.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash hits the senior mindflayer.
Brawlo's slash hits the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash hits the senior mindflayer.
Your slash hits the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 199: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 200: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1010, port 1010.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 201: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1031, port 1031.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash scratches the senior mindflayer.
Brawlo's slash misses the senior mindflayer.
Brawlo's slash scratches the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash scratches the senior mindflayer.
Your slash misses the senior mindflayer.
Your slash scratches the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 203: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 204: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1096, port 1096.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash grazes the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 205: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1145, port 1145.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash injures the senior mindflayer.
Brawlo's slash grazes the senior mindflayer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the senior mindflayer's attack.
Your slash injures the senior mindflayer.
Your slash grazes the senior mindflayer.
The senior mindflayer has a few scratches.

<<5000>>
```

</details>

### Step 207: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 208: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1172, port 1172.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 209: `Harnessimp: transfer Brawlo`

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
The senior mindflayer walks around here, looking for something useful.
Harnessimp the Swordpupil is here.

<<5000>>
```

</details>

### Step 210: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 211: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 212: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 213: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 214: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 215: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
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

### Step 216: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1196, port 1196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 217: `Harnessimp: rngseed 142004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: load mob 9202`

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

Harnessimp has created the cyclops!

<<5000>>
```

</details>

### Step 219: `Harnessimp: string char cyclops name foe cyclops`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 220: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 222: `Harnessimp: force foe kill Brawlo`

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

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
You parry the cyclops's attack.
The cyclops is in excellent condition.

<<5000>>
```

</details>

### Step 223: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell DISEMBOWELS Brawlo!
Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell DISEMBOWELS you!
You dodge the cyclops's attack.
Your slash scratches the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4958>>
```

</details>

### Step 224: `Harnessimp: rngstat`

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

### Step 225: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops sends Brawlo sprawling with a powerful bash.
Brawlo's slash grazes the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
The cyclops sends you sprawling with a powerful bash!
Your slash grazes the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4953>>
```

</details>

### Step 226: `Harnessimp: rngstat`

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

### Step 227: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4953>>
```

</details>

### Step 228: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 216, port 216.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 229: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4953>>
```

</details>

### Step 230: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 267, port 267.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 231: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's kick hits Brawlo.
Brawlo's slash scratches the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the cyclops's attack with your shield.
The cyclops's kick hits you.
Your slash scratches the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4943>>
```

</details>

### Step 232: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 331, port 331.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 233: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash grazes the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4943>>
```

</details>

### Step 234: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 358, port 358.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cyclops's harm spell *** DEVASTATES *** Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell *** DEVASTATES *** you!
The cyclops has a few scratches.

<<4876>>
```

</details>

### Step 235: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4876>>
```

</details>

### Step 236: `Harnessimp: rngstat`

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

### Step 237: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the cyclops's attack.
Your slash scratches the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4876>>
```

</details>

### Step 238: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 468, port 468.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 239: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the cyclops's attack.
You parry the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4876>>
```

</details>

### Step 240: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 530, port 530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 241: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's smash decimates Brawlo!
The cyclops gets a wild look in his eyes.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
The cyclops's smash decimates you!
The cyclops gets a wild look in his eyes.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4848>>
```

</details>

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 564, port 564.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
You dodge the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4848>>
```

</details>

### Step 244: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 624, port 624.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 245: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
The cyclops's smash maims you!
Your slash scratches the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4813>>
```

</details>

### Step 246: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 697, port 697.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 247: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.
Brawlo's slash misses the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You feel a brief tingling sensation.
The cyclops's smash maims you!
Your slash scratches the cyclops.
Your slash scratches the cyclops.
Your slash misses the cyclops.
The cyclops has a few scratches.

<<4778>>
```

</details>

### Step 248: `Harnessimp: rngstat`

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

### Step 249: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
You dodge the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4778>>
```

</details>

### Step 250: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 793, port 793.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 251: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
The cyclops's kick scratches Brawlo.
Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims you!
The cyclops's kick scratches you.
Your slash scratches the cyclops.
Your slash scratches the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4743>>
```

</details>

### Step 252: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 866, port 866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 253: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.
Brawlo's slash misses the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash scratches the cyclops.
Your slash misses the cyclops.
The cyclops has a few scratches.

<<4743>>
```

</details>

### Step 254: `Harnessimp: rngstat`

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

### Step 255: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell DISEMBOWELS Brawlo!
Brawlo's slash grazes the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell DISEMBOWELS you!
You parry the cyclops's attack.
Your slash grazes the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4708>>
```

</details>

### Step 256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1007, port 1007.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 257: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
Brawlo's slash grazes the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims you!
Your slash grazes the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4673>>
```

</details>

### Step 258: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1040, port 1040.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 259: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims Brawlo!
Brawlo's slash scratches the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cyclops's smash maims you!
You parry the cyclops's attack.
Your slash scratches the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4640>>
```

</details>

### Step 260: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1103, port 1103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 261: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell *** DEVASTATES *** Brawlo!

<<20>>
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell *** DEVASTATES *** you!
The cyclops has a few scratches.

<<4573>>
You parry the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4573>>
```

</details>

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1161, port 1161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell *** DEVASTATES *** Brawlo!
The cyclops's kick grazes Brawlo.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cyclops's harm spell *** DEVASTATES *** you!
You parry the cyclops's attack.
The cyclops's kick grazes you.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4500>>
```

</details>

### Step 264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1218, port 1218.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 265: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.
Brawlo's slash grazes the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the cyclops's attack with your shield.
Your slash scratches the cyclops.
Your slash grazes the cyclops.
The cyclops has a few scratches.

<<4500>>
```

</details>

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1256, port 1256.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4500>>
```

</details>

### Step 268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1310, port 1310.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 269: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the cyclops's attack.
Your slash scratches the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4500>>
```

</details>

### Step 270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1374, port 1374.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the cyclops.
Brawlo's slash scratches the cyclops.
Brawlo's slash scratches the cyclops.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the cyclops's attack.
Your slash grazes the cyclops.
Your slash scratches the cyclops.
Your slash scratches the cyclops.
The cyclops has a few scratches.

<<4500>>
```

</details>

### Step 272: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1439, port 1439.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 273: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 274: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1439, port 1439.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 275: `Harnessimp: transfer Brawlo`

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
A hungry cyclops snarls at you!
Harnessimp the Swordpupil is here.

<<4500>>
```

</details>

### Step 276: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 277: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 278: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 279: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 280: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 281: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 43  Full: 38  Drunk: 0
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

### Step 282: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1439, port 1439.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 283: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<5000>>
```

</details>

### Step 284: `Harnessimp: rngseed 142005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 285: `Harnessimp: load mob 3405`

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

Harnessimp has created the priest!

<<5000>>
```

</details>

### Step 286: `Harnessimp: string char priest name foe priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 287: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 288: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 289: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the priest's attack.
The priest is in excellent condition.

<<5000>>
```

</details>

### Step 290: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest tries to disarm Brawlo, but fails.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the priest's attack with your shield.
The priest tries to disarm you, but fails.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 140, port 140.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 292: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash grazes the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash grazes the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 293: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 168, port 168.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 294: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest tries to disarm Brawlo, but fails.
Brawlo's slash scratches the priest.
Brawlo's slash grazes the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
The priest tries to disarm you, but fails.
Your slash scratches the priest.
Your slash grazes the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 295: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 226, port 226.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 296: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 281, port 281.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 298: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest's pierce misses Brawlo.
Brawlo's slash grazes the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The priest's pierce misses you.
Your slash grazes the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 329, port 329.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 300: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 301: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 352, port 352.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 302: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 399, port 399.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 304: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 305: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 445, port 445.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 306: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash grazes the priest.
The priest has a few scratches.

<<5000>>
```

</details>

### Step 307: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 491, port 491.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 308: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest's pierce hits Brawlo.
Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The priest's pierce hits you.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4991>>
```

</details>

### Step 309: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 523, port 523.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 310: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the priest's attack with your shield.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 311: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 578, port 578.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 312: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 313: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 626, port 626.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 314: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the priest's attack with your shield.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 669, port 669.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 316: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest tries to disarm Brawlo, but fails.
Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
The priest tries to disarm you, but fails.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 317: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 704, port 704.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 318: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash grazes the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash grazes the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 764, port 764.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 320: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
You feel unclean.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 321: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 823, port 823.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 322: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest tries to disarm Brawlo, but fails.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
The priest tries to disarm you, but fails.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 323: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 872, port 872.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 324: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 325: `Harnessimp: rngstat`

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

### Step 326: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest's kick misses Brawlo.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
The priest's kick misses you.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 953, port 953.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 328: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the priest's attack with your shield.
Your slash misses the priest.
The priest has a few scratches.

<<4996>>
```

</details>

### Step 329: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1000, port 1000.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 330: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
The priest's harm spell DISEMBOWELS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4996>>
The priest's harm spell DISEMBOWELS you!
The priest has a few scratches.

<<4954>>
```

</details>

### Step 331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1058, port 1058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 332: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4954>>
```

</details>

### Step 333: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1090, port 1090.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 334: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4954>>
```

</details>

### Step 335: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1141, port 1141.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 336: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the priest.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the priest's attack.
Your slash scratches the priest.
Your slash scratches the priest.
The priest has a few scratches.

<<4954>>
```

</details>

### Step 337: `Harnessimp: rngstat`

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

### Step 338: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The priest's pierce hits Brawlo.
Brawlo's slash scratches the priest.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The priest's pierce hits you.
Your slash scratches the priest.
The priest has a few scratches.

<<4944>>
```

</details>

### Step 339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1255, port 1255.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 340: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1255, port 1255.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 342: `Harnessimp: transfer Brawlo`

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
(White Aura) A priest of God stands here solemnly speaking words of praise.
Harnessimp the Swordpupil is here.

<<4944>>
```

</details>

### Step 343: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 344: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 345: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 346: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 347: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 348: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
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

### Step 349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1255, port 1255.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 350: `Harnessimp: rngseed 142006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 351: `Harnessimp: load mob 7042`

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

Harnessimp has created the guardian naga!

<<5000>>
```

</details>

### Step 352: `Harnessimp: string char naga name foe naga`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 353: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 354: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 355: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
The guardian naga is in excellent condition.

<<5000>>
```

</details>

### Step 356: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash hits the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 357: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian naga's kick misses Brawlo.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
The guardian naga's kick misses you.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 136, port 136.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 187, port 187.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 362: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the guardian naga's attack with your shield.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 363: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 242, port 242.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 364: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 365: `Harnessimp: rngstat`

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

### Step 366: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<5000>>
```

</details>

### Step 367: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 322, port 322.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 368: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian naga's slash grazes Brawlo.
Brawlo's slash scratches the guardian naga.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian naga's slash grazes you.
Your slash scratches the guardian naga.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4994>>
```

</details>

### Step 369: `Harnessimp: rngstat`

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

### Step 370: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4994>>
```

</details>

### Step 371: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 424, port 424.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 372: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian naga's slash misses Brawlo.
Brawlo's slash hits the guardian naga.
Brawlo's slash hits the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian naga's slash misses you.
Your slash hits the guardian naga.
Your slash hits the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<4994>>
```

</details>

### Step 373: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 452, port 452.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 374: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian naga's spell injures Brawlo.

<<20>>
Brawlo's slash grazes the guardian naga.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The guardian naga's spell injures you.
The guardian naga has a few scratches.

<<4980>>
You parry the guardian naga's attack.
Your slash grazes the guardian naga.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 517, port 517.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 376: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 377: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 572, port 572.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 378: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 379: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 620, port 620.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 380: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 647, port 647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 382: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 383: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 703, port 703.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4980>>
```

</details>

### Step 385: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 748, port 748.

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

The guardian naga's slash hits Brawlo.
Brawlo's slash scratches the guardian naga.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian naga's slash hits you.
Your slash scratches the guardian naga.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 387: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 802, port 802.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 389: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 826, port 826.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash misses the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 878, port 878.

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

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 928, port 928.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the guardian naga.
Brawlo's slash hits the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash grazes the guardian naga.
Your slash hits the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 395: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 987, port 987.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash misses the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash misses the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1008, port 1008.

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

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1056, port 1056.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the guardian naga.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash scratches the guardian naga.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4971>>
```

</details>

### Step 401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1114, port 1114.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the guardian naga.
Brawlo's slash grazes the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
Your slash hits the guardian naga.
Your slash grazes the guardian naga.
The guardian naga has a few scratches.

<<4979>>
```

</details>

### Step 403: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1173, port 1173.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian naga tries to disarm Brawlo, but fails.
Brawlo's slash scratches the guardian naga.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the guardian naga's attack.
The guardian naga tries to disarm you, but fails.
Your slash scratches the guardian naga.
The guardian naga has a few scratches.

<<4979>>
```

</details>

### Step 405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1196, port 1196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 406: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1196, port 1196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 408: `Harnessimp: transfer Brawlo`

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
The guardian naga looks kindly at you.
Harnessimp the Swordpupil is here.

<<4979>>
```

</details>

### Step 409: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 410: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 411: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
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

<<5000>>
```

</details>

### Step 413: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 414: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 30000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 40  Full: 32  Drunk: 0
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

### Step 415: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1222, port 1222.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 416: `Harnessimp: rngseed 142007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 417: `Harnessimp: load mob 3404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ok.
The guardian vampire trips Brawlo, sending him to the ground.
The guardian vampire's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has created The guardian vampire!
You parry The guardian vampire's attack.
The guardian vampire trips you and you go down!
The guardian vampire's trip scratches you.
The guardian vampire is in excellent condition.

<<4997>>
```

</details>

### Step 418: `Harnessimp: string char vampire name foe vampire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 419: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 420: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 421: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 422: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses The guardian vampire.
Brawlo's slash grazes The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
Your slash misses The guardian vampire.
Your slash grazes The guardian vampire.
The guardian vampire has a few scratches.

<<4997>>
```

</details>

### Step 423: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 106, port 106.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 424: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls Brawlo.
Brawlo's slash scratches The guardian vampire.
Brawlo's slash grazes The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls you.
Your slash scratches The guardian vampire.
Your slash grazes The guardian vampire.
The guardian vampire has a few scratches.

<<4974>>
```

</details>

### Step 425: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 171, port 171.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 426: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
The guardian vampire dodges your attack.
Your slash grazes The guardian vampire.
The guardian vampire dodges your attack.
The guardian vampire has a few scratches.

<<4974>>
```

</details>

### Step 427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 229, port 229.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 428: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire tries to disarm Brawlo, but fails.
Brawlo's slash grazes The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
The guardian vampire tries to disarm you, but fails.
Your slash grazes The guardian vampire.
The guardian vampire has a few scratches.

<<4974>>
```

</details>

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 251, port 251.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 430: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash injures The guardian vampire.
Brawlo's slash hits The guardian vampire.
Brawlo's slash misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
Your slash injures The guardian vampire.
Your slash hits The guardian vampire.
Your slash misses The guardian vampire.
The guardian vampire has a few scratches.

<<4974>>
```

</details>

### Step 431: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 309, port 309.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 432: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire disarms Brawlo!
Brawlo mauls The guardian vampire.
Brawlo misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry The guardian vampire's attack.
The guardian vampire DISARMS you and sends your weapon flying!
You maul The guardian vampire.
You miss The guardian vampire.
The guardian vampire has a few scratches.

<<4974>>
```

</details>

### Step 433: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 366, port 366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 434: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls Brawlo.
Brawlo maims The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls you.
You maim The guardian vampire!
The guardian vampire has a few scratches.

<<4951>>
```

</details>

### Step 435: `Harnessimp: rngstat`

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

### Step 436: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire trips Brawlo, sending him to the ground.
The guardian vampire's trip grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
The guardian vampire trips you and you go down!
The guardian vampire's trip grazes you.
The guardian vampire dodges your attack.
The guardian vampire has a few scratches.

<<4946>>
```

</details>

### Step 437: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 442, port 442.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 438: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound decimates Brawlo!
Brawlo mauls The guardian vampire.
Brawlo injures The guardian vampire.
Brawlo hits The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound decimates you!
You maul The guardian vampire.
You injure The guardian vampire.
You hit The guardian vampire.
The guardian vampire has a few scratches.

<<4921>>
```

</details>

### Step 439: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 505, port 505.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 440: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell DISEMBOWELS Brawlo!
The guardian vampire's pound mauls Brawlo.
Brawlo decimates The guardian vampire!
Brawlo mauls The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell DISEMBOWELS you!
The guardian vampire's pound mauls you.
You decimate The guardian vampire!
You maul The guardian vampire.
The guardian vampire has a few scratches.

<<4857>>
```

</details>

### Step 441: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 571, port 571.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 442: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls Brawlo.
Brawlo wounds The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls you.
You wound The guardian vampire.
The guardian vampire dodges your attack.
The guardian vampire has a few scratches.

<<4834>>
```

</details>

### Step 443: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 631, port 631.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 444: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
You hit The guardian vampire.
The guardian vampire has a few scratches.

<<4834>>
```

</details>

### Step 445: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 653, port 653.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 446: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses The guardian vampire.
Brawlo decimates The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
You miss The guardian vampire.
You decimate The guardian vampire!
The guardian vampire has a few scratches.

<<4834>>
```

</details>

### Step 447: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 703, port 703.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 448: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound decimates Brawlo!
Brawlo MUTILATES The guardian vampire!
Brawlo wounds The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound decimates you!
You MUTILATE The guardian vampire!
You wound The guardian vampire.
The guardian vampire has a few scratches.

<<4808>>
```

</details>

### Step 449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 761, port 761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 450: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds The guardian vampire.
Brawlo hits The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block The guardian vampire's attack with your shield.
You wound The guardian vampire.
You hit The guardian vampire.
The guardian vampire has a few scratches.

<<4808>>
```

</details>

### Step 451: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 826, port 826.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 452: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits The guardian vampire.
Brawlo mauls The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
You hit The guardian vampire.
You maul The guardian vampire.
The guardian vampire has a few scratches.

<<4808>>
```

</details>

### Step 453: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 856, port 856.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 454: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian vampire's energy drain wounds Brawlo.

<<20>>
Brawlo mauls The guardian vampire.
Brawlo maims The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

You feel your life slipping away!
The guardian vampire's energy drain wounds you.
The guardian vampire has a few scratches.

<<4788>>
You dodge The guardian vampire's attack.
You maul The guardian vampire.
You maim The guardian vampire!
The guardian vampire has a few scratches.

<<4788>>
```

</details>

### Step 455: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 919, port 919.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 456: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell *** DEVASTATES *** Brawlo!
The guardian vampire's pound mauls Brawlo.
Brawlo wounds The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell *** DEVASTATES *** you!
The guardian vampire's pound mauls you.
You wound The guardian vampire.
The guardian vampire dodges your attack.
The guardian vampire has a few scratches.

<<4704>>
```

</details>

### Step 457: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 988, port 988.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 458: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls Brawlo.
Brawlo devastates The guardian vampire!
Brawlo decimates The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound mauls you.
You devastate The guardian vampire!
You decimate The guardian vampire!
The guardian vampire has a few scratches.

<<4680>>
```

</details>

### Step 459: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1051, port 1051.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 460: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
The guardian vampire dodges your attack.
You miss The guardian vampire.
The guardian vampire has a few scratches.

<<4680>>
```

</details>

### Step 461: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1084, port 1084.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 462: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell DISEMBOWELS Brawlo!

<<20>>
The guardian vampire trips Brawlo, sending him to the ground.
The guardian vampire's trip grazes Brawlo.
Brawlo mauls The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The guardian vampire's harm spell DISEMBOWELS you!
The guardian vampire has a few scratches.

<<4638>>
You dodge The guardian vampire's attack.
The guardian vampire trips you and you go down!
The guardian vampire's trip grazes you.
You maul The guardian vampire.
The guardian vampire has a few scratches.

<<4632>>
```

</details>

### Step 463: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1144, port 1144.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 464: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound wounds Brawlo.
Brawlo decimates The guardian vampire!
Brawlo mauls The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound wounds you.
You decimate The guardian vampire!
You maul The guardian vampire.
The guardian vampire has a few scratches.

<<4612>>
```

</details>

### Step 465: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1200, port 1200.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 466: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo decimates The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
You decimate The guardian vampire!
The guardian vampire has a few scratches.

<<4612>>
```

</details>

### Step 467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1249, port 1249.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 468: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound wounds Brawlo.
Brawlo devastates The guardian vampire!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's pound wounds you.
You devastate The guardian vampire!
The guardian vampire has some small wounds and bruises.

<<4594>>
```

</details>

### Step 469: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1274, port 1274.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 470: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The guardian vampire's trip misses Brawlo.
Brawlo hits The guardian vampire.
Brawlo mauls The guardian vampire.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge The guardian vampire's attack.
The guardian vampire's trip misses you.
You hit The guardian vampire.
You maul The guardian vampire.
The guardian vampire has some small wounds and bruises.

<<4594>>
```

</details>

### Step 471: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1339, port 1339.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 472: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 473: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1339, port 1339.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 474: `Harnessimp: transfer Brawlo`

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

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     You see a sub issue sword here.
A vampire is here hiding his face from your light source.
Harnessimp the Swordpupil is here.

<<4594>>
```

</details>

### Step 475: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 476: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 477: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 478: `Brawlo: get sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo gets a sub issue sword.

<<20>>
```

</details>

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You get a sub issue sword.

<<5000>>
```

</details>

### Step 479: `Brawlo: wield sword`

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
A sub issue sword feels like a part of you!

<<5000>>
```

</details>

### Step 480: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 481: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 482: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 39  Full: 30  Drunk: 0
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

### Step 483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1365, port 1365.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 484: `Harnessimp: rngseed 142008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 485: `Harnessimp: load mob 2014`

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

Harnessimp has created the evil necromancer!

<<5000>>
```

</details>

### Step 486: `Harnessimp: string char necromancer name foe necromancer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 487: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 488: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 489: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
The evil necromancer is in excellent condition.

<<5000>>
```

</details>

### Step 490: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash hits the evil necromancer.
Brawlo's slash misses the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
The evil necromancer tries to disarm you, but fails.
Your slash hits the evil necromancer.
Your slash misses the evil necromancer.
The evil necromancer has a few scratches.

<<5000>>
```

</details>

### Step 491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 492: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer's slash grazes Brawlo.
Brawlo's slash grazes the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The evil necromancer's slash grazes you.
Your slash grazes the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 493: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 159, port 159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 494: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the evil necromancer's attack.
The evil necromancer tries to disarm you, but fails.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 495: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 183, port 183.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 496: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash grazes the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 497: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 236, port 236.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 498: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the evil necromancer's attack.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 499: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 288, port 288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 500: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer's trip misses Brawlo.
Brawlo's slash hits the evil necromancer.
Brawlo's slash grazes the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
The evil necromancer's trip misses you.
Your slash hits the evil necromancer.
Your slash grazes the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 501: `Harnessimp: rngstat`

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

### Step 502: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.
Brawlo's slash grazes the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash hits the evil necromancer.
Your slash grazes the evil necromancer.
The evil necromancer has a few scratches.

<<4994>>
```

</details>

### Step 503: `Harnessimp: rngstat`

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

### Step 504: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer's chilling touch hits Brawlo.
Brawlo's slash hits the evil necromancer.
Brawlo's slash grazes the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The evil necromancer's chilling touch hits you.
You parry the evil necromancer's attack.
Your slash hits the evil necromancer.
Your slash grazes the evil necromancer.
The evil necromancer has a few scratches.

<<4982>>
```

</details>

### Step 505: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 419, port 419.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 506: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the evil necromancer's attack.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4982>>
```

</details>

### Step 507: `Harnessimp: rngstat`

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

### Step 508: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.
Brawlo's slash grazes the evil necromancer.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash hits the evil necromancer.
Your slash grazes the evil necromancer.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4982>>
```

</details>

### Step 509: `Harnessimp: rngstat`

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

### Step 510: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the evil necromancer.
Brawlo's slash grazes the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the evil necromancer's attack.
Your slash grazes the evil necromancer.
Your slash grazes the evil necromancer.
The evil necromancer has a few scratches.

<<4982>>
```

</details>

### Step 511: `Harnessimp: rngstat`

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

### Step 512: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the evil necromancer.
Brawlo's slash grazes the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash grazes the evil necromancer.
Your slash grazes the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4987>>
```

</details>

### Step 513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 651, port 651.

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

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the evil necromancer.
Brawlo's slash misses the evil necromancer.

<<20>>
Brawlo turns blue and shivers.
The evil necromancer's chilling touch injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash scratches the evil necromancer.
Your slash misses the evil necromancer.
The evil necromancer has a few scratches.

<<4987>>
The evil necromancer's chilling touch injures you.
The evil necromancer has a few scratches.

<<4973>>
```

</details>

### Step 515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 708, port 708.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.

<<20>>
The evil necromancer's chilling touch injures Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You dodge the evil necromancer's attack.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4973>>
The evil necromancer's chilling touch injures you.
The evil necromancer has a few scratches.

<<4960>>
```

</details>

### Step 517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 767, port 767.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash hits the evil necromancer.
Brawlo's slash scratches the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
The evil necromancer tries to disarm you, but fails.
Your slash hits the evil necromancer.
Your slash scratches the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4960>>
```

</details>

### Step 519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 800, port 800.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4960>>
```

</details>

### Step 521: `Harnessimp: rngstat`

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

### Step 522: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The evil necromancer's trip misses Brawlo.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
The evil necromancer's trip misses you.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4960>>
```

</details>

### Step 523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 895, port 895.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The evil necromancer's slash hits Brawlo.
Brawlo's slash scratches the evil necromancer.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The evil necromancer's slash hits you.
Your slash scratches the evil necromancer.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4949>>
```

</details>

### Step 525: `Harnessimp: rngstat`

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

### Step 526: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
The evil necromancer tries to disarm you, but fails.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4949>>
```

</details>

### Step 527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 980, port 980.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

The evil necromancer's slash grazes Brawlo.
Brawlo's slash hits the evil necromancer.
Brawlo's slash scratches the evil necromancer.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You feel unclean.
The evil necromancer's slash grazes you.
Your slash hits the evil necromancer.
Your slash scratches the evil necromancer.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 529: `Harnessimp: rngstat`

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

### Step 530: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash scratches the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 531: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1096, port 1096.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
Your slash hits the evil necromancer.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 533: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1150, port 1150.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 534: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The evil necromancer tries to disarm Brawlo, but fails.
Brawlo's slash hits the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the evil necromancer's attack with your shield.
The evil necromancer tries to disarm you, but fails.
Your slash hits the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 535: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1176, port 1176.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 536: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash hits the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 537: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1227, port 1227.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 538: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the evil necromancer.
Brawlo's slash scratches the evil necromancer.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the evil necromancer's attack.
Your slash grazes the evil necromancer.
Your slash scratches the evil necromancer.
The evil necromancer has a few scratches.

<<4941>>
```

</details>

### Step 539: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1282, port 1282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 540: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 541: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1282, port 1282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 542: `Harnessimp: transfer Brawlo`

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
The evil necromancer makes undead soldiers from corpses.
Harnessimp the Swordpupil is here.

<<4941>>
```

</details>

### Step 543: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 544: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 545: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 546: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 547: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 548: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 38  Full: 28  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 6 hours with bits none, level 15.

<<20>>
```

</details>

### Step 549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1308, port 1308.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 550: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: chill touch    : modifies strength by -1 for 6 hours

<<5000>>
```

</details>

### Step 551: `Harnessimp: rngseed 142009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 552: `Harnessimp: load mob 7041`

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

Harnessimp has created the sea hag!

<<5000>>
```

</details>

### Step 553: `Harnessimp: string char hag name foe hag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 554: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 555: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 556: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag is in excellent condition.

<<5000>>
```

</details>

### Step 557: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 558: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 86, port 86.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 559: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 560: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 116, port 116.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 561: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 562: `Harnessimp: rngstat`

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

### Step 563: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
Your slash hits the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 564: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 225, port 225.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 565: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 566: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 287, port 287.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 567: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash scratches the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 568: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 316, port 316.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 569: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 570: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 369, port 369.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 571: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 572: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 427, port 427.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 573: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sea hag's trip misses Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
The sea hag's trip misses you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 574: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 471, port 471.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 575: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 576: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 504, port 504.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 577: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 578: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 548, port 548.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 579: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 580: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 603, port 603.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 581: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the sea hag's attack with your shield.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 582: `Harnessimp: rngstat`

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

### Step 583: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the sea hag.
Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash scratches the sea hag.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 584: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 675, port 675.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 585: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag tries to disarm you, but fails.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<5000>>
```

</details>

### Step 586: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 723, port 723.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 587: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures Brawlo.
Brawlo's slash misses the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's slash injures you.
Your slash misses the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4987>>
```

</details>

### Step 588: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 779, port 779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 589: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash hits the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
The sea hag tries to disarm you, but fails.
Your slash hits the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4987>>
```

</details>

### Step 590: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 831, port 831.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 591: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4987>>
```

</details>

### Step 592: `Harnessimp: rngstat`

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

### Step 593: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits the sea hag.
Brawlo's slash grazes the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash hits the sea hag.
Your slash grazes the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4987>>
```

</details>

### Step 594: `Harnessimp: rngstat`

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

### Step 595: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash scratches the sea hag.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the sea hag's attack.
The sea hag tries to disarm you, but fails.
Your slash scratches the sea hag.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4987>>
```

</details>

### Step 596: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 980, port 980.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 597: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The sea hag's slash scratches Brawlo.
Brawlo's slash scratches the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sea hag's slash scratches you.
Your slash scratches the sea hag.
The sea hag has a few scratches.

<<4983>>
```

</details>

### Step 598: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1024, port 1024.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 599: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The sea hag's trip misses Brawlo.
Brawlo's slash scratches the sea hag.
Brawlo's slash misses the sea hag.
Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
The sea hag's trip misses you.
Your slash scratches the sea hag.
Your slash misses the sea hag.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4983>>
```

</details>

### Step 600: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1054, port 1054.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 601: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4983>>
```

</details>

### Step 602: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1096, port 1096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 603: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The sea hag's chilling touch injures Brawlo.

<<20>>
The sea hag tries to disarm Brawlo, but fails.
Brawlo's slash scratches the sea hag.
Brawlo's slash hits the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The sea hag's chilling touch injures you.
The sea hag has a few scratches.

<<4969>>
You dodge the sea hag's attack.
The sea hag tries to disarm you, but fails.
Your slash scratches the sea hag.
Your slash hits the sea hag.
The sea hag has a few scratches.

<<4969>>
```

</details>

### Step 604: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1154, port 1154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 605: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes the sea hag.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the sea hag's attack.
Your slash grazes the sea hag.
The sea hag has a few scratches.

<<4977>>
```

</details>

### Step 606: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1211, port 1211.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 607: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 608: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1211, port 1211.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 609: `Harnessimp: transfer Brawlo`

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
The sea hag is swimming around here.
Harnessimp the Swordpupil is here.

<<4977>>
```

</details>

### Step 610: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 611: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 612: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 613: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 614: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 615: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 36  Hunger: 36  Full: 24  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 4 hours with bits none, level 15.

<<20>>
```

</details>

### Step 616: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1211, port 1211.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 617: `Harnessimp: rngseed 142010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 618: `Harnessimp: load mob 8006`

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

Harnessimp has created a rookie judge!

<<5000>>
```

</details>

### Step 619: `Harnessimp: string char judge name foe judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 620: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 621: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 622: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge is in excellent condition.

<<5000>>
```

</details>

### Step 623: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash hits a rookie judge.
A rookie judge has a few scratches.

<<5000>>
```

</details>

### Step 624: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 87, port 87.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
A rookie judge's high explosive ammo MUTILATES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

A rookie judge's high explosive ammo MUTILATES you!
A rookie judge has a few scratches.

<<4960>>
```

</details>

### Step 625: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A rookie judge's pound injures Brawlo.
Brawlo's slash misses a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A rookie judge's pound injures you.
Your slash misses a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4947>>
```

</details>

### Step 626: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 140, port 140.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 627: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash hits a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4947>>
```

</details>

### Step 628: `Harnessimp: rngstat`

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

### Step 629: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

A rookie judge's pound injures Brawlo.
Brawlo's slash hits a rookie judge.
Brawlo's slash scratches a rookie judge.

<<20>>
A rookie judge's high explosive ammo maims Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

A rookie judge's pound injures you.
Your slash hits a rookie judge.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4934>>
A rookie judge's high explosive ammo maims you!
A rookie judge has a few scratches.

<<4901>>
```

</details>

### Step 630: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 260, port 260.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 631: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A rookie judge tries to disarm Brawlo, but fails.
Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge tries to disarm you, but fails.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4901>>
```

</details>

### Step 632: `Harnessimp: rngstat`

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

### Step 633: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash scratches a rookie judge.
A rookie judge dodges your attack.
A rookie judge has a few scratches.

<<4901>>
```

</details>

### Step 634: `Harnessimp: rngstat`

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

### Step 635: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash scratches a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4901>>
```

</details>

### Step 636: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 388, port 388.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 637: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.
Brawlo's slash scratches a rookie judge.
Brawlo's slash scratches a rookie judge.

<<20>>
A rookie judge's high explosive ammo devastates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash scratches a rookie judge.
Your slash scratches a rookie judge.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4901>>
A rookie judge's high explosive ammo devastates you!
A rookie judge has a few scratches.

<<4870>>
```

</details>

### Step 638: `Harnessimp: rngstat`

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

### Step 639: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block a rookie judge's attack with your shield.
Your slash hits a rookie judge.
A rookie judge dodges your attack.
A rookie judge has a few scratches.

<<4870>>
```

</details>

### Step 640: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 488, port 488.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 641: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A rookie judge tries to disarm Brawlo, but fails.
Brawlo's slash scratches a rookie judge.
Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
A rookie judge tries to disarm you, but fails.
Your slash scratches a rookie judge.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4870>>
```

</details>

### Step 642: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 548, port 548.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 643: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash scratches a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4870>>
```

</details>

### Step 644: `Harnessimp: rngstat`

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

### Step 645: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

A rookie judge's pound wounds Brawlo.
Brawlo's slash scratches a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
A rookie judge's high explosive ammo DISEMBOWELS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

A rookie judge's pound wounds you.
Your slash scratches a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4851>>
A rookie judge's high explosive ammo DISEMBOWELS you!
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 646: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 659, port 659.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 647: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A rookie judge tries to disarm Brawlo, but fails.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block a rookie judge's attack with your shield.
A rookie judge tries to disarm you, but fails.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 648: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 686, port 686.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 649: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash hits a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 650: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 731, port 731.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.
Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash scratches a rookie judge.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 652: `Harnessimp: rngstat`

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

### Step 653: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 654: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 840, port 840.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 656: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 860, port 860.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4808>>
```

</details>

### Step 658: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 910, port 910.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

A rookie judge's high explosive ammo MUTILATES Brawlo!
Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A rookie judge's high explosive ammo MUTILATES you!
You parry a rookie judge's attack.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 660: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 972, port 972.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a rookie judge.
Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash grazes a rookie judge.
Your slash hits a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 662: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1035, port 1035.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash grazes a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash grazes a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 664: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1061, port 1061.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a rookie judge's attack.
Your slash hits a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 666: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1108, port 1108.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

A rookie judge tries to disarm Brawlo, but fails.
Brawlo's slash scratches a rookie judge.
Brawlo's slash scratches a rookie judge.
Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge tries to disarm you, but fails.
Your slash scratches a rookie judge.
Your slash scratches a rookie judge.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 668: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1172, port 1172.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 669: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash scratches a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
Your slash scratches a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 670: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1218, port 1218.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 671: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash hits a rookie judge.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry a rookie judge's attack.
A rookie judge dodges your attack.
Your slash hits a rookie judge.
A rookie judge has a few scratches.

<<4775>>
```

</details>

### Step 672: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1244, port 1244.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 673: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 674: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1272, port 1272.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 675: `Harnessimp: transfer Brawlo`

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
A Rookie judge is on his first beat here.
Harnessimp the Swordpupil is here.

<<4775>>
```

</details>

### Step 676: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 677: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 678: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 679: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 680: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 681: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 35  Hunger: 35  Full: 22  Drunk: 0
Carry number: 5  Carry weight: 14
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 3 hours with bits none, level 15.

<<20>>
```

</details>

### Step 682: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1272, port 1272.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 683: `Harnessimp: rngseed 142011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 684: `Harnessimp: load mob 7040`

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

Harnessimp has created the red dragon!

<<5000>>
```

</details>

### Step 685: `Harnessimp: string char dragon name foe dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 686: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 687: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
The red dragon tries to disarm Brawlo, but fails.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
The red dragon tries to disarm you, but fails.
The red dragon is in excellent condition.

<<5000>>
```

</details>

### Step 688: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ok.
The red dragon's pound maims Brawlo!
Brawlo's slash scratches the red dragon.
Brawlo's slash misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound maims you!
Your slash scratches the red dragon.
Your slash misses the red dragon.
The red dragon has a few scratches.

<<4967>>
```

</details>

### Step 689: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 690: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 130, port 130.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash grazes the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You parry the red dragon's attack.
Your slash grazes the red dragon.
The red dragon has a few scratches.

<<4967>>
```

</details>

### Step 691: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 692: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 180, port 180.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo's slash misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You parry the red dragon's attack.
The red dragon dodges your attack.
Your slash misses the red dragon.
The red dragon has a few scratches.

<<4967>>
```

</details>

### Step 693: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 694: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 238, port 238.

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon disarms Brawlo!
Brawlo mauls the red dragon.
Brawlo hits the red dragon.
Brawlo maims the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
The red dragon DISARMS you and sends your weapon flying!
You maul the red dragon.
You hit the red dragon.
You maim the red dragon!
The red dragon has a few scratches.

<<4967>>
```

</details>

### Step 695: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 696: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 269, port 269.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo decimates the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
The red dragon dodges your attack.
You decimate the red dragon!
The red dragon has a few scratches.

<<4967>>
```

</details>

### Step 697: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 698: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 320, port 320.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound mauls Brawlo.
Brawlo wounds the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound mauls you.
You wound the red dragon.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4943>>
```

</details>

### Step 699: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 700: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 384, port 384.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the red dragon.
Brawlo wounds the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
You miss the red dragon.
You wound the red dragon.
The red dragon has a few scratches.

<<4943>>
```

</details>

### Step 701: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 702: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 437, port 437.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound devastates Brawlo!
Brawlo mauls the red dragon.
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound devastates you!
You maul the red dragon.
You miss the red dragon.
The red dragon has a few scratches.

<<4911>>
```

</details>

### Step 703: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 704: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 472, port 472.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo decimates the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
The red dragon dodges your attack.
You decimate the red dragon!
The red dragon has a few scratches.

<<4911>>
```

</details>

### Step 705: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 706: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 534, port 534.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4911>>
```

</details>

### Step 707: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 708: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 584, port 584.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound maims Brawlo!
Brawlo wounds the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's pound maims you!
You wound the red dragon.
The red dragon has a few scratches.

<<4878>>
```

</details>

### Step 709: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 710: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 642, port 642.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
You miss the red dragon.
The red dragon has a few scratches.

<<4878>>
```

</details>

### Step 711: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 712: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 660, port 660.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo hits the red dragon.
Brawlo devastates the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
You hit the red dragon.
You devastate the red dragon!
The red dragon has a few scratches.

<<4856>>
```

</details>

### Step 713: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 714: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 733, port 733.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound maims Brawlo!
Brawlo maims the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound maims you!
You maim the red dragon!
The red dragon parries your attack.
The red dragon has a few scratches.

<<4823>>
```

</details>

### Step 715: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 716: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 794, port 794.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound misses Brawlo.
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound misses you.
You miss the red dragon.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4823>>
```

</details>

### Step 717: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 718: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 841, port 841.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound mauls Brawlo.
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's pound mauls you.
You miss the red dragon.
The red dragon has a few scratches.

<<4799>>
```

</details>

### Step 719: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 720: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 866, port 866.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
You miss the red dragon.
The red dragon has a few scratches.

<<4771>>
```

</details>

### Step 721: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 722: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 915, port 915.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo injures the red dragon.
Brawlo hits the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
You injure the red dragon.
You hit the red dragon.
The red dragon has a few scratches.

<<4743>>
```

</details>

### Step 723: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 724: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 970, port 970.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
The red dragon dodges your attack.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4716>>
```

</details>

### Step 725: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 726: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1028, port 1028.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo wounds the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
You wound the red dragon.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4688>>
```

</details>

### Step 727: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 728: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1059, port 1059.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
You miss the red dragon.
The red dragon dodges your attack.
The red dragon has a few scratches.

<<4688>>
```

</details>

### Step 729: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 730: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1115, port 1115.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo injures the red dragon.
Brawlo injures the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The red dragon's pound decimates you!
You injure the red dragon.
You injure the red dragon.
The red dragon has a few scratches.

<<4662>>
```

</details>

### Step 731: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 732: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1170, port 1170.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo decimates the red dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the red dragon's attack.
You decimate the red dragon!
The red dragon has a few scratches.

<<4662>>
```

</details>

### Step 733: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon breathes forth a cone of fire.
Brawlo is blinded by smoke!
The red dragon's blast of flame does UNSPEAKABLE things to Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The red dragon breathes a cone of hot fire over you!
Your eyes tear up from smoke...you can't see a thing!
Someone's blast of flame does UNSPEAKABLE things to you!

<<4366>>
```

</details>

### Step 734: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1281, port 1281.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound devastates Brawlo!
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's pound devastates you!
Someone dodges your attack.
You miss someone.

<<4336>>
```

</details>

### Step 735: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 736: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1314, port 1314.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
Someone dodges your attack.
You miss someone.

<<4336>>
```

</details>

### Step 737: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 738: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1368, port 1368.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The red dragon's pound decimates Brawlo!
Brawlo injures the red dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's pound decimates you!
You injure someone.
Someone dodges your attack.

<<4310>>
```

</details>

### Step 739: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 740: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1401, port 1401.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 741: `Harnessimp: transfer Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4310>>
```

</details>

### Step 742: `Harnessimp: restore Brawlo`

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

Someone has restored you.

<<5000>>
```

</details>

### Step 743: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 744: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 745: `Brawlo: get sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no sword here.

<<5000>>
```

</details>

### Step 746: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<5000>>
```

</details>

### Step 747: `Harnessimp: purge`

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

Someone purges the room!

<<5000>>
```

</details>

### Step 748: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 749: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: -3  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 48  Hunger: 34  Full: 20  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by blind
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'fire breath' modifies hit roll by -4 for 1 hours with bits blind, level 32.
Spell: 'chill touch' modifies strength by -1 for 2 hours with bits none, level 15.

<<20>>
```

</details>

### Step 750: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1431, port 1431.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 751: `Harnessimp: rngseed 142012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 752: `Harnessimp: load mob 4150`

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

Someone has created someone!

<<5000>>
```

</details>

### Step 753: `Harnessimp: string char blue name foe blue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 754: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 755: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 756: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The blue bat's shocking bite scratches Brawlo.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
Someone's shocking bite scratches you.

<<4996>>
```

</details>

### Step 757: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the blue bat.
Brawlo decimates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You dodge someone's attack.
You injure someone.
You decimate someone!

<<4996>>
```

</details>

### Step 758: `Harnessimp: rngstat`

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

### Step 759: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits the blue bat.
Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You dodge someone's attack.
You hit someone.
You miss someone.

<<4996>>
```

</details>

### Step 760: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 138, port 138.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 761: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite hits Brawlo.
Brawlo mauls the blue bat.
Brawlo grazes the blue bat.
Brawlo devastates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Someone's shocking bite hits you.
You dodge someone's attack.
You maul someone.
You graze someone.
You devastate someone!

<<4987>>
```

</details>

### Step 762: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 206, port 206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 763: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite grazes Brawlo.
Brawlo devastates the blue bat!
Brawlo devastates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
Someone's shocking bite grazes you.
You devastate someone!
You devastate someone!

<<4980>>
```

</details>

### Step 764: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 236, port 236.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 765: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo injures the blue bat.
Brawlo mauls the blue bat.
Brawlo injures the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You block someone's attack with your shield.
You injure someone.
You maul someone.
You injure someone.

<<4980>>
```

</details>

### Step 766: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 304, port 304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 767: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
Brawlo decimates the blue bat!
Brawlo injures the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
You dodge someone's attack.
You decimate someone!
You injure someone.

<<4983>>
```

</details>

### Step 768: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 381, port 381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 769: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the blue bat.
Brawlo devastates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You block someone's attack with your shield.
You injure someone.
You devastate someone!

<<4983>>
```

</details>

### Step 770: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 432, port 432.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 771: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
Brawlo grazes the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
You dodge someone's attack.
You graze someone.

<<4981>>
```

</details>

### Step 772: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 457, port 457.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 773: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite grazes Brawlo.
Brawlo grazes the blue bat.
Brawlo mauls the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
Someone's shocking bite grazes you.
You graze someone.
You maul someone.

<<4973>>
```

</details>

### Step 774: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 525, port 525.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 775: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
The blue bat's shocking bite grazes Brawlo.
Brawlo injures the blue bat.
Brawlo injures the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
Someone's shocking bite grazes you.
You injure someone.
You injure someone.

<<4965>>
```

</details>

### Step 776: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 581, port 581.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 777: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite misses Brawlo.
Brawlo injures the blue bat.
Brawlo maims the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
Someone's shocking bite misses you.
You injure someone.
You maim someone!

<<4965>>
```

</details>

### Step 778: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 640, port 640.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 779: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite misses Brawlo.
Brawlo mauls the blue bat.
Brawlo wounds the blue bat.
Brawlo decimates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Someone's shocking bite misses you.
You block someone's attack with your shield.
You maul someone.
You wound someone.
You decimate someone!

<<4965>>
```

</details>

### Step 780: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 684, port 684.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 781: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
Brawlo mauls the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
You dodge someone's attack.
You maul someone.

<<4961>>
```

</details>

### Step 782: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 733, port 733.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 783: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat breathes a bolt of lightning at Brawlo.
The blue bat's blast of lightning <<< ERADICATES >>> Brawlo!
Brawlo hits the blue bat.
Brawlo decimates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Someone breathes a bolt of lightning at you!
Someone's blast of lightning <<< ERADICATES >>> you!
You block someone's attack with your shield.
You block someone's attack with your shield.
You hit someone.
You decimate someone!

<<4822>>
```

</details>

### Step 784: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 833, port 833.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 785: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the blue bat.
Brawlo hits the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
You dodge someone's attack.
You wound someone.
You hit someone.

<<4822>>
```

</details>

### Step 786: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 896, port 896.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 787: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite misses Brawlo.
Brawlo maims the blue bat!
Brawlo maims the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite misses you.
You block someone's attack with your shield.
You maim someone!
You maim someone!

<<4822>>
```

</details>

### Step 788: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 930, port 930.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 789: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The blue bat breathes a bolt of lightning at Brawlo.
The blue bat's blast of lightning <<< ERADICATES >>> Brawlo!

<<20>>
The blue bat's shocking bite scratches Brawlo.
The blue bat's shocking bite grazes Brawlo.
Brawlo misses the blue bat.
Brawlo devastates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Someone breathes a bolt of lightning at you!
Someone's blast of lightning <<< ERADICATES >>> you!

<<4682>>
Someone's shocking bite scratches you.
Someone's shocking bite grazes you.
You miss someone.
You devastate someone!

<<4672>>
```

</details>

### Step 790: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1009, port 1009.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 791: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the blue bat.
Brawlo hits the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
You dodge someone's attack.
You injure someone.
You hit someone.

<<4672>>
```

</details>

### Step 792: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1074, port 1074.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 793: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo maims the blue bat!
Brawlo grazes the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You dodge someone's attack.
You maim someone!
You graze someone.

<<4672>>
```

</details>

### Step 794: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1132, port 1132.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 795: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the blue bat.
Brawlo hits the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge someone's attack.
You block someone's attack with your shield.
You wound someone.
You hit someone.

<<4672>>
```

</details>

### Step 796: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1165, port 1165.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 797: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block someone's attack with your shield.
You block someone's attack with your shield.
You miss someone.

<<4672>>
```

</details>

### Step 798: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1219, port 1219.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 799: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
The blue bat's shocking bite misses Brawlo.
Brawlo wounds the blue bat.
Brawlo grazes the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
Someone's shocking bite misses you.
You wound someone.
You graze someone.

<<4668>>
```

</details>

### Step 800: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1281, port 1281.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 801: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite scratches Brawlo.
The blue bat's shocking bite hits Brawlo.
Brawlo mauls the blue bat.
Brawlo hits the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite scratches you.
Someone's shocking bite hits you.
You maul someone.
You hit someone.

<<4655>>
```

</details>

### Step 802: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1342, port 1342.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 803: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite hits Brawlo.
Brawlo wounds the blue bat.
Brawlo wounds the blue bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Someone's shocking bite hits you.
You dodge someone's attack.
You wound someone.
You wound someone.

<<4646>>
```

</details>

### Step 804: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1372, port 1372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 805: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The blue bat's shocking bite hits Brawlo.
Brawlo devastates the blue bat!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Someone's shocking bite hits you.
You dodge someone's attack.
You devastate someone!

<<4637>>
```

</details>

### Step 806: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1421, port 1421.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 807: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 808: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1421, port 1421.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 809: `Harnessimp: transfer Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Someone has transferred you.
You can't see a thing!

<<4637>>
```

</details>

### Step 810: `Harnessimp: restore Brawlo`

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

Someone has restored you.

<<5000>>
```

</details>

### Step 811: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 812: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are already standing.
The smoke leaves your eyes.

<<5000>>
```

</details>

### Step 813: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 814: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 815: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(15)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 46  Hunger: 32  Full: 16  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 1
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'chill touch' modifies strength by -1 for 0 hours with bits none, level 15.

<<20>>
```

</details>

### Step 816: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1454, port 1454.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 817: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: chill touch    : modifies strength by -1 for 0 hours

<<5000>>
```

</details>

### Step 818: `Harnessimp: rngseed 142013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 819: `Harnessimp: load mob 4152`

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

Harnessimp has created the green bat!

<<5000>>
```

</details>

### Step 820: `Harnessimp: string char green name foe green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 821: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 822: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 823: `Harnessimp: force foe kill Brawlo`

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

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
The green bat is in excellent condition.

<<5000>>
```

</details>

### Step 824: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo injures the green bat.
Brawlo hits the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You injure the green bat.
You hit the green bat.
The green bat has a few scratches.

<<5000>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4901>>
```

</details>

### Step 825: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 826: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat's bite misses Brawlo.
Brawlo devastates the green bat!
Brawlo mauls the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The green bat's bite misses you.
You block the green bat's attack with your shield.
You devastate the green bat!
You maul the green bat.
The green bat has a few scratches.

<<4901>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4803>>
```

</details>

### Step 827: `Harnessimp: rngstat`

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

### Step 828: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The green bat's bite scratches Brawlo.
Brawlo hits the green bat.
Brawlo devastates the green bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
The green bat's bite scratches you.
You hit the green bat.
You devastate the green bat!
The green bat has a few scratches.

<<4802>>
```

</details>

### Step 829: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 213, port 213.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 830: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
Brawlo hits the green bat.
Brawlo decimates the green bat!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
You block the green bat's attack with your shield.
You block the green bat's attack with your shield.
You hit the green bat.
You decimate the green bat!
The green bat has a few scratches.

<<4704>>
```

</details>

### Step 831: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 291, port 291.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 832: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo mauls the green bat.
Brawlo decimates the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You maul the green bat.
You decimate the green bat!
The green bat has a few scratches.

<<4704>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4607>>
```

</details>

### Step 833: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 369, port 369.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 834: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo wounds the green bat.
Brawlo mauls the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You block the green bat's attack with your shield.
You dodge the green bat's attack.
You wound the green bat.
You maul the green bat.
The green bat has a few scratches.

<<4607>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4510>>
```

</details>

### Step 835: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 439, port 439.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 836: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo injures the green bat.
Brawlo wounds the green bat.
Brawlo wounds the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You injure the green bat.
You wound the green bat.
You wound the green bat.
The green bat has a few scratches.

<<4510>>
```

</details>

### Step 837: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 477, port 477.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 838: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
Brawlo injures the green bat.
Brawlo misses the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
You dodge the green bat's attack.
You dodge the green bat's attack.
You injure the green bat.
You miss the green bat.
The green bat has a few scratches.

<<4414>>
```

</details>

### Step 839: `Harnessimp: rngstat`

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

### Step 840: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat's bite scratches Brawlo.
Brawlo hits the green bat.
Brawlo devastates the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You block the green bat's attack with your shield.
The green bat's bite scratches you.
You hit the green bat.
You devastate the green bat!
The green bat has a few scratches.

<<4412>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4316>>
```

</details>

### Step 841: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 635, port 635.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 842: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo maims the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
Brawlo looks very ill.
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You maim the green bat!
The green bat has a few scratches.

<<4316>>
The green bat breathes out a cloud of poisonous gas!
You feel poison coursing through your veins.
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4220>>
```

</details>

### Step 843: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 699, port 699.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 844: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the green bat.
Brawlo misses the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You injure the green bat.
You miss the green bat.
The green bat has a few scratches.

<<4220>>
```

</details>

### Step 845: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 729, port 729.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 846: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
Brawlo grazes the green bat.
Brawlo wounds the green bat.
Brawlo mauls the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
You dodge the green bat's attack.
You dodge the green bat's attack.
You graze the green bat.
You wound the green bat.
You maul the green bat.
The green bat has a few scratches.

<<4124>>
```

</details>

### Step 847: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 818, port 818.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 848: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo wounds the green bat.
Brawlo maims the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You wound the green bat.
You maim the green bat!
The green bat has a few scratches.

<<4124>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<4029>>
```

</details>

### Step 849: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 897, port 897.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 850: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo misses the green bat.
Brawlo grazes the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You miss the green bat.
You graze the green bat.
The green bat has a few scratches.

<<4029>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has a few scratches.

<<3934>>
```

</details>

### Step 851: `Harnessimp: rngstat`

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

### Step 852: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the green bat's attack with your shield.
You dodge the green bat's attack.
You maul the green bat.
The green bat has a few scratches.

<<3934>>
```

</details>

### Step 853: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 992, port 992.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 854: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
Brawlo decimates the green bat!
Brawlo wounds the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
You dodge the green bat's attack.
You dodge the green bat's attack.
You decimate the green bat!
You wound the green bat.
The green bat has a few scratches.

<<3840>>
```

</details>

### Step 855: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1081, port 1081.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 856: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Brawlo misses the green bat.
Brawlo wounds the green bat.
Brawlo wounds the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (14 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You miss the green bat.
You wound the green bat.
You wound the green bat.
The green bat has some small wounds and bruises.

<<3840>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has some small wounds and bruises.

<<3746>>
```

</details>

### Step 857: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1166, port 1166.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 858: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo injures the green bat.
Brawlo hits the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You block the green bat's attack with your shield.
You injure the green bat.
You hit the green bat.
The green bat has some small wounds and bruises.

<<3746>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has some small wounds and bruises.

<<3652>>
```

</details>

### Step 859: `Harnessimp: rngstat`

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

### Step 860: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The green bat's bite misses Brawlo.
Brawlo devastates the green bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
The green bat's bite misses you.
You devastate the green bat!
The green bat has some small wounds and bruises.

<<3652>>
```

</details>

### Step 861: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1258, port 1258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 862: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
The green bat's bite scratches Brawlo.
Brawlo devastates the green bat!
Brawlo injures the green bat.
Brawlo shivers and suffers.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat's bite scratches you.
You dodge the green bat's attack.
You devastate the green bat!
You injure the green bat.
You feel less cold.
You shiver and suffer.
The green bat has some small wounds and bruises.

<<3555>>
```

</details>

### Step 863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1341, port 1341.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 864: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo hits the green bat.
Brawlo injures the green bat.

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas <<< ERADICATES >>> Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You hit the green bat.
You injure the green bat.
The green bat has some small wounds and bruises.

<<3555>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas <<< ERADICATES >>> you!
The green bat has some small wounds and bruises.

<<3418>>
```

</details>

### Step 865: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1412, port 1412.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 866: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Brawlo mauls the green bat.
Brawlo MUTILATES the green bat!
Brawlo decimates the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (14 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You maul the green bat.
You MUTILATE the green bat!
You decimate the green bat!
The green bat has some small wounds and bruises.

<<3418>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has some small wounds and bruises.

<<3326>>
```

</details>

### Step 867: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1499, port 1499.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 868: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The green bat's bite grazes Brawlo.
Brawlo wounds the green bat.
Brawlo hits the green bat.
Brawlo mauls the green bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The green bat's bite grazes you.
You dodge the green bat's attack.
You wound the green bat.
You hit the green bat.
You maul the green bat.
The green bat has some small wounds and bruises.

<<3319>>
```

</details>

### Step 869: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1544, port 1544.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 870: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!
The green bat's bite misses Brawlo.
Brawlo maims the green bat!
Brawlo decimates the green bat!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat's bite misses you.
You dodge the green bat's attack.
You maim the green bat!
You decimate the green bat!
The green bat has some small wounds and bruises.

<<3227>>
```

</details>

### Step 871: `Harnessimp: rngstat`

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

### Step 872: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Brawlo injures the green bat.
Brawlo decimates the green bat!

<<20>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the green bat's attack.
You dodge the green bat's attack.
You injure the green bat.
You decimate the green bat!
The green bat has some small wounds and bruises.

<<3227>>
The green bat breathes out a cloud of poisonous gas!
The green bat's blast of gas === OBLITERATES === you!
The green bat has some small wounds and bruises.

<<3136>>
```

</details>

### Step 873: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1690, port 1690.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 874: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 875: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1690, port 1690.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 876: `Harnessimp: transfer Brawlo`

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
A green bat flies from wall to wall leaving an awful smell.
Harnessimp the Swordpupil is here.

<<3136>>
```

</details>

### Step 877: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 878: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 879: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 880: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 881: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 882: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 31  Full: 14  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 883: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1722, port 1722.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 884: `Harnessimp: rngseed 142014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 885: `Harnessimp: load mob 4153`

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

Harnessimp has created the white bat!

<<5000>>
```

</details>

### Step 886: `Harnessimp: string char white name foe white`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 887: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 888: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 889: `Harnessimp: force foe kill Brawlo`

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

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
The white bat is in excellent condition.

<<5000>>
```

</details>

### Step 890: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the white bat's attack with your shield.
You dodge the white bat's attack.
You hit the white bat.
The white bat has a few scratches.

<<5000>>
```

</details>

### Step 891: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 75, port 75.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 892: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You hit the white bat.
The white bat has a few scratches.

<<5000>>
```

</details>

### Step 893: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 96, port 96.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 894: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the white bat.
Brawlo injures the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You injure the white bat.
You injure the white bat.
The white bat has a few scratches.

<<5000>>
```

</details>

### Step 895: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 158, port 158.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 896: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the white bat.
Brawlo decimates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the white bat's attack with your shield.
You dodge the white bat's attack.
You miss the white bat.
You decimate the white bat!
The white bat has a few scratches.

<<5000>>
```

</details>

### Step 897: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 210, port 210.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 898: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The white bat breathes out a freezing cone of frost!
The white bat's blast of frost >>> ANNIHILATES <<< Brawlo!
The white bat's freezing bite misses Brawlo.
Brawlo wounds the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The white bat breathes a freezing cone of frost over you!
The white bat's blast of frost >>> ANNIHILATES <<< you!
The white bat's freezing bite misses you.
You dodge the white bat's attack.
You wound the white bat.
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 899: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 272, port 272.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 900: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You injure the white bat.
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 293, port 293.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 902: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits the white bat.
Brawlo devastates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You hit the white bat.
You devastate the white bat!
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 903: `Harnessimp: rngstat`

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

### Step 904: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the white bat.
Brawlo mauls the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You graze the white bat.
You maul the white bat.
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 905: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 415, port 415.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 906: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo grazes the white bat.
Brawlo misses the white bat.
Brawlo mauls the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You graze the white bat.
You miss the white bat.
You maul the white bat.
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 907: `Harnessimp: rngstat`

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

### Step 908: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo MUTILATES the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You MUTILATE the white bat!
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 909: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 497, port 497.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 910: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the white bat.
Brawlo grazes the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You graze the white bat.
You graze the white bat.
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 911: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 555, port 555.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 912: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo maims the white bat!
Brawlo decimates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the white bat's attack with your shield.
You dodge the white bat's attack.
You maim the white bat!
You decimate the white bat!
The white bat has a few scratches.

<<4881>>
```

</details>

### Step 913: `Harnessimp: rngstat`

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

### Step 914: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the white bat.
Brawlo misses the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You wound the white bat.
You miss the white bat.
The white bat has a few scratches.

<<4888>>
```

</details>

### Step 915: `Harnessimp: rngstat`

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

### Step 916: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses Brawlo.
Brawlo decimates the white bat!
Brawlo grazes the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses you.
You dodge the white bat's attack.
You decimate the white bat!
You graze the white bat.
The white bat has a few scratches.

<<4888>>
```

</details>

### Step 917: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 700, port 700.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 918: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo devastates the white bat!
Brawlo injures the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You block the white bat's attack with your shield.
You devastate the white bat!
You injure the white bat.
The white bat has a few scratches.

<<4888>>
```

</details>

### Step 919: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 760, port 760.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 920: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses Brawlo.
Brawlo hits the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
The white bat's freezing bite misses you.
You hit the white bat.
The white bat has a few scratches.

<<4888>>
```

</details>

### Step 921: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 811, port 811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 922: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The white bat breathes out a freezing cone of frost!
The white bat's blast of frost >>> ANNIHILATES <<< Brawlo!
Brawlo grazes the white bat.
Brawlo decimates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The white bat breathes a freezing cone of frost over you!
The white bat's blast of frost >>> ANNIHILATES <<< you!
You dodge the white bat's attack.
You dodge the white bat's attack.
You graze the white bat.
You decimate the white bat!
The white bat has a few scratches.

<<4769>>
```

</details>

### Step 923: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 877, port 877.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 924: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You dodge the white bat's attack.
You hit the white bat.
The white bat has a few scratches.

<<4769>>
```

</details>

### Step 925: `Harnessimp: rngstat`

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

### Step 926: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite grazes Brawlo.
Brawlo maims the white bat!
Brawlo devastates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite grazes you.
You dodge the white bat's attack.
You maim the white bat!
You devastate the white bat!
The white bat has a few scratches.

<<4762>>
```

</details>

### Step 927: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 963, port 963.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 928: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite hits Brawlo.
Brawlo devastates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
The white bat's freezing bite hits you.
You devastate the white bat!
The white bat has a few scratches.

<<4753>>
```

</details>

### Step 929: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1016, port 1016.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 930: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite scratches Brawlo.
Brawlo mauls the white bat.
Brawlo devastates the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite scratches you.
You dodge the white bat's attack.
You maul the white bat.
You devastate the white bat!
The white bat has some small wounds and bruises.

<<4752>>
```

</details>

### Step 931: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1085, port 1085.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 932: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses Brawlo.
Brawlo maims the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The white bat's freezing bite misses you.
You dodge the white bat's attack.
You maim the white bat!
The white bat has some small wounds and bruises.

<<4752>>
```

</details>

### Step 933: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1104, port 1104.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 934: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo devastates the white bat!
Brawlo hits the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You block the white bat's attack with your shield.
You devastate the white bat!
You hit the white bat.
The white bat has some small wounds and bruises.

<<4752>>
```

</details>

### Step 935: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1165, port 1165.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 936: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo decimates the white bat!
Brawlo maims the white bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the white bat's attack.
You block the white bat's attack with your shield.
You decimate the white bat!
You maim the white bat!
The white bat has some small wounds and bruises.

<<4752>>
```

</details>

### Step 937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1224, port 1224.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 938: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The white bat breathes out a freezing cone of frost!
The white bat's blast of frost <<< ERADICATES >>> Brawlo!
Brawlo mauls the white bat.
Brawlo grazes the white bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The white bat breathes a freezing cone of frost over you!
The white bat's blast of frost <<< ERADICATES >>> you!
You dodge the white bat's attack.
You dodge the white bat's attack.
You maul the white bat.
You graze the white bat.
The white bat has some small wounds and bruises.

<<4624>>
```

</details>

### Step 939: `Harnessimp: rngstat`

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

### Step 940: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 941: `Harnessimp: rngstat`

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

### Step 942: `Harnessimp: transfer Brawlo`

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
A white bat rests on the ceiling.  You wonder where the cold is coming from.
Harnessimp the Swordpupil is here.

<<4624>>
```

</details>

### Step 943: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 944: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 945: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 946: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 947: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 948: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 48  Full: 12  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 949: `Harnessimp: rngstat`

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

### Step 950: `Harnessimp: rngseed 142015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 951: `Harnessimp: load mob 4154`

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

Harnessimp has created the black bat!

<<5000>>
```

</details>

### Step 952: `Harnessimp: string char black name foe black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 953: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 954: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 955: `Harnessimp: force foe kill Brawlo`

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

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
The black bat is in excellent condition.

<<5000>>
```

</details>

### Step 956: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo maims the black bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You maim the black bat!
The black bat has a few scratches.

<<5000>>
```

</details>

### Step 957: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 66, port 66.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 958: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You injure the black bat.
The black bat has a few scratches.

<<5000>>
```

</details>

### Step 959: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 114, port 114.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 960: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo misses the black bat.
Brawlo mauls the black bat.
Brawlo misses the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You miss the black bat.
You maul the black bat.
You miss the black bat.
The black bat has a few scratches.

<<5000>>
```

</details>

### Step 961: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 182, port 182.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 962: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches Brawlo.
Brawlo wounds the black bat.
Brawlo maims the black bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches you.
You dodge the black bat's attack.
You wound the black bat.
You maim the black bat!
The black bat has a few scratches.

<<4996>>
```

</details>

### Step 963: `Harnessimp: rngstat`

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

### Step 964: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo decimates the black bat!
Brawlo devastates the black bat!
Brawlo mauls the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You decimate the black bat!
You devastate the black bat!
You maul the black bat.
The black bat has a few scratches.

<<4996>>
```

</details>

### Step 965: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 284, port 284.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 966: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The black bat spits acid at Brawlo.
The black bat's blast of acid does UNSPEAKABLE things to Brawlo!

<<20>>
The black bat's acidic bite grazes Brawlo.
Brawlo decimates the black bat!
Brawlo hits the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The black bat spits a stream of corrosive acid at you.
The black bat's blast of acid does UNSPEAKABLE things to you!
The black bat has a few scratches.

<<4829>>
You dodge the black bat's attack.
The black bat's acidic bite grazes you.
You decimate the black bat!
You hit the black bat.
The black bat has a few scratches.

<<4821>>
```

</details>

### Step 967: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 362, port 362.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 968: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite grazes Brawlo.
Brawlo wounds the black bat.
Brawlo mauls the black bat.
Brawlo decimates the black bat!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
The black bat's acidic bite grazes you.
You wound the black bat.
You maul the black bat.
You decimate the black bat!
The black bat has a few scratches.

<<4820>>
```

</details>

### Step 969: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 432, port 432.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 970: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.
Brawlo hits the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You block the black bat's attack with your shield.
You maul the black bat.
You hit the black bat.
The black bat has a few scratches.

<<4820>>
```

</details>

### Step 971: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 490, port 490.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 972: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the black bat.
Brawlo mauls the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
You dodge the black bat's attack.
You wound the black bat.
You maul the black bat.
The black bat has a few scratches.

<<4820>>
```

</details>

### Step 973: `Harnessimp: rngstat`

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

### Step 974: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches Brawlo.
Brawlo hits the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite scratches you.
You dodge the black bat's attack.
You hit the black bat.
The black bat has a few scratches.

<<4817>>
```

</details>

### Step 975: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 581, port 581.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 976: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You maul the black bat.
The black bat has a few scratches.

<<4817>>
```

</details>

### Step 977: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 632, port 632.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 978: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo decimates the black bat!
Brawlo wounds the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You decimate the black bat!
You wound the black bat.
The black bat has a few scratches.

<<4817>>
```

</details>

### Step 979: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 690, port 690.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 980: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.
Brawlo maims the black bat!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You maul the black bat.
You maim the black bat!
The black bat has a few scratches.

<<4817>>
```

</details>

### Step 981: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 720, port 720.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 982: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You graze the black bat.
The black bat has a few scratches.

<<4817>>
```

</details>

### Step 983: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 777, port 777.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 984: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat spits acid at Brawlo.
The black bat's blast of acid >>> ANNIHILATES <<< Brawlo!
Brawlo hits the black bat.
Brawlo wounds the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The black bat spits a stream of corrosive acid at you.
The black bat's blast of acid >>> ANNIHILATES <<< you!
You dodge the black bat's attack.
You dodge the black bat's attack.
You hit the black bat.
You wound the black bat.
The black bat has a few scratches.

<<4694>>
```

</details>

### Step 985: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 854, port 854.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 986: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the black bat.
Brawlo hits the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You miss the black bat.
You hit the black bat.
The black bat has a few scratches.

<<4694>>
```

</details>

### Step 987: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 911, port 911.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 988: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
You dodge the black bat's attack.
You maul the black bat.
The black bat has a few scratches.

<<4694>>
```

</details>

### Step 989: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 933, port 933.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 990: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The black bat spits acid at Brawlo.
The black bat's blast of acid <<< ERADICATES >>> Brawlo!

<<20>>
Brawlo mauls the black bat.
Brawlo injures the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

The black bat spits a stream of corrosive acid at you.
The black bat's blast of acid <<< ERADICATES >>> you!
The black bat has a few scratches.

<<4546>>
You dodge the black bat's attack.
You dodge the black bat's attack.
You maul the black bat.
You injure the black bat.
The black bat has some small wounds and bruises.

<<4546>>
```

</details>

### Step 991: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1009, port 1009.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 992: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the black bat.
Brawlo injures the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You wound the black bat.
You injure the black bat.
The black bat has some small wounds and bruises.

<<4546>>
```

</details>

### Step 993: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1072, port 1072.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 994: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo misses the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the black bat's attack with your shield.
You dodge the black bat's attack.
You miss the black bat.
The black bat has some small wounds and bruises.

<<4546>>
```

</details>

### Step 995: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1123, port 1123.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 996: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the black bat.
Brawlo wounds the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You injure the black bat.
You wound the black bat.
The black bat has some small wounds and bruises.

<<4546>>
```

</details>

### Step 997: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1158, port 1158.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 998: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite grazes Brawlo.
Brawlo devastates the black bat!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite grazes you.
You block the black bat's attack with your shield.
You devastate the black bat!
The black bat has some small wounds and bruises.

<<4539>>
```

</details>

### Step 999: `Harnessimp: rngstat`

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

### Step 1000: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.
Brawlo wounds the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You maul the black bat.
You wound the black bat.
The black bat has some small wounds and bruises.

<<4539>>
```

</details>

### Step 1001: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1265, port 1265.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1002: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The black bat's acidic bite grazes Brawlo.
Brawlo mauls the black bat.
Brawlo mauls the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
The black bat's acidic bite grazes you.
You maul the black bat.
You maul the black bat.
The black bat has some small wounds and bruises.

<<4532>>
```

</details>

### Step 1003: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1318, port 1318.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1004: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the black bat.
Brawlo misses the black bat.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the black bat's attack.
You dodge the black bat's attack.
You maul the black bat.
You miss the black bat.
The black bat has some small wounds and bruises.

<<4532>>
```

</details>

### Step 1005: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1342, port 1342.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1006: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1007: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1366, port 1366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1008: `Harnessimp: transfer Brawlo`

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
A black bat flies from wall to wall leaving something hissing behind.
Harnessimp the Swordpupil is here.

<<4532>>
```

</details>

### Step 1009: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1010: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1011: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1012: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1013: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1014: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 43  Hunger: 47  Full: 10  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1015: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1366, port 1366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1016: `Harnessimp: rngseed 142016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1017: `Harnessimp: load mob 7043`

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

Harnessimp has created the scaled basilisk!

<<5000>>
```

</details>

### Step 1018: `Harnessimp: string char basilisk name foe basilisk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1019: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1020: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1021: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
The scaled basilisk is in excellent condition.

<<5000>>
```

</details>

### Step 1022: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the scaled basilisk.
Brawlo injures the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the scaled basilisk's attack with your shield.
You maul the scaled basilisk.
You injure the scaled basilisk.
The scaled basilisk has a few scratches.

<<5000>>
```

</details>

### Step 1023: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 91, port 91.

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

Brawlo decimates the scaled basilisk!
Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You decimate the scaled basilisk!
You decimate the scaled basilisk!
The scaled basilisk has a few scratches.

<<5000>>
```

</details>

### Step 1025: `Harnessimp: rngstat`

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

### Step 1026: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The scaled basilisk's trip misses Brawlo.
Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the scaled basilisk's attack with your shield.
The scaled basilisk's trip misses you.
You decimate the scaled basilisk!
The scaled basilisk has a few scratches.

<<5000>>
```

</details>

### Step 1027: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 205, port 205.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound hits Brawlo.
Brawlo injures the scaled basilisk.
Brawlo mauls the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound hits you.
You injure the scaled basilisk.
You maul the scaled basilisk.
The scaled basilisk has a few scratches.

<<4988>>
```

</details>

### Step 1029: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 230, port 230.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes out a freezing cone of frost!
The scaled basilisk's blast of frost does UNSPEAKABLE things to Brawlo!
Brawlo hits the scaled basilisk.
Brawlo maims the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes a freezing cone of frost over you!
The scaled basilisk's blast of frost does UNSPEAKABLE things to you!
You dodge the scaled basilisk's attack.
You hit the scaled basilisk.
You maim the scaled basilisk!
The scaled basilisk has a few scratches.

<<4829>>
```

</details>

### Step 1031: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 311, port 311.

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

Same on both (7 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound hits Brawlo.
The scaled basilisk's trip misses Brawlo.
Brawlo mauls the scaled basilisk.
Brawlo injures the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound hits you.
The scaled basilisk's trip misses you.
You maul the scaled basilisk.
You injure the scaled basilisk.
The scaled basilisk has a few scratches.

<<4820>>
```

</details>

### Step 1033: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 370, port 370.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1034: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You injure the scaled basilisk.
The scaled basilisk has a few scratches.

<<4820>>
```

</details>

### Step 1035: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 418, port 418.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1036: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo maims the scaled basilisk!
Brawlo MUTILATES the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the scaled basilisk's attack with your shield.
You maim the scaled basilisk!
You MUTILATE the scaled basilisk!
The scaled basilisk has a few scratches.

<<4820>>
```

</details>

### Step 1037: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 452, port 452.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1038: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes a bolt of lightning at Brawlo.
The scaled basilisk's blast of lightning does UNSPEAKABLE things to Brawlo!
The scaled basilisk's trip misses Brawlo.
Brawlo devastates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The scaled basilisk breathes a bolt of lightning at you!
Your muscles stop responding.
The scaled basilisk's blast of lightning does UNSPEAKABLE things to you!
You dodge the scaled basilisk's attack.
The scaled basilisk's trip misses you.
You devastate the scaled basilisk!
The scaled basilisk has a few scratches.

<<4635>>
```

</details>

### Step 1039: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 530, port 530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1040: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You wound the scaled basilisk.
The scaled basilisk has a few scratches.

<<4635>>
```

</details>

### Step 1041: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 577, port 577.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1042: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound injures Brawlo.
Brawlo wounds the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The scaled basilisk's pound injures you.
You wound the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1043: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 625, port 625.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1044: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the scaled basilisk's attack with your shield.
You maul the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1045: `Harnessimp: rngstat`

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

### Step 1046: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You maul the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1047: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 699, port 699.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1048: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the scaled basilisk.
Brawlo mauls the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You miss the scaled basilisk.
You maul the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1049: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 754, port 754.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1050: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You injure the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1051: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 805, port 805.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1052: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits the scaled basilisk.
Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You hit the scaled basilisk.
You decimate the scaled basilisk!
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1053: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 835, port 835.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1054: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo misses the scaled basilisk.
Brawlo wounds the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You miss the scaled basilisk.
You wound the scaled basilisk.
The scaled basilisk has a few scratches.

<<4622>>
```

</details>

### Step 1055: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 887, port 887.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1056: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

Brawlo devastates the scaled basilisk!
Brawlo mauls the scaled basilisk.
Brawlo maims the scaled basilisk!

<<20>>
The scaled basilisk breathes out a freezing cone of frost!
The scaled basilisk's blast of frost <<< ERADICATES >>> Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (13 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You devastate the scaled basilisk!
You maul the scaled basilisk.
You maim the scaled basilisk!
The scaled basilisk has some small wounds and bruises.

<<4622>>
The scaled basilisk breathes a freezing cone of frost over you!
The scaled basilisk's blast of frost <<< ERADICATES >>> you!
The scaled basilisk has some small wounds and bruises.

<<4484>>
```

</details>

### Step 1057: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 966, port 966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1058: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo devastates the scaled basilisk!
Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You devastate the scaled basilisk!
You decimate the scaled basilisk!
The scaled basilisk has some small wounds and bruises.

<<4484>>
```

</details>

### Step 1059: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1024, port 1024.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1060: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You decimate the scaled basilisk!
The scaled basilisk has some small wounds and bruises.

<<4484>>
```

</details>

### Step 1061: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1052, port 1052.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1062: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The scaled basilisk's trip misses Brawlo.
Brawlo wounds the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
The scaled basilisk's trip misses you.
You wound the scaled basilisk.
The scaled basilisk has some small wounds and bruises.

<<4489>>
```

</details>

### Step 1063: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1114, port 1114.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1064: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the scaled basilisk.
Brawlo hits the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You injure the scaled basilisk.
You hit the scaled basilisk.
The scaled basilisk has some small wounds and bruises.

<<4489>>
```

</details>

### Step 1065: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1167, port 1167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1066: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo mauls the scaled basilisk.

<<20>>
The scaled basilisk breathes out a cloud of poisonous gas!
The scaled basilisk's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You block the scaled basilisk's attack with your shield.
You maul the scaled basilisk.
The scaled basilisk has some small wounds and bruises.

<<4489>>
The scaled basilisk breathes out a cloud of poisonous gas!
The scaled basilisk's blast of gas === OBLITERATES === you!
The scaled basilisk has some small wounds and bruises.

<<4396>>
```

</details>

### Step 1067: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1239, port 1239.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1068: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the scaled basilisk.
Brawlo hits the scaled basilisk.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You maul the scaled basilisk.
You hit the scaled basilisk.
The scaled basilisk has some small wounds and bruises.

<<4396>>
```

</details>

### Step 1069: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1267, port 1267.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1070: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo hits the scaled basilisk.
Brawlo decimates the scaled basilisk!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the scaled basilisk's attack.
You hit the scaled basilisk.
You decimate the scaled basilisk!
The scaled basilisk has some small wounds and bruises.

<<4396>>
```

</details>

### Step 1071: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1323, port 1323.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1072: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1073: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1323, port 1323.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1074: `Harnessimp: transfer Brawlo`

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
The scaled basilisk crawls towards you slowly.
Harnessimp the Swordpupil is here.

<<4396>>
```

</details>

### Step 1075: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1076: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1077: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1078: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1079: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1080: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 47  Full: 6  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1081: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1351, port 1351.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1082: `Brawlo: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are not affected by any spells.

<<5000>>
```

</details>

### Step 1083: `Harnessimp: rngseed 142017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1084: `Harnessimp: load mob 9235`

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

Harnessimp has created a baby rainbow dragon!

<<5000>>
```

</details>

### Step 1085: `Harnessimp: string char rainbow name foe rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1086: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1087: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1088: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
A baby rainbow dragon is in excellent condition.

<<5000>>
```

</details>

### Step 1089: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits Brawlo.
A baby rainbow dragon's trip misses Brawlo.
Brawlo injures a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
A baby rainbow dragon's trip misses you.
You injure a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4989>>
```

</details>

### Step 1090: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 84, port 84.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1091: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === Brawlo!
Brawlo injures a baby rainbow dragon.
Brawlo injures a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === you!
You dodge a baby rainbow dragon's attack.
You injure a baby rainbow dragon.
You injure a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4890>>
```

</details>

### Step 1092: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 161, port 161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1093: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's trip misses Brawlo.
Brawlo wounds a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
A baby rainbow dragon's trip misses you.
You wound a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4890>>
```

</details>

### Step 1094: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 187, port 187.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === you!
A baby rainbow dragon has a few scratches.

<<4791>>
```

</details>

### Step 1095: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block a baby rainbow dragon's attack with your shield.
You maul a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4791>>
```

</details>

### Step 1096: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 261, port 261.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1097: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits Brawlo.
Brawlo misses a baby rainbow dragon.
Brawlo hits a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
You miss a baby rainbow dragon.
You hit a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4780>>
```

</details>

### Step 1098: `Harnessimp: rngstat`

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

### Step 1099: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound injures Brawlo.
Brawlo hits a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound injures you.
You hit a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4766>>
```

</details>

### Step 1100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 372, port 372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1101: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits Brawlo.
Brawlo injures a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
You injure a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4754>>
```

</details>

### Step 1102: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 391, port 391.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1103: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo devastates a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You devastate a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4754>>
```

</details>

### Step 1104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 441, port 441.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1105: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You wound a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4754>>
```

</details>

### Step 1106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 488, port 488.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1107: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You maul a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4754>>
```

</details>

### Step 1108: `Harnessimp: rngstat`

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

### Step 1109: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You wound a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4754>>
```

</details>

### Step 1110: `Harnessimp: rngstat`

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

### Step 1111: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits Brawlo.
Brawlo injures a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound hits you.
You injure a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4742>>
```

</details>

### Step 1112: `Harnessimp: rngstat`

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

### Step 1113: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's trip misses Brawlo.
Brawlo decimates a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block a baby rainbow dragon's attack with your shield.
A baby rainbow dragon's trip misses you.
You decimate a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4742>>
```

</details>

### Step 1114: `Harnessimp: rngstat`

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

### Step 1115: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes a bolt of lightning at Brawlo.
A baby rainbow dragon's blast of lightning does UNSPEAKABLE things to Brawlo!
Brawlo mauls a baby rainbow dragon.
Brawlo decimates a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes a bolt of lightning at you!
A baby rainbow dragon's blast of lightning does UNSPEAKABLE things to you!
You dodge a baby rainbow dragon's attack.
You maul a baby rainbow dragon.
You decimate a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 775, port 775.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1117: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You maul a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 795, port 795.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1119: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo grazes a baby rainbow dragon.
Brawlo decimates a baby rainbow dragon!
Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You graze a baby rainbow dragon.
You decimate a baby rainbow dragon!
You maul a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 867, port 867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1121: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You hit a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 913, port 913.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1123: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures a baby rainbow dragon.
Brawlo maims a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You injure a baby rainbow dragon.
You maim a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1124: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 970, port 970.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1125: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo devastates a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You devastate a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1126: `Harnessimp: rngstat`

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

### Step 1127: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You injure a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4589>>
```

</details>

### Step 1128: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1036, port 1036.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1129: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes a bolt of lightning at Brawlo.
A baby rainbow dragon's blast of lightning <<< ERADICATES >>> Brawlo!

<<20>>
A baby rainbow dragon's pound grazes Brawlo.
Brawlo hits a baby rainbow dragon.
Brawlo wounds a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes a bolt of lightning at you!
A baby rainbow dragon's blast of lightning <<< ERADICATES >>> you!
A baby rainbow dragon has a few scratches.

<<4457>>
A baby rainbow dragon's pound grazes you.
You hit a baby rainbow dragon.
You wound a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4450>>
```

</details>

### Step 1130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1139, port 1139.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1131: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === Brawlo!
Brawlo decimates a baby rainbow dragon!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon breathes out a cloud of poisonous gas!
A baby rainbow dragon's blast of gas === OBLITERATES === you!
You dodge a baby rainbow dragon's attack.
You decimate a baby rainbow dragon!
A baby rainbow dragon has a few scratches.

<<4355>>
```

</details>

### Step 1132: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1211, port 1211.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1133: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound misses Brawlo.
Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

A baby rainbow dragon's pound misses you.
You maul a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4355>>
```

</details>

### Step 1134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1229, port 1229.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1135: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo decimates a baby rainbow dragon!
Brawlo wounds a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block a baby rainbow dragon's attack with your shield.
You decimate a baby rainbow dragon!
You wound a baby rainbow dragon.
A baby rainbow dragon has a few scratches.

<<4355>>
```

</details>

### Step 1136: `Harnessimp: rngstat`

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

### Step 1137: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo devastates a baby rainbow dragon!
Brawlo decimates a baby rainbow dragon!
Brawlo mauls a baby rainbow dragon.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge a baby rainbow dragon's attack.
You devastate a baby rainbow dragon!
You decimate a baby rainbow dragon!
You maul a baby rainbow dragon.
A baby rainbow dragon has some small wounds and bruises.

<<4355>>
```

</details>

### Step 1138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1355, port 1355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1139: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1355, port 1355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1141: `Harnessimp: transfer Brawlo`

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
A baby rainbow dragon plays among the elements here.
Harnessimp the Swordpupil is here.

<<4355>>
```

</details>

### Step 1142: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1143: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1144: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1145: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1146: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1147: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 40  Hunger: 46  Full: 4  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1148: `Harnessimp: rngstat`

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

### Step 1149: `Harnessimp: rngseed 142018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1150: `Harnessimp: load mob 7006`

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

Harnessimp has created the slithering snake!

<<5000>>
```

</details>

### Step 1151: `Harnessimp: string char snake name foe snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1152: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1153: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1154: `Harnessimp: force foe kill Brawlo`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
The slithering snake is in excellent condition.

<<5000>>
```

</details>

### Step 1155: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo grazes the slithering snake.
Brawlo injures the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You graze the slithering snake.
You injure the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1156: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 74, port 74.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1157: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You injure the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The slithering snake bites Brawlo!
Brawlo turns slightly green, but it passes.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake bites you!
You feel momentarily ill, but it passes.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1159: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the slithering snake.
Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You maul the slithering snake.
You hit the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1160: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 161, port 161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1161: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo mauls the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You maul the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1162: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 209, port 209.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1163: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.
Brawlo injures the slithering snake.
Brawlo maims the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You injure the slithering snake.
You injure the slithering snake.
You maim the slithering snake!
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1164: `Harnessimp: rngstat`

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

### Step 1165: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo misses the slithering snake.
Brawlo devastates the slithering snake!
Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You miss the slithering snake.
You devastate the slithering snake!
You hit the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1166: `Harnessimp: rngstat`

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

### Step 1167: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.
Brawlo maims the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You block the slithering snake's attack with your shield.
You injure the slithering snake.
You maim the slithering snake!
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1168: `Harnessimp: rngstat`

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

### Step 1169: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.
Brawlo decimates the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You injure the slithering snake.
You decimate the slithering snake!
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1170: `Harnessimp: rngstat`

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

### Step 1171: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.
Brawlo maims the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You injure the slithering snake.
You maim the slithering snake!
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 484, port 484.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1173: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You hit the slithering snake.
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1174: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 501, port 501.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1175: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake's trip misses Brawlo.
Brawlo devastates the slithering snake!
Brawlo decimates the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
The slithering snake's trip misses you.
You devastate the slithering snake!
You decimate the slithering snake!
The slithering snake has a few scratches.

<<5000>>
```

</details>

### Step 1176: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 547, port 547.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1177: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The slithering snake's pierce scratches Brawlo.
Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake's pierce scratches you.
You hit the slithering snake.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 595, port 595.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1179: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You wound the slithering snake.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1180: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 644, port 644.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1181: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo injures the slithering snake.
Brawlo injures the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You injure the slithering snake.
You injure the slithering snake.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 673, port 673.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The slithering snake bites Brawlo!
Brawlo turns slightly green, but it passes.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake bites you!
You feel momentarily ill, but it passes.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1183: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo decimates the slithering snake!
Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You decimate the slithering snake!
You hit the slithering snake.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1184: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 730, port 730.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1185: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo maims the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You maim the slithering snake!
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 776, port 776.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1187: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo devastates the slithering snake!

<<20>>
The slithering snake bites Brawlo!
Brawlo turns slightly green, but it passes.

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You block the slithering snake's attack with your shield.
You devastate the slithering snake!
The slithering snake has a few scratches.

<<4999>>
The slithering snake bites you!
You feel momentarily ill, but it passes.
The slithering snake has a few scratches.

<<4999>>
```

</details>

### Step 1188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 834, port 834.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo mauls the slithering snake.
Brawlo injures the slithering snake.
Brawlo injures the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You maul the slithering snake.
You injure the slithering snake.
You injure the slithering snake.
The slithering snake has some small wounds and bruises.

<<4999>>
```

</details>

### Step 1190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 863, port 863.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1191: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake's pierce scratches Brawlo.
Brawlo maims the slithering snake!
Brawlo wounds the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The slithering snake's pierce scratches you.
You maim the slithering snake!
You wound the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1192: `Harnessimp: rngstat`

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

### Step 1193: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the slithering snake.
Brawlo injures the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You wound the slithering snake.
You injure the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 977, port 977.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1195: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo devastates the slithering snake!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You devastate the slithering snake!
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1196: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1024, port 1024.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1197: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You graze the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1198: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1045, port 1045.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The slithering snake bites Brawlo!
Brawlo turns slightly green, but it passes.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake bites you!
You feel momentarily ill, but it passes.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1199: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the slithering snake.
Brawlo hits the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You wound the slithering snake.
You hit the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1200: `Harnessimp: rngstat`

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

### Step 1201: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
You wound the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1153, port 1153.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1203: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The slithering snake's trip misses Brawlo.
Brawlo decimates the slithering snake!
Brawlo wounds the slithering snake.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the slithering snake's attack.
The slithering snake's trip misses you.
You decimate the slithering snake!
You wound the slithering snake.
The slithering snake has some small wounds and bruises.

<<4997>>
```

</details>

### Step 1204: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1206, port 1206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1205: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1206, port 1206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1207: `Harnessimp: transfer Brawlo`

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
The snake slithers towards you.
Harnessimp the Swordpupil is here.

<<4997>>
```

</details>

### Step 1208: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1209: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1210: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1211: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1212: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1213: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 39  Hunger: 45  Full: 2  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1206, port 1206.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1215: `Harnessimp: rngseed 142019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1216: `Harnessimp: load mob 3024`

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

Harnessimp has created someone!

<<5000>>
```

</details>

### Step 1217: `Harnessimp: string char sorcerer name foe sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1218: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1219: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1220: `Harnessimp: force foe kill Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The sorcerer fades into existence.
Ok.
The sorcerer's magic MUTILATES Brawlo!
Brawlo wounds the sorcerer.
Brawlo misses the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The sorcerer fades into existence.
You block the sorcerer's attack with your shield.
The sorcerer's magic MUTILATES you!
You dodge the sorcerer's attack.
You wound the sorcerer.
You miss the sorcerer.
The sorcerer has a few scratches.

<<4963>>
```

</details>

### Step 1221: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1222: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 97, port 97.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the sorcerer.
Brawlo injures the sorcerer.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the sorcerer's attack.
You dodge the sorcerer's attack.
You miss the sorcerer.
You injure the sorcerer.
The sorcerer has a few scratches.

<<4971>>
```

</details>

### Step 1223: `Harnessimp: switch foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ok.
Brawlo has a few scratches.

<<5977>>
```

</details>

### Step 1224: `Harnessimp: cast teleport`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Wall Road [Room 3261]
Brawlo has a few scratches.

<<5977>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The sorcerer utters the words, 'hzrzsafh'.
The sorcerer vanishes!
The sorcerer has a few scratches.

<<4971>>
```

</details>

### Step 1225: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5977>>
```

</details>

### Step 1226: `Harnessimp: return`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You return to your original body. Type replay to see any missed tells.

<<20>>
```

</details>

### Step 1227: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1228: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1229: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1230: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 275, port 275.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1231: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 4971/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 44  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 1232: `Harnessimp: stat char foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: foe sorcerer
Vnum: 3024  Format: new  Race: elf  Group: 0  Sex: male  Room: 3261
Count: 2  Killed: 0
Str: 20(20)  Int: 20(20)  Wis: 18(18)  Dex: 19(19)  Con: 20(20)
Hp: 5977/6000  Mana: 465/500  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 800  Gold: 13  Silver: 1173  Exp: 0
Armor: pierce: -140  bash: -140  slash: -140  magic: -120
Hit: 8  Dam: 15  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 10d4  Message:  magic
Fighting: (none)
Carry number: 0  Carry weight: 12
Act: npc sentinel mage warrior no_purge
Comm: prompt combine
Offense: area attack disarm fade
Immune: summon charm
Resist: charm magic weapon
Vulnerable: iron
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sorcerer
Long  description: A sorcerer is guarding the entrance.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1233: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1234: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 275, port 275.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1235: `Harnessimp: transfer Brawlo`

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

<<4971>>
```

</details>

### Step 1236: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1237: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1238: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1239: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1240: `Harnessimp: purge foe`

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

Harnessimp purges the sorcerer.

<<5000>>
```

</details>

### Step 1241: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 44  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 300, port 300.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1243: `Harnessimp: flag char Brawlo plr killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1244: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 44  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon killer
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 1245: `Harnessimp: rngseed 142020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1246: `Harnessimp: load mob 3060`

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

<<5000>>
```

</details>

### Step 1247: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1248: `Harnessimp: load obj 3024`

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

<<5000>>
```

</details>

### Step 1249: `Harnessimp: give mace foe`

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

<<5000>>
```

</details>

### Step 1250: `Harnessimp: force foe wield mace`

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

<<5000>>
```

</details>

### Step 1251: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!!  BANZAI!!'

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard yells 'Brawlo is a KILLER!  PROTECT THE INNOCENT!!  BANZAI!!'
You dodge the cityguard's attack.
You dodge the cityguard's attack.
The cityguard is in excellent condition.

<<5000>>
```

</details>

### Step 1252: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 65, port 65.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's pound hits Brawlo.
Brawlo decimates the cityguard!
Brawlo wounds the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You decimate the cityguard!
You wound the cityguard.
The cityguard has some small wounds and bruises.

<<4989>>
```

</details>

### Step 1253: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1254: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 115, port 115.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo decimates the cityguard!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You decimate the cityguard!
The cityguard has quite a few wounds.

<<4989>>
```

</details>

### Step 1255: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo wounds the cityguard.
Brawlo devastates the cityguard!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You dodge the cityguard's attack.
You wound the cityguard.
You devastate the cityguard!
The cityguard has quite a few wounds.

<<4989>>
```

</details>

### Step 1257: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1258: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 200, port 200.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's pound hits Brawlo.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You hit the cityguard.
The cityguard has quite a few wounds.

<<4980>>
```

</details>

### Step 1259: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1260: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 257, port 257.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo hits the cityguard.
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You hit the cityguard.
You graze the cityguard.
The cityguard has some big nasty wounds and scratches.

<<4980>>
```

</details>

### Step 1261: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 321, port 321.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo injures the cityguard.
Brawlo hits the cityguard.
Brawlo hits the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You dodge the cityguard's attack.
You injure the cityguard.
You hit the cityguard.
You hit the cityguard.
The cityguard has some big nasty wounds and scratches.

<<4980>>
```

</details>

### Step 1263: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 358, port 358.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo wounds the cityguard.
Brawlo decimates the cityguard!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You wound the cityguard.
You decimate the cityguard!
The cityguard looks pretty hurt.

<<4980>>
```

</details>

### Step 1265: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 405, port 405.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo grazes the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You graze the cityguard.
The cityguard looks pretty hurt.

<<4980>>
```

</details>

### Step 1267: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 447, port 447.

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo maims the cityguard!
Brawlo mauls the cityguard.
The cityguard is DEAD!!
The cityguard's leg is sliced from her dead body.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You maim the cityguard!
You maul the cityguard.
The cityguard is DEAD!!
You receive 0 experience points.
The cityguard's leg is sliced from her dead body.

<<4980>>
```

</details>

### Step 1269: `Harnessimp: pardon Brawlo killer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Killer flag removed.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are no longer a KILLER.

<<4980>>
```

</details>

### Step 1270: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 479, port 479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1272: `Harnessimp: transfer Brawlo`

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

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of the cityguard is lying here.
     The sliced-off leg of the cityguard is lying here.
Harnessimp the Swordpupil is here.

<<4980>>
```

</details>

### Step 1273: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1274: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1275: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1276: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1277: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1278: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: -1  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 44  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 507, port 507.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1280: `Harnessimp: flag char Brawlo plr thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1281: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: -1  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 38  Hunger: 44  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon thief
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)

<<20>>
```

</details>

### Step 1282: `Harnessimp: rngseed 142021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1283: `Harnessimp: load mob 3011`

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

<<5000>>
```

</details>

### Step 1284: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1285: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
Hassan sends Brawlo sprawling with a powerful bash.
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (15 lines).

<details><summary>output</summary>

```text

Hassan yells 'Brawlo is a THIEF!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!'
You dodge Hassan's attack.
You dodge Hassan's attack.
You block Hassan's attack with your shield.
Hassan sends you sprawling with a powerful bash!
You dodge Hassan's attack.
You dodge Hassan's attack.
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
You miss Hassan.
Hassan is in excellent condition.

<<4887>>
```

</details>

### Step 1286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 103, port 103.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1287: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Brawlo wounds Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
You wound Hassan.
Hassan has a few scratches.

<<4791>>
```

</details>

### Step 1288: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 135, port 135.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1289: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
You dodge Hassan's attack.
Hassan's crush DISMEMBERS you!
Hassan parries your attack.
You miss Hassan.
Hassan has a few scratches.

<<4650>>
```

</details>

### Step 1290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 208, port 208.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1291: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hassan sends Brawlo sprawling with a powerful bash.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
You dodge Hassan's attack.
You dodge Hassan's attack.
Hassan sends you sprawling with a powerful bash!
Hassan parries your attack.
Hassan has a few scratches.

<<4641>>
```

</details>

### Step 1292: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 271, port 271.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1293: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan parries your attack.
Hassan has a few scratches.

<<4551>>
```

</details>

### Step 1294: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 342, port 342.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1295: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
You dodge Hassan's attack.
You miss Hassan.
Hassan has a few scratches.

<<4502>>
```

</details>

### Step 1296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 375, port 375.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1297: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
You dodge Hassan's attack.
Hassan's crush DISMEMBERS you!
You miss Hassan.
Hassan dodges your attack.
Hassan has a few scratches.

<<4454>>
```

</details>

### Step 1298: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 444, port 444.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1299: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Hassan sends Brawlo sprawling with a powerful bash.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block Hassan's attack with your shield.
You dodge Hassan's attack.
Hassan sends you sprawling with a powerful bash!
Hassan dodges your attack.
Hassan has a few scratches.

<<4448>>
```

</details>

### Step 1300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 499, port 499.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1301: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan parries your attack.
Hassan has a few scratches.

<<4350>>
```

</details>

### Step 1302: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 551, port 551.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1303: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan sends Brawlo sprawling with a powerful bash.
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan sends you sprawling with a powerful bash!
You miss Hassan.
Hassan has a few scratches.

<<4244>>
```

</details>

### Step 1304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 585, port 585.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1305: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo hits Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
You hit Hassan.
Hassan has a few scratches.

<<4146>>
```

</details>

### Step 1306: `Harnessimp: rngstat`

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

### Step 1307: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
You miss Hassan.
Hassan has a few scratches.

<<4000>>
```

</details>

### Step 1308: `Harnessimp: rngstat`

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

### Step 1309: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Brawlo hits Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
You dodge Hassan's attack.
Hassan's crush DISMEMBERS you!
You dodge Hassan's attack.
You hit Hassan.
Hassan has a few scratches.

<<3904>>
```

</details>

### Step 1310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 789, port 789.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1311: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's kick MUTILATES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
Hassan's kick MUTILATES you!
Hassan parries your attack.
Hassan dodges your attack.
Hassan has a few scratches.

<<3670>>
```

</details>

### Step 1312: `Harnessimp: rngstat`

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

### Step 1313: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
You dodge Hassan's attack.
Hassan parries your attack.
Hassan has a few scratches.

<<3575>>
```

</details>

### Step 1314: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 913, port 913.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1315: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Brawlo injures Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
You dodge Hassan's attack.
You injure Hassan.
Hassan parries your attack.
Hassan has a few scratches.

<<3525>>
```

</details>

### Step 1316: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 974, port 974.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1317: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's crush DISMEMBERS Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's crush DISMEMBERS you!
You block Hassan's attack with your shield.
Hassan parries your attack.
Hassan parries your attack.
Hassan has a few scratches.

<<3382>>
```

</details>

### Step 1318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1056, port 1056.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1319: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip scratches Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan trips you and you go down!
Hassan's trip scratches you.
Hassan dodges your attack.
Hassan has a few scratches.

<<3281>>
```

</details>

### Step 1320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1086, port 1086.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1321: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Hassan's crush DISMEMBERS Brawlo!
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
Hassan's crush DISMEMBERS you!
You miss Hassan.
Hassan has a few scratches.

<<3137>>
```

</details>

### Step 1322: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1147, port 1147.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1323: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan's kick mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan's kick mauls you.
Hassan dodges your attack.
Hassan has a few scratches.

<<3017>>
```

</details>

### Step 1324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1212, port 1212.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1325: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS Brawlo!
Hassan's crush MASSACRES Brawlo!
Hassan gets a wild look in his eyes.
Brawlo misses Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Hassan's crush DISMEMBERS you!
Hassan's crush MASSACRES you!
Hassan gets a wild look in his eyes.
You miss Hassan.
Hassan is in excellent condition.

<<2919>>
```

</details>

### Step 1326: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1271, port 1271.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1327: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MANGLES Brawlo!
Brawlo mauls Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES you!
Hassan's crush MANGLES you!
You dodge Hassan's attack.
You maul Hassan.
Hassan dodges your attack.
Hassan has a few scratches.

<<2814>>
```

</details>

### Step 1328: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1313, port 1313.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1329: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo grazes Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
You dodge Hassan's attack.
You dodge Hassan's attack.
You graze Hassan.
Hassan parries your attack.
Hassan parries your attack.
Hassan has a few scratches.

<<2814>>
```

</details>

### Step 1330: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1390, port 1390.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1331: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Hassan's crush MANGLES Brawlo!
Hassan's crush MANGLES Brawlo!
Hassan trips Brawlo, sending him to the ground.
Hassan's trip grazes Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
Hassan's crush MANGLES you!
Hassan's crush MANGLES you!
Hassan trips you and you go down!
Hassan's trip grazes you.
Hassan parries your attack.
Hassan has a few scratches.

<<2702>>
```

</details>

### Step 1332: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1458, port 1458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1333: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Hassan's crush MASSACRES Brawlo!
Hassan's crush MASSACRES Brawlo!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge Hassan's attack.
Hassan's crush MASSACRES you!
Hassan's crush MASSACRES you!
Hassan dodges your attack.
Hassan dodges your attack.
Hassan has a few scratches.

<<2608>>
```

</details>

### Step 1334: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1541, port 1541.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1335: `Harnessimp: pardon Brawlo thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Thief flag removed.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

You are no longer a THIEF.
Hassan has a few scratches.

<<2608>>
```

</details>

### Step 1336: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1541, port 1541.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1338: `Harnessimp: transfer Brawlo`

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
Hassan is here, waiting to dispense some justice.
Harnessimp the Swordpupil is here.

<<2608>>
```

</details>

### Step 1339: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1340: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1341: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1342: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1343: `Harnessimp: purge foe`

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

Harnessimp purges Hassan.

<<5000>>
```

</details>

### Step 1344: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: -1  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 36  Hunger: 42  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1541, port 1541.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1346: `Harnessimp: set char Brawlo align -800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1347: `Harnessimp: rngseed 142022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1348: `Harnessimp: load mob 3065`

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

<<5000>>
```

</details>

### Step 1349: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1350: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1351: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1352: `Harnessimp: set char foe align 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1353: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brawlo hits the beggar.
Brawlo hits the beggar.
Brawlo devastates the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text
You hit the beggar.
You hit the beggar.
You devastate the beggar!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1354: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ok.
Brawlo wounds the beggar.
Brawlo mauls the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!
You dodge the beggar's attack.
You wound the beggar.
You maul the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1355: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
You dodge the cityguard's attack.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1356: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 109, port 109.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo decimates the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You dodge the beggar's attack.
You decimate the beggar!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1357: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1358: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo mauls the beggar.
Brawlo injures the beggar.
Brawlo maims the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
You dodge the beggar's attack.
You maul the beggar.
You injure the beggar.
You maim the beggar!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1359: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1360: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 211, port 211.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard's punch misses Brawlo.
The beggar's beating scratches Brawlo.
Brawlo decimates the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the cityguard's attack.
The cityguard's punch misses you.
The beggar's beating scratches you.
You decimate the beggar!
The beggar has a few scratches.

<<4999>>
```

</details>

### Step 1361: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1362: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 278, port 278.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo hits the beggar.
Brawlo decimates the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You dodge the beggar's attack.
You hit the beggar.
You decimate the beggar!
The beggar has a few scratches.

<<4999>>
```

</details>

### Step 1363: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 344, port 344.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo misses the beggar.
Brawlo injures the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You dodge the cityguard's attack.
You dodge the beggar's attack.
You miss the beggar.
You injure the beggar.
The beggar has a few scratches.

<<4999>>
```

</details>

### Step 1365: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1366: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 378, port 378.

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
RNG calls: N
Brawlo hits the beggar.
Brawlo mauls the beggar.
Brawlo wounds the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the cityguard's attack with your shield.
You block the beggar's attack with your shield.
You hit the beggar.
You maul the beggar.
You wound the beggar.
The beggar has a few scratches.

<<4999>>
```

</details>

### Step 1367: `Harnessimp: purge`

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

<<4999>>
```

</details>

### Step 1368: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 444, port 444.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1370: `Harnessimp: transfer Brawlo`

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

<<4999>>
```

</details>

### Step 1371: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1372: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1373: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1374: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1375: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1376: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: -800  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 36  Hunger: 42  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1377: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 444, port 444.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1378: `Harnessimp: set char Brawlo align 800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1379: `Harnessimp: rngseed 142023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1380: `Harnessimp: load mob 3065`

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

<<5000>>
```

</details>

### Step 1381: `Harnessimp: string char beggar name foe beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1382: `Harnessimp: set char foe hp 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1383: `Harnessimp: restore foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1384: `Harnessimp: set char foe align -900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1385: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brawlo hits the beggar.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text
You hit the beggar.
You miss the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1386: `Harnessimp: load mob 3060`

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

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp has created the cityguard!
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1387: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo wounds the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the beggar's attack.
You wound the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1388: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 77, port 77.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch hits the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard screams 'PROTECT THE INNOCENT!!  BANZAI!!
The cityguard's punch hits the beggar.
The beggar has a few scratches.

<<5000>>
```

</details>

### Step 1389: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The beggar's beating scratches Brawlo.
Brawlo devastates the beggar!
Brawlo devastates the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The beggar's beating scratches you.
You devastate the beggar!
You devastate the beggar!
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 1390: `Harnessimp: rngstat`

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

### Step 1391: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's punch injures the beggar.
Brawlo decimates the beggar!
Brawlo MUTILATES the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch injures the beggar.
You dodge the beggar's attack.
You decimate the beggar!
You MUTILATE the beggar!
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 1392: `Harnessimp: rngstat`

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

### Step 1393: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
The beggar's trip misses Brawlo.
Brawlo misses the beggar.
Brawlo maims the beggar!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
The cityguard's punch hits the beggar.
You dodge the beggar's attack.
The beggar's trip misses you.
You miss the beggar.
You maim the beggar!
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 1394: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 279, port 279.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1395: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
Brawlo misses the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
You block the beggar's attack with your shield.
You miss the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 1396: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 301, port 301.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1397: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
Brawlo maims the beggar!
Brawlo wounds the beggar.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's punch hits the beggar.
You dodge the beggar's attack.
You maim the beggar!
You wound the beggar.
The beggar has a few scratches.

<<4996>>
```

</details>

### Step 1398: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 366, port 366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1399: `Harnessimp: purge`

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

<<4996>>
```

</details>

### Step 1400: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 366, port 366.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1402: `Harnessimp: transfer Brawlo`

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

<<4996>>
```

</details>

### Step 1403: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1404: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<5000>>
```

</details>

### Step 1405: `Brawlo: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<5000>>
```

</details>

### Step 1406: `Harnessimp: purge`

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

<<5000>>
```

</details>

### Step 1407: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1408: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 158/158  Move: 274/274  Practices: 34
Lv: 30  Class: warrior  Align: 800  Gold: 0  Silver: 0  Exp: 29962
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 36  Hunger: 42  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 11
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

### Step 1409: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 393, port 393.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1410: `Harnessimp: set char Brawlo align 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1411: `Harnessimp: advance Brawlo 35`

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
You are now level 35.

<<5000>>
```

</details>

### Step 1412: `Harnessimp: set char Brawlo hp 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1413: `Harnessimp: set char Brawlo gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1414: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1415: `Harnessimp: goto 3728`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Arena [Room 3728]
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
A snail is trying to get out of your way.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<5000>>
```

</details>

### Step 1416: `Harnessimp: rngseed 142024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142024.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1417: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1418: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1419: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1420: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 1421: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 1422: `Harnessimp: transfer Brawlo`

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
Arena
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.
Harnessimp the Swordpupil is here.
A snail is trying to get out of your way.

<<5000>>
```

</details>

### Step 1423: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1424: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 36, port 36.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
RNG calls: N
The thief's backstab mauls Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's backstab mauls you.
The thief is in excellent condition.

<<4977>>
```

</details>

### Step 1425: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo injures the thief.
Brawlo injures the thief.
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief's stab hits you.
You injure the thief.
You injure the thief.
You hit the thief.
The thief has a few scratches.

<<4966>>
```

</details>

### Step 1426: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 115, port 115.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1427: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4976>>
```

</details>

### Step 1428: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 153, port 153.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1429: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1430: `Harnessimp: transfer Brawlo 2`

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

<<4976>>
```

</details>

### Step 1431: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1432: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1433: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1434: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 1000  Silver: 0  Exp: 35000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 35  Hunger: 41  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 51
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 1435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 153, port 153.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1436: `Harnessimp: rngseed 142025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1437: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1438: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1439: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1440: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 1441: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 1442: `Harnessimp: transfer Brawlo`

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

<<5000>>
```

</details>

### Step 1443: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief's backstab misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's backstab misses you.
The thief is in excellent condition.

<<5000>>
```

</details>

### Step 1444: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 66, port 66.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1445: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the thief.
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You dodge the thief's attack.
You wound the thief.
You injure the thief.
The thief has a few scratches.

<<5000>>
```

</details>

### Step 1446: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 92, port 92.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1447: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the thief.
Brawlo wounds the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You maul the thief.
You wound the thief.
The thief has some small wounds and bruises.

<<5000>>
```

</details>

### Step 1448: `Harnessimp: rngstat`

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

### Step 1449: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo hits the thief.
Brawlo maims the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You hit the thief.
You maim the thief!
The thief has quite a few wounds.

<<4988>>
```

</details>

### Step 1450: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 201, port 201.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1451: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo hits the thief.
Brawlo wounds the thief.

<<20>>
Brawlo's coin purse is ripped apart!

<<20>>
```

</details>

#### Brawlo

Same on both (12 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You dodge the thief's attack.
You hit the thief.
You wound the thief.
The thief has quite a few wounds.

<<4976>>
The thief rips apart your coin purse, spilling your gold!
The thief has quite a few wounds.

<<4976>>
```

</details>

### Step 1452: `Harnessimp: rngstat`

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

### Step 1453: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
The thief's stab hits Brawlo.
Brawlo devastates the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
The thief's stab hits you.
You devastate the thief!
The thief has quite a few wounds.

<<4955>>
```

</details>

### Step 1454: `Harnessimp: rngstat`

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

### Step 1455: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo maims the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You maim the thief!
The thief has quite a few wounds.

<<4955>>
```

</details>

### Step 1456: `Harnessimp: rngstat`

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

### Step 1457: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You dodge the thief's attack.
You hit the thief.
The thief has some big nasty wounds and scratches.

<<4955>>
```

</details>

### Step 1458: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 386, port 386.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1459: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief trips Brawlo, sending him to the ground.
The thief's trip scratches Brawlo.
Brawlo decimates the thief!
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You block the thief's attack with your shield.
The thief trips you and you go down!
The thief's trip scratches you.
You decimate the thief!
You hit the thief.
The thief has some big nasty wounds and scratches.

<<4952>>
```

</details>

### Step 1460: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 445, port 445.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1461: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo misses the thief.
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You miss the thief.
You hit the thief.
The thief has some big nasty wounds and scratches.

<<4941>>
```

</details>

### Step 1462: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 467, port 467.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1463: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo's coin purse is ripped apart!
The thief's stab hits Brawlo.
Brawlo wounds the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The thief rips apart your coin purse, spilling your gold!
The thief's stab hits you.
You dodge the thief's attack.
You wound the thief.
The thief dodges your attack.
The thief has some big nasty wounds and scratches.

<<4931>>
```

</details>

### Step 1464: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 530, port 530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1465: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You block the thief's attack with your shield.
The thief dodges your attack.
You injure the thief.
The thief looks pretty hurt.

<<4921>>
```

</details>

### Step 1466: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 585, port 585.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1467: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
Brawlo decimates the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief's stab hits you.
You decimate the thief!
The thief looks pretty hurt.

<<4909>>
```

</details>

### Step 1468: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 642, port 642.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1469: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo mauls the thief.
Brawlo maims the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You dodge the thief's attack.
You maul the thief.
You maim the thief!
The thief is in awful condition.

<<4909>>
```

</details>

### Step 1470: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 671, port 671.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1471: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The thief's stab hits Brawlo.
The thief trips Brawlo, sending him to the ground.
The thief's trip scratches Brawlo.
Brawlo injures the thief.
Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
The thief trips you and you go down!
The thief's trip scratches you.
You injure the thief.
You hit the thief.
The thief is in awful condition.

<<4898>>
```

</details>

### Step 1472: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 729, port 729.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1473: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Brawlo mauls the thief.
The thief is DEAD!!
You hear the thief's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You maul the thief.
The thief is DEAD!!
You receive 0 experience points.
You hear the thief's death cry.

<<4898>>
```

</details>

### Step 1474: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 773, port 773.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1475: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1476: `Harnessimp: transfer Brawlo 2`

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

<<4898>>
```

</details>

### Step 1477: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 1478: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1479: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1480: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 810  Silver: 0  Exp: 35000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 35  Hunger: 41  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 43
Age: 17  Played: 0  Last Level: 0  Timer: 1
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

### Step 1481: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 773, port 773.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1482: `Harnessimp: rngseed 142026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1483: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1484: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1485: `Harnessimp: load obj 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1486: `Harnessimp: give dagger foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a dagger to the thief.

<<20>>
```

</details>

### Step 1487: `Harnessimp: force foe wield dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief wields a dagger.
Ok.

<<20>>
```

</details>

### Step 1488: `Harnessimp: transfer Brawlo`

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

<<5000>>
```

</details>

### Step 1489: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1490: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The thief's backstab misses Brawlo.
Brawlo MUTILATES the thief!

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's backstab misses you.
You dodge the thief's attack.
You MUTILATE the thief!
The thief has a few scratches.

<<5000>>
```

</details>

### Step 1491: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1492: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 88, port 88.

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
RNG calls: N
The thief's stab hits Brawlo.
Brawlo mauls the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The thief's stab hits you.
You maul the thief.
The thief dodges your attack.
The thief has some small wounds and bruises.

<<4990>>
```

</details>

### Step 1493: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The thief has fled!

<<4990>>
```

</details>

### Step 1494: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 143, port 143.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1495: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1496: `Harnessimp: transfer Brawlo 2`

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

<<4990>>
```

</details>

### Step 1497: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1498: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1499: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1500: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 810  Silver: 0  Exp: 35000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 34  Hunger: 40  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 43
Age: 17  Played: 0  Last Level: 0  Timer: 2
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

### Step 1501: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 143, port 143.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1502: `Harnessimp: rngseed 142027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 142027.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1503: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1504: `Harnessimp: string char thief name foe thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1505: `Harnessimp: transfer Brawlo`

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

<<5000>>
```

</details>

### Step 1506: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 1507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 37, port 37.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1508: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo yells 'Help! I am being attacked by the thief!'
The thief's stab wounds Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You yell 'Help! I am being attacked by the thief!'
The thief's stab wounds you.
You block the thief's attack with your shield.
You block the thief's attack with your shield.
The thief dodges your attack.
The thief is in excellent condition.

<<4981>>
```

</details>

### Step 1509: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 111, port 111.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1510: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

Brawlo hits the thief.

<<20>>
Brawlo's coin purse is ripped apart!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You block the thief's attack with your shield.
You dodge the thief's attack.
You hit the thief.
The thief has a few scratches.

<<4981>>
The thief rips apart your coin purse, spilling your gold!
The thief has a few scratches.

<<4981>>
```

</details>

### Step 1511: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 173, port 173.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1512: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Brawlo grazes the thief.
Brawlo grazes the thief.

<<20>>
Brawlo's coin purse is ripped apart!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You graze the thief.
You graze the thief.
The thief has a few scratches.

<<4981>>
The thief rips apart your coin purse, spilling your gold!
The thief has a few scratches.

<<4981>>
```

</details>

### Step 1513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 234, port 234.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1514: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo hits the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief dodges your attack.
The thief dodges your attack.
You hit the thief.
The thief has a few scratches.

<<4981>>
```

</details>

### Step 1515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 287, port 287.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1516: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Brawlo wounds the thief.
Brawlo injures the thief.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
You dodge the thief's attack.
You wound the thief.
You injure the thief.
The thief dodges your attack.
The thief has some small wounds and bruises.

<<4981>>
```

</details>

### Step 1517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 365, port 365.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1518: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The thief's stab mauls Brawlo.
Brawlo wounds the thief.

<<20>>
The thief has fled!

<<20>>
```

</details>

#### Brawlo

Same on both (11 lines).

<details><summary>output</summary>

```text

You dodge the thief's attack.
The thief's stab mauls you.
The thief dodges your attack.
You wound the thief.
The thief has some small wounds and bruises.

<<4957>>
The thief has fled!

<<4957>>
```

</details>

### Step 1519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 431, port 431.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1520: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1521: `Harnessimp: transfer Brawlo 2`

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

<<4957>>
```

</details>

### Step 1522: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1523: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1524: `Harnessimp: restore Brawlo`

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

<<5000>>
```

</details>

### Step 1525: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 5000/5000  Mana: 168/168  Move: 304/304  Practices: 39
Lv: 35  Class: warrior  Align: 0  Gold: 657  Silver: 0  Exp: 35000
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 1  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 34  Hunger: 40  Full: 0  Drunk: 0
Carry number: 4  Carry weight: 37
Age: 17  Played: 0  Last Level: 0  Timer: 2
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

### Step 1526: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 431, port 431.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1527: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Brawlo the Baron of Meteors is here.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<5000>>
```

</details>

### Step 1528: `Harnessimp: transfer Brawlo`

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

<<5000>>
```

</details>

### Step 1529: `Brawlo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Brawlo the Baron of Meteors, level 35, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 5000/5000 hit, 168/168 mana, 304/304 movement.
You have 39 practices and 37 training sessions.
You are carrying 4/80 items with weight 37/252 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 35000 exp, and have 657 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are standing.
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
Hitroll: 1  Damroll: 2.
Alignment: 0.  You are neutral.

<<5000>>
```

</details>

### Step 1530: `final drain`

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

### Fixed before this run

None: no run of this sweep showed a hunk.

The Task 14 report (.superpowers/sdd/2026-10-12-parity-wave-4/task-14-report.md) lists each claimed branch's own text with its count in this report, and the planted divergences the sweeps caught.
