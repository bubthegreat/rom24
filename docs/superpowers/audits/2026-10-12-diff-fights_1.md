# Differential run: `fights_1`

| | |
|---|---|
| Scenario | `fights_1` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6 |
| Steps | 323, 981 passes |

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
| 8 | Harnessimp: rngseed 140100 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 13 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Brawlo: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: rngseed 140101 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: string char monster name foe monster | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 20 | step 11 | 11 / 11 |  | same |
| 21 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 42 / 42 | same |
| 22 | step 11 | 11 / 11 |  | same |
| 23 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 76 / 76 | same |
| 24 | step 11 | 11 / 11 |  | same |
| 25 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 26 | step 11 | 11 / 11 |  | same |
| 27 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 131 / 131 | same |
| 28 | step 11 | 11 / 11 |  | same |
| 29 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 172 / 172 | same |
| 30 | step 11 | 11 / 11 |  | same |
| 31 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 214 / 214 | same |
| 32 | step 11 | 11 / 11 |  | same |
| 33 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 250 / 250 | same |
| 34 | step 11 | 11 / 11 |  | same |
| 35 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 275 / 275 | same |
| 36 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 293 / 293 | same |
| 38 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 551 / 551 | same |
| 46 | Harnessimp: rngseed 140102 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: load mob 3066 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: string char cat name foe cat | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 50 | step 11 | 11 / 11 |  | same |
| 51 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 57 / 57 | same |
| 52 | step 11 | 11 / 11 |  | same |
| 53 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 54 | step 11 | 11 / 11 |  | same |
| 55 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 147 / 147 | same |
| 56 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 147 / 147 | same |
| 58 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 406 / 406 | same |
| 66 | Harnessimp: rngseed 140103 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: string char vagabond name foe vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load obj 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: give dagger foe | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: force foe wield dagger | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 73 | step 11 | 11 / 11 |  | same |
| 74 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 55 / 55 | same |
| 75 | step 11 | 11 / 11 |  | same |
| 76 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 93 / 93 | same |
| 77 | step 11 | 11 / 11 |  | same |
| 78 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 136 / 136 | same |
| 79 | step 11 | 11 / 11 |  | same |
| 80 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 176 / 176 | same |
| 81 | step 11 | 11 / 11 |  | same |
| 82 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 191 / 191 | same |
| 83 | step 11 | 11 / 11 |  | same |
| 84 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 234 / 234 | same |
| 85 | step 11 | 11 / 11 |  | same |
| 86 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 271 / 271 | same |
| 87 | step 11 | 11 / 11 |  | same |
| 88 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 310 / 310 | same |
| 89 | step 11 | 11 / 11 |  | same |
| 90 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 328 / 328 | same |
| 91 | step 11 | 11 / 11 |  | same |
| 92 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 362 / 362 | same |
| 93 | step 11 | 11 / 11 |  | same |
| 94 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 398 / 398 | same |
| 95 | step 11 | 11 / 11 |  | same |
| 96 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 435 / 435 | same |
| 97 | step 11 | 11 / 11 |  | same |
| 98 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 461 / 461 | same |
| 99 | step 11 | 11 / 11 |  | same |
| 100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 496 / 496 | same |
| 101 | step 11 | 11 / 11 |  | same |
| 102 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 536 / 536 | same |
| 103 | step 11 | 11 / 11 |  | same |
| 104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 574 / 574 | same |
| 105 | step 11 | 11 / 11 |  | same |
| 106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 600 / 600 | same |
| 107 | step 11 | 11 / 11 |  | same |
| 108 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 636 / 636 | same |
| 109 | step 11 | 11 / 11 |  | same |
| 110 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 672 / 672 | same |
| 111 | step 11 | 11 / 11 |  | same |
| 112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 715 / 715 | same |
| 113 | step 11 | 11 / 11 |  | same |
| 114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 735 / 735 | same |
| 115 | step 11 | 11 / 11 |  | same |
| 116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 773 / 773 | same |
| 117 | step 11 | 11 / 11 |  | same |
| 118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 834 / 834 | same |
| 119 | step 11 | 11 / 11 |  | same |
| 120 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 121 | step 11 | 11 / 11 |  | same |
| 122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 893 / 893 | same |
| 123 | step 11 | 11 / 11 |  | same |
| 124 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 940 / 940 | same |
| 125 | step 11 | 11 / 11 |  | same |
| 126 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 984 / 984 | same |
| 127 | step 11 | 11 / 11 |  | same |
| 128 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1020 / 1020 | same |
| 129 | step 11 | 11 / 11 |  | same |
| 130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1030 / 1030 | same |
| 131 | step 11 | 11 / 11 |  | same |
| 132 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1062 / 1062 | same |
| 133 | step 11 | 11 / 11 |  | same |
| 134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1094 / 1094 | same |
| 135 | step 11 | 11 / 11 |  | same |
| 136 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1127 / 1127 | same |
| 137 | step 11 | 11 / 11 |  | same |
| 138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1134 / 1134 | same |
| 139 | step 11 | 11 / 11 |  | same |
| 140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1163 / 1163 | same |
| 141 | step 11 | 11 / 11 |  | same |
| 142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1195 / 1195 | same |
| 143 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1195 / 1195 | same |
| 145 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1542 / 1542 | same |
| 158 | Harnessimp: rngseed 140104 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load mob 3093 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: string char rottweiler name foe rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 162 | step 11 | 11 / 11 |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 164 | step 11 | 11 / 11 |  | same |
| 165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 263 / 263 | same |
| 166 | step 11 | 11 / 11 |  | same |
| 167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 288 / 288 | same |
| 168 | step 11 | 11 / 11 |  | same |
| 169 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 397 / 397 | same |
| 170 | step 11 | 11 / 11 |  | same |
| 171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 502 / 502 | same |
| 172 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 502 / 502 | same |
| 174 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 844 / 844 | same |
| 187 | Harnessimp: rngseed 140105 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 194 | step 11 | 11 / 11 |  | same |
| 195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 154 / 154 | same |
| 196 | step 11 | 11 / 11 |  | same |
| 197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 269 / 269 | same |
| 198 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 269 / 269 | same |
| 200 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 610 / 610 | same |
| 213 | Harnessimp: rngseed 140106 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: load mob 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: string char lister name foe lister | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 217 | step 11 | 11 / 11 |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 219 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 221 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 241 / 241 | same |
| 234 | Harnessimp: rngseed 140107 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: load mob 3027 | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: string char knight name foe knight | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: load obj 3029 | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: give flail foe | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: force foe wield flail | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 241 | step 11 | 11 / 11 |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 113 / 113 | same |
| 243 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 113 / 113 | same |
| 245 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 217 / 217 | same |
| 258 | Harnessimp: rngseed 140108 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: load mob 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: string char primus name foe primus | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20 / 20 | same |
| 263 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 372 / 372 | same |
| 276 | Harnessimp: rngseed 140109 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: load obj 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: give battle foe | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: force foe wield battle | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 283 | step 11 | 11 / 11 |  | same |
| 284 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 285 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 110 / 110 | same |
| 287 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 203 / 203 | same |
| 300 | Harnessimp: rngseed 140110 | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: load mob 10449 | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: string char lawyer name foe lawyer | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 304 | step 11 | 11 / 11 |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 238 / 238 | same |
| 306 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 238 / 238 | same |
| 308 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 581 / 581 | same |
| 321 | Brawlo: score | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Brawlo: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 323 | final drain | 60 / 60 |  | same |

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

### Step 8: `Harnessimp: rngseed 140100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140100.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 9: `Harnessimp: goto 2`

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

### Step 10: `Harnessimp: transfer Brawlo`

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

### Step 11: `Harnessimp: restore Brawlo`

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

### Step 12: `Harnessimp: rngstat`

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

### Step 13: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 14: `Brawlo: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

### Step 15: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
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

### Step 16: `Harnessimp: rngseed 140101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140101.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: load mob 3702`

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

Harnessimp has created the monster!

<<20>>
```

</details>

### Step 18: `Harnessimp: string char monster name foe monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses the monster.
The monster is in excellent condition.

<<20>>
```

</details>

### Step 20: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw scratches Brawlo.
Brawlo's slash misses the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw scratches you.
Your slash misses the monster.
The monster is in excellent condition.

<<19>>
```

</details>

### Step 21: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 42, port 42.
RNG trace: 42 draws in 43 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 22: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw misses Brawlo.
Brawlo's slash misses the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw misses you.
Your slash misses the monster.
The monster is in excellent condition.

<<19>>
```

</details>

### Step 23: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 76, port 76.
RNG trace: 34 draws in 30 lines on both, the same.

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

Same on both (4 lines).

<details><summary>output</summary>

```text

Brawlo's slash misses the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

You block the monster's attack with your shield.
Your slash misses the monster.
The monster is in excellent condition.

<<19>>
```

</details>

### Step 25: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 34 draws in 32 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw misses Brawlo.
Brawlo's slash scratches the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw misses you.
Your slash scratches the monster.
The monster has some small wounds and bruises.

<<19>>
```

</details>

### Step 27: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 131, port 131.
RNG trace: 21 draws in 19 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw misses Brawlo.
Brawlo's slash scratches the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw misses you.
Your slash scratches the monster.
The monster has quite a few wounds.

<<19>>
```

</details>

### Step 29: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 172, port 172.
RNG trace: 41 draws in 37 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw scratches Brawlo.
Brawlo's slash scratches the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw scratches you.
Your slash scratches the monster.
The monster has some big nasty wounds and scratches.

<<16>>
```

</details>

### Step 31: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 214, port 214.
RNG trace: 42 draws in 36 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The monster's claw misses Brawlo.
Brawlo's slash scratches the monster.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The monster's claw misses you.
Your slash scratches the monster.
The monster is in awful condition.

<<16>>
```

</details>

### Step 33: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 250, port 250.
RNG trace: 36 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 34: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The monster's claw misses Brawlo.
Brawlo's slash scratches the monster.
The monster is DEAD!!
The monster spills its guts all over the floor.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The monster's claw misses you.
Your slash scratches the monster.
The monster is DEAD!!
You receive 173 experience points.
The monster spills its guts all over the floor.

<<16>>
```

</details>

### Step 35: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 275, port 275.
RNG trace: 25 draws in 19 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 36: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 37: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 293, port 293.
RNG trace: 18 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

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

### Step 40: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
The corpse of the monster holds:
     Nothing.

<<20>>
```

</details>

### Step 41: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing in the corpse.

<<20>>
```

</details>

### Step 42: `Harnessimp: purge`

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

### Step 43: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 44: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1173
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

### Step 45: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 551, port 551.
RNG trace: 258 draws in 198 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 46: `Harnessimp: rngseed 140102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140102.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Harnessimp: load mob 3066`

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

<<20>>
```

</details>

### Step 48: `Harnessimp: string char cat name foe cat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash scratches an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches an alley cat.
An alley cat has quite a few wounds.

<<20>>
```

</details>

### Step 50: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches Brawlo.
An alley cat's scratch scratches Brawlo.
Brawlo's slash misses an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches you.
An alley cat's scratch scratches you.
Your slash misses an alley cat.
An alley cat has quite a few wounds.

<<14>>
```

</details>

### Step 51: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 57, port 57.
RNG trace: 57 draws in 53 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 52: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses Brawlo.
An alley cat's scratch misses Brawlo.
Brawlo's slash scratches an alley cat.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

An alley cat's scratch misses you.
An alley cat's scratch misses you.
Your slash scratches an alley cat.
An alley cat looks pretty hurt.

<<14>>
```

</details>

### Step 53: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.
RNG trace: 43 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 54: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches Brawlo.
An alley cat's scratch scratches Brawlo.
Brawlo's slash scratches an alley cat.
An alley cat is DEAD!!
You hear an alley cat's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (9 lines).

<details><summary>output</summary>

```text

An alley cat's scratch scratches you.
An alley cat's scratch scratches you.
Your slash scratches an alley cat.
An alley cat is DEAD!!
You receive 165 experience points.
You hear an alley cat's death cry.

<<7>>
```

</details>

### Step 55: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 147, port 147.
RNG trace: 47 draws in 39 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 56: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 57: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 147, port 147.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 58: `Harnessimp: restore Brawlo`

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

### Step 59: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 60: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
The corpse of an alley cat holds:
     Nothing.

<<20>>
```

</details>

### Step 61: `Brawlo: get all corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
I see nothing in the corpse.

<<20>>
```

</details>

### Step 62: `Harnessimp: purge`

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

### Step 63: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 64: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 0  Exp: 1338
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

### Step 65: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 406, port 406.
RNG trace: 259 draws in 198 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 66: `Harnessimp: rngseed 140103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140103.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: load mob 3063`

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

<<20>>
```

</details>

### Step 68: `Harnessimp: string char vagabond name foe vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 69: `Harnessimp: load obj 3020`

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

<<20>>
```

</details>

### Step 70: `Harnessimp: give dagger foe`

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

<<20>>
```

</details>

### Step 71: `Harnessimp: force foe wield dagger`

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

<<20>>
```

</details>

### Step 72: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash scratches the vagabond.
The vagabond has a few scratches.

<<20>>
```

</details>

### Step 73: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<20>>
```

</details>

### Step 74: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 55, port 55.
RNG trace: 55 draws in 52 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 75: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash scratches the vagabond.
The vagabond has a few scratches.

<<20>>
```

</details>

### Step 76: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 93, port 93.
RNG trace: 38 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 77: `step 11`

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

<<20>>
```

</details>

### Step 78: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 136, port 136.
RNG trace: 43 draws in 36 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 79: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond tries to disarm Brawlo, but fails.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
The vagabond tries to disarm you, but fails.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<18>>
```

</details>

### Step 80: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 176, port 176.
RNG trace: 40 draws in 37 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 81: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<18>>
```

</details>

### Step 82: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 191, port 191.
RNG trace: 15 draws in 13 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 83: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond's stab misses Brawlo.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond's stab misses you.
Your slash scratches the vagabond.
The vagabond has a few scratches.

<<18>>
```

</details>

### Step 84: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 234, port 234.
RNG trace: 43 draws in 38 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 85: `step 11`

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

<<17>>
```

</details>

### Step 86: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 271, port 271.
RNG trace: 37 draws in 31 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 87: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<17>>
```

</details>

### Step 88: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 310, port 310.
RNG trace: 39 draws in 34 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 89: `step 11`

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

<<15>>
```

</details>

### Step 90: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 328, port 328.
RNG trace: 18 draws in 14 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 91: `step 11`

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

<<14>>
```

</details>

### Step 92: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 362, port 362.
RNG trace: 34 draws in 32 lines on both, the same.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond tries to disarm Brawlo, but fails.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond tries to disarm you, but fails.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<14>>
```

</details>

### Step 94: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 398, port 398.
RNG trace: 36 draws in 34 lines on both, the same.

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

<<13>>
```

</details>

### Step 96: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 435, port 435.
RNG trace: 37 draws in 31 lines on both, the same.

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

The vagabond's stab scratches Brawlo.
The vagabond's trip misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
The vagabond's trip misses you.
The vagabond parries your attack.
The vagabond has a few scratches.

<<12>>
```

</details>

### Step 98: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 461, port 461.
RNG trace: 26 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 99: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has a few scratches.

<<12>>
```

</details>

### Step 100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 496, port 496.
RNG trace: 35 draws in 33 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<11>>
```

</details>

### Step 102: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 536, port 536.
RNG trace: 40 draws in 34 lines on both, the same.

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
The vagabond has some small wounds and bruises.

<<10>>
```

</details>

### Step 104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 574, port 574.
RNG trace: 38 draws in 31 lines on both, the same.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has some small wounds and bruises.

<<10>>
```

</details>

### Step 106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 600, port 600.
RNG trace: 26 draws in 17 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 107: `step 11`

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
The vagabond has some small wounds and bruises.

<<9>>
```

</details>

### Step 108: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 636, port 636.
RNG trace: 36 draws in 32 lines on both, the same.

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

The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has some small wounds and bruises.

<<9>>
```

</details>

### Step 110: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 672, port 672.
RNG trace: 36 draws in 32 lines on both, the same.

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

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
The vagabond's trip misses Brawlo.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
The vagabond's trip misses you.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<8>>
```

</details>

### Step 112: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 715, port 715.
RNG trace: 43 draws in 36 lines on both, the same.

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
The vagabond has some small wounds and bruises.

<<6>>
```

</details>

### Step 114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 735, port 735.
RNG trace: 20 draws in 16 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 115: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
The vagabond tries to disarm Brawlo, but fails.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond tries to disarm you, but fails.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<6>>
```

</details>

### Step 116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 773, port 773.
RNG trace: 38 draws in 33 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo's slash scratches the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
Your slash scratches the vagabond.
The vagabond has some small wounds and bruises.

<<7>>
```

</details>

### Step 118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 834, port 834.
RNG trace: 61 draws in 59 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has some small wounds and bruises.

<<7>>
```

</details>

### Step 120: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 873, port 873.
RNG trace: 39 draws in 36 lines on both, the same.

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
The vagabond has some small wounds and bruises.

<<5>>
```

</details>

### Step 122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 893, port 893.
RNG trace: 20 draws in 14 lines on both, the same.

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

The vagabond's stab scratches Brawlo.
The vagabond's stab misses Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
You sure are BLEEDING!
The vagabond's stab misses you.
Your slash misses the vagabond.
The vagabond has some small wounds and bruises.

<<4>>
```

</details>

### Step 124: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 940, port 940.
RNG trace: 47 draws in 39 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo's slash misses the vagabond.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
You sure are BLEEDING!
Your slash misses the vagabond.
The vagabond has some small wounds and bruises.

<<2>>
```

</details>

### Step 126: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 984, port 984.
RNG trace: 44 draws in 39 lines on both, the same.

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

The vagabond's stab misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab misses you.
The vagabond parries your attack.
The vagabond has some small wounds and bruises.

<<2>>
```

</details>

### Step 128: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1020, port 1020.
RNG trace: 36 draws in 34 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches you.
You are stunned, but will probably recover.

<<0>>
```

</details>

### Step 130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1030, port 1030.
RNG trace: 10 draws in 9 lines on both, the same.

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

The vagabond's stab scratches Brawlo.
Brawlo is stunned, but will probably recover.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

You are stunned, but will probably recover.

<<-2>>
```

</details>

### Step 132: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1062, port 1062.
RNG trace: 32 draws in 28 lines on both, the same.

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

The vagabond's stab scratches Brawlo.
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

### Step 134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1094, port 1094.
RNG trace: 32 draws in 31 lines on both, the same.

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

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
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

### Step 136: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1127, port 1127.
RNG trace: 33 draws in 30 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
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

### Step 138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1134, port 1134.
RNG trace: 7 draws in 6 lines on both, the same.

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

Same on both (5 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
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

### Step 140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1163, port 1163.
RNG trace: 29 draws in 28 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 141: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The vagabond's stab scratches Brawlo.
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

### Step 142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1195, port 1195.
RNG trace: 32 draws in 32 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 143: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 144: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1195, port 1195.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 145: `Harnessimp: transfer Brawlo`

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
A vagabond is here, looking for victims.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 146: `Harnessimp: restore Brawlo`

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

### Step 147: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 148: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 149: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 150: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 151: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 152: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 153: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 154: `Harnessimp: purge`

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

### Step 155: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 156: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 3  Exp: 1163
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

### Step 157: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1542, port 1542.
RNG trace: 347 draws in 284 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 158: `Harnessimp: rngseed 140104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 159: `Harnessimp: load mob 3093`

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

Harnessimp has created the rottweiler!

<<20>>
```

</details>

### Step 160: `Harnessimp: string char rottweiler name foe rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 161: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Brawlo's slash misses the rottweiler.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Your slash misses the rottweiler.
The rottweiler is in excellent condition.

<<20>>
```

</details>

### Step 162: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite scratches Brawlo.
The rottweiler's bite scratches Brawlo.
Brawlo's slash misses the rottweiler.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The rottweiler's bite scratches you.
The rottweiler's bite scratches you.
Your slash misses the rottweiler.
The rottweiler is in excellent condition.

<<14>>
```

</details>

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.
RNG trace: 141 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite misses Brawlo.
The rottweiler's bite misses Brawlo.
Brawlo's slash misses the rottweiler.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The rottweiler's bite misses you.
The rottweiler's bite misses you.
Your slash misses the rottweiler.
The rottweiler is in excellent condition.

<<14>>
```

</details>

### Step 165: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 263, port 263.
RNG trace: 122 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 166: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes Brawlo.
The rottweiler's bite grazes Brawlo.
Brawlo's slash misses the rottweiler.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes you.
The rottweiler's bite grazes you.
You sure are BLEEDING!
Your slash misses the rottweiler.
The rottweiler is in excellent condition.

<<4>>
```

</details>

### Step 167: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 288, port 288.
RNG trace: 25 draws in 18 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 168: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes Brawlo.
Brawlo is stunned, but will probably recover.
The rottweiler's bite misses Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes you.
You are stunned, but will probably recover.

<<-1>>
```

</details>

### Step 169: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 397, port 397.
RNG trace: 109 draws in 92 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 170: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite hits Brawlo.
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

### Step 171: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 502, port 502.
RNG trace: 105 draws in 94 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 172: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 173: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 502, port 502.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 174: `Harnessimp: transfer Brawlo`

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
A large, loyal rottweiler is here.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 175: `Harnessimp: restore Brawlo`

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

### Step 176: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 178: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 179: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 180: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 181: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 182: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 183: `Harnessimp: purge`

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

### Step 184: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 185: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 6  Exp: 1105
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
Carry number: 5  Carry weight: 14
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

### Step 186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 844, port 844.
RNG trace: 342 draws in 282 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 187: `Harnessimp: rngseed 140105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 188: `Harnessimp: load mob 3060`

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

<<20>>
```

</details>

### Step 189: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 190: `Harnessimp: load obj 3024`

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

<<20>>
```

</details>

### Step 191: `Harnessimp: give mace foe`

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

<<20>>
```

</details>

### Step 192: `Harnessimp: force foe wield mace`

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

<<20>>
```

</details>

### Step 193: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
The cityguard parries your attack.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 194: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures Brawlo.
Brawlo's slash scratches the cityguard.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound injures you.
That really did HURT!
Your slash scratches the cityguard.
The cityguard has a few scratches.

<<6>>
```

</details>

### Step 195: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 154, port 154.
RNG trace: 154 draws in 115 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 196: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.
The cityguard's pound wounds Brawlo.
Brawlo is DEAD!!
You hear Brawlo's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (10 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You are incapacitated and will slowly die, if not aided.
You have been KILLED!!


<<1>>
The healer utters the words 'judicandus sausabru'.

<<1>>
```

</details>

### Step 197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 269, port 269.
RNG trace: 115 draws in 99 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 198: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 199: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 269, port 269.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 200: `Harnessimp: transfer Brawlo`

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
A cityguard stands here.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 201: `Harnessimp: restore Brawlo`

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

### Step 202: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 203: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 204: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 205: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 206: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 207: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 208: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 209: `Harnessimp: purge`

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

### Step 210: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 211: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 9  Exp: 1085
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 610, port 610.
RNG trace: 341 draws in 280 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `Harnessimp: rngseed 140106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 214: `Harnessimp: load mob 3161`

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

Harnessimp has created Lister!

<<20>>
```

</details>

### Step 215: `Harnessimp: string char lister name foe lister`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Lister dodges your attack.
Lister is in excellent condition.

<<20>>
```

</details>

### Step 217: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Lister's bite mauls Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.
Lister's bite decimates Brawlo!
Brawlo is DEAD!!
Brawlo splatters blood on your armor.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Lister's bite mauls you.
You are incapacitated and will slowly die, if not aided.
You have been KILLED!!


<<1>>
```

</details>

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.
RNG trace: 141 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 220: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 221: `Harnessimp: transfer Brawlo`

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
A green tree snake is sitting here on a pile of books.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 222: `Harnessimp: restore Brawlo`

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

### Step 223: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 224: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 225: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 226: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 227: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 228: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 229: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 230: `Harnessimp: purge`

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

### Step 231: `Harnessimp: purge foe`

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

Harnessimp purges Lister.

<<20>>
```

</details>

### Step 232: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 12  Exp: 1079
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 241, port 241.
RNG trace: 100 draws in 81 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 234: `Harnessimp: rngseed 140107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 235: `Harnessimp: load mob 3027`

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

<<20>>
```

</details>

### Step 236: `Harnessimp: string char knight name foe knight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 237: `Harnessimp: load obj 3029`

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

Harnessimp has created a flail!

<<20>>
```

</details>

### Step 238: `Harnessimp: give flail foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a flail to the knight.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a flail to the knight.

<<20>>
```

</details>

### Step 239: `Harnessimp: force foe wield flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The knight wields a flail.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The knight wields a flail.

<<20>>
```

</details>

### Step 240: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
The knight parries your attack.
The knight is in excellent condition.

<<20>>
```

</details>

### Step 241: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The knight's pound mauls Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.
The knight's pound mauls Brawlo.
Brawlo is DEAD!!
You hear Brawlo's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The knight's pound mauls you.
You are incapacitated and will slowly die, if not aided.
You have been KILLED!!


<<1>>
```

</details>

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 113, port 113.
RNG trace: 113 draws in 99 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 244: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 113, port 113.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 245: `Harnessimp: transfer Brawlo`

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
A knight is guarding the entrance.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 246: `Harnessimp: restore Brawlo`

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

### Step 247: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 249: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 250: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 251: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 252: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 253: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 254: `Harnessimp: purge`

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

### Step 255: `Harnessimp: purge foe`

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

Harnessimp purges the knight.

<<20>>
```

</details>

### Step 256: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 15  Exp: 1077
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 257: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 217, port 217.
RNG trace: 104 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 258: `Harnessimp: rngseed 140108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: load mob 9011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ok.
Primus's wrath MASSACRES Brawlo!
Brawlo is DEAD!!
Brawlo's heart is torn from his chest.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has created Primus!
Primus's wrath MASSACRES you!
You have been KILLED!!


<<1>>
```

</details>

### Step 260: `Harnessimp: string char primus name foe primus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 261: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20, port 20.
RNG trace: 20 draws in 12 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `Harnessimp: transfer Brawlo`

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

Same on both (13 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of Brawlo is lying here.
     The torn-out heart of Brawlo is lying here.
(White Aura) Primus, ruler of the Plane of Nirvana, forms out of an energy pool.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 264: `Harnessimp: restore Brawlo`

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

### Step 265: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 266: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 267: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 268: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 269: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 270: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 271: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 272: `Harnessimp: purge`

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

### Step 273: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 274: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 18  Exp: 1076
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 372, port 372.
RNG trace: 352 draws in 283 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 276: `Harnessimp: rngseed 140109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 277: `Harnessimp: load mob 3011`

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

<<20>>
```

</details>

### Step 278: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 279: `Harnessimp: load obj 3026`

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

Harnessimp has created a battle axe!

<<20>>
```

</details>

### Step 280: `Harnessimp: give battle foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a battle axe to Hassan.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a battle axe to Hassan.

<<20>>
```

</details>

### Step 281: `Harnessimp: force foe wield battle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Hassan wields a battle axe.
Ok.

<<20>>
```

</details>

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

Hassan wields a battle axe.

<<20>>
```

</details>

### Step 282: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Hassan dodges your attack.
Hassan is in excellent condition.

<<20>>
```

</details>

### Step 283: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's chop DISMEMBERS Brawlo!
Brawlo is DEAD!!
Brawlo hits the ground ... DEAD.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Hassan's chop DISMEMBERS you!
You have been KILLED!!


<<1>>
```

</details>

### Step 284: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 110 draws in 93 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 285: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 110, port 110.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 287: `Harnessimp: transfer Brawlo`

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
Hassan is here, waiting to dispense some justice.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 288: `Harnessimp: restore Brawlo`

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

### Step 289: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 290: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 291: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 292: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 293: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 294: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 295: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 296: `Harnessimp: purge`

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

### Step 297: `Harnessimp: purge foe`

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

<<20>>
```

</details>

### Step 298: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 21  Exp: 1076
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 203, port 203.
RNG trace: 93 draws in 79 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 300: `Harnessimp: rngseed 140110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 301: `Harnessimp: load mob 10449`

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

Harnessimp has created Lawyer from Hell!

<<20>>
```

</details>

### Step 302: `Harnessimp: string char lawyer name foe lawyer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 303: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
Lawyer from Hell parries your attack.
Lawyer from Hell is in excellent condition.

<<20>>
```

</details>

### Step 304: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Lawyer from Hell's pierce DISEMBOWELS Brawlo!
Brawlo is DEAD!!
Brawlo splatters blood on your armor.

<<20>>
```

</details>

#### Brawlo

Same on both (6 lines).

<details><summary>output</summary>

```text

Lawyer from Hell's pierce DISEMBOWELS you!
You have been KILLED!!


<<1>>
```

</details>

### Step 305: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 238, port 238.
RNG trace: 238 draws in 101 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 306: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 307: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 238, port 238.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 308: `Harnessimp: transfer Brawlo`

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
The Lawyer from Hell sits here, playing games on his laptop computer.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 309: `Harnessimp: restore Brawlo`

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

### Step 310: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 311: `Brawlo: stand`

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

<<20>>
```

</details>

### Step 312: `Brawlo: look in corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text
The corpse of Brawlo holds:
     (Glowing) a war banner
     a sub issue vest
     a sub issue sword
     a sub issue shield
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 313: `Brawlo: get all corpse`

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

<<20>>
```

</details>

### Step 314: `Brawlo: sacrifice corpse`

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

<<20>>
```

</details>

### Step 315: `Brawlo: wear all`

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
A sub issue sword feels a little clumsy in your hands.
You wear a sub issue vest on your torso.
You light a war banner and hold it.

<<20>>
```

</details>

### Step 316: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 317: `Harnessimp: purge`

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

### Step 318: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 319: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 2
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 24  Exp: 1076
Armor: pierce: 95  bash: 95  slash: 95  magic: 99
Hit: 2  Dam: 2  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Fighting: (none)
Thirst: 45  Hunger: 45  Full: 42  Drunk: 0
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

### Step 320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 581, port 581.
RNG trace: 343 draws in 283 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 321: `Brawlo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Brawlo the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 5/46 items with weight 14/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1076 exp, and have 0 gold and 24 silver coins.
You need 924 exp to level.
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

### Step 322: `Brawlo: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<20>>
```

</details>

### Step 323: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 404 draws in 341 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
