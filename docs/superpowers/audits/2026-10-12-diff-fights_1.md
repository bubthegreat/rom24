# Differential run: `fights_1`

| | |
|---|---|
| Scenario | `fights_1` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git e49675f |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6 |
| Steps | 460, 1997 passes |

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
| 133 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1062 / 1062 | same |
| 135 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1330 / 1330 | same |
| 141 | Harnessimp: rngseed 140104 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: load mob 3093 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: string char rottweiler name foe rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 145 | step 11 | 11 / 11 |  | same |
| 146 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 66 / 66 | same |
| 147 | step 11 | 11 / 11 |  | same |
| 148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 149 | step 11 | 11 / 11 |  | same |
| 150 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 139 / 139 | same |
| 151 | step 11 | 11 / 11 |  | same |
| 152 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 170 / 170 | same |
| 153 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 170 / 170 | same |
| 155 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 527 / 527 | same |
| 168 | Harnessimp: rngseed 140105 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: string char cityguard name foe cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: load obj 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: give mace foe | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: force foe wield mace | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 175 | step 11 | 11 / 11 |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 153 / 153 | same |
| 177 | step 11 | 11 / 11 |  | same |
| 178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 260 / 260 | same |
| 179 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 260 / 260 | same |
| 181 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 610 / 610 | same |
| 194 | Harnessimp: rngseed 140106 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: load mob 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: string char lister name foe lister | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 198 | step 11 | 11 / 11 |  | same |
| 199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 200 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 141 / 141 | same |
| 202 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 248 / 248 | same |
| 215 | Harnessimp: rngseed 140107 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: load mob 3027 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: string char knight name foe knight | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: load obj 3029 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: give flail foe | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: force foe wield flail | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 222 | step 11 | 11 / 11 |  | same |
| 223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 113 / 113 | same |
| 224 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 113 / 113 | same |
| 226 | Harnessimp: transfer Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Brawlo: stand | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Brawlo: look in corpse | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Brawlo: get all corpse | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Brawlo: sacrifice corpse | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Brawlo: wear all | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Brawlo: wield sword | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 216 / 216 | same |
| 239 | Harnessimp: rngseed 140108 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: load mob 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: string char primus name foe primus | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 243 | step 11 | 11 / 11 |  | same |
| 244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 121 / 121 | same |
| 245 | step 11 | 11 / 11 |  | same |
| 246 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 121 / 121 | same |
| 247 | step 11 | 11 / 11 |  | same |
| 248 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 213 / 213 | same |
| 249 | step 11 | 11 / 11 |  | same |
| 250 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 306 / 306 | same |
| 251 | step 11 | 11 / 11 |  | same |
| 252 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 413 / 413 | same |
| 253 | step 11 | 11 / 11 |  | same |
| 254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 413 / 413 | same |
| 255 | step 11 | 11 / 11 |  | same |
| 256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 503 / 503 | same |
| 257 | step 11 | 11 / 11 |  | same |
| 258 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 604 / 604 | same |
| 259 | step 11 | 11 / 11 |  | same |
| 260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 703 / 703 | same |
| 261 | step 11 | 11 / 11 |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 703 / 703 | same |
| 263 | step 11 | 11 / 11 |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 795 / 795 | same |
| 265 | step 11 | 11 / 11 |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 893 / 893 | same |
| 267 | step 11 | 11 / 11 |  | same |
| 268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 991 / 991 | same |
| 269 | step 11 | 11 / 11 |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 991 / 991 | same |
| 271 | step 11 | 11 / 11 |  | same |
| 272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1096 / 1096 | same |
| 273 | step 11 | 11 / 11 |  | same |
| 274 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1196 / 1196 | same |
| 275 | step 11 | 11 / 11 |  | same |
| 276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1305 / 1305 | same |
| 277 | step 11 | 11 / 11 |  | same |
| 278 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1305 / 1305 | same |
| 279 | step 11 | 11 / 11 |  | same |
| 280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1401 / 1401 | same |
| 281 | step 11 | 11 / 11 |  | same |
| 282 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1497 / 1497 | same |
| 283 | step 11 | 11 / 11 |  | same |
| 284 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1604 / 1604 | same |
| 285 | step 11 | 11 / 11 |  | same |
| 286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1604 / 1604 | same |
| 287 | step 11 | 11 / 11 |  | same |
| 288 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1703 / 1703 | same |
| 289 | step 11 | 11 / 11 |  | same |
| 290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1810 / 1810 | same |
| 291 | step 11 | 11 / 11 |  | same |
| 292 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1908 / 1908 | same |
| 293 | step 11 | 11 / 11 |  | same |
| 294 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1908 / 1908 | same |
| 295 | step 11 | 11 / 11 |  | same |
| 296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2007 / 2007 | same |
| 297 | step 11 | 11 / 11 |  | same |
| 298 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2107 / 2107 | same |
| 299 | step 11 | 11 / 11 |  | same |
| 300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2209 / 2209 | same |
| 301 | step 11 | 11 / 11 |  | same |
| 302 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2209 / 2209 | same |
| 303 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2304 / 2304 | same |
| 305 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2555 / 2555 | same |
| 311 | Harnessimp: rngseed 140109 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: string char hassan name foe hassan | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: load obj 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: give battle foe | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: force foe wield battle | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 318 | step 11 | 11 / 11 |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 320 | step 11 | 11 / 11 |  | same |
| 321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 193 / 193 | same |
| 322 | step 11 | 11 / 11 |  | same |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 287 / 287 | same |
| 324 | step 11 | 11 / 11 |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 287 / 287 | same |
| 326 | step 11 | 11 / 11 |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 382 / 382 | same |
| 328 | step 11 | 11 / 11 |  | same |
| 329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 487 / 487 | same |
| 330 | step 11 | 11 / 11 |  | same |
| 331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 592 / 592 | same |
| 332 | step 11 | 11 / 11 |  | same |
| 333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 592 / 592 | same |
| 334 | step 11 | 11 / 11 |  | same |
| 335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 694 / 694 | same |
| 336 | step 11 | 11 / 11 |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 804 / 804 | same |
| 338 | step 11 | 11 / 11 |  | same |
| 339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 894 / 894 | same |
| 340 | step 11 | 11 / 11 |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 894 / 894 | same |
| 342 | step 11 | 11 / 11 |  | same |
| 343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 998 / 998 | same |
| 344 | step 11 | 11 / 11 |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1113 / 1113 | same |
| 346 | step 11 | 11 / 11 |  | same |
| 347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1220 / 1220 | same |
| 348 | step 11 | 11 / 11 |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1220 / 1220 | same |
| 350 | step 11 | 11 / 11 |  | same |
| 351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1321 / 1321 | same |
| 352 | step 11 | 11 / 11 |  | same |
| 353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1429 / 1429 | same |
| 354 | step 11 | 11 / 11 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1532 / 1532 | same |
| 356 | step 11 | 11 / 11 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1532 / 1532 | same |
| 358 | step 11 | 11 / 11 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1641 / 1641 | same |
| 360 | step 11 | 11 / 11 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1736 / 1736 | same |
| 362 | step 11 | 11 / 11 |  | same |
| 363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1840 / 1840 | same |
| 364 | step 11 | 11 / 11 |  | same |
| 365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1840 / 1840 | same |
| 366 | step 11 | 11 / 11 |  | same |
| 367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1943 / 1943 | same |
| 368 | step 11 | 11 / 11 |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2051 / 2051 | same |
| 370 | step 11 | 11 / 11 |  | same |
| 371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2156 / 2156 | same |
| 372 | step 11 | 11 / 11 |  | same |
| 373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2156 / 2156 | same |
| 374 | step 11 | 11 / 11 |  | same |
| 375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2256 / 2256 | same |
| 376 | step 11 | 11 / 11 |  | same |
| 377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2354 / 2354 | same |
| 378 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2354 / 2354 | same |
| 380 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2354 / 2354 | same |
| 386 | Harnessimp: rngseed 140110 | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: load mob 10449 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: string char lawyer name foe lawyer | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Brawlo: kill foe | 1 (prompt) / 1 (prompt) |  | same |
| 390 | step 11 | 11 / 11 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 246 / 246 | same |
| 392 | step 11 | 11 / 11 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 344 / 344 | same |
| 394 | step 11 | 11 / 11 |  | same |
| 395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 434 / 434 | same |
| 396 | step 11 | 11 / 11 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 532 / 532 | same |
| 398 | step 11 | 11 / 11 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 532 / 532 | same |
| 400 | step 11 | 11 / 11 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 632 / 632 | same |
| 402 | step 11 | 11 / 11 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 734 / 734 | same |
| 404 | step 11 | 11 / 11 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 836 / 836 | same |
| 406 | step 11 | 11 / 11 |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 836 / 836 | same |
| 408 | step 11 | 11 / 11 |  | same |
| 409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 932 / 932 | same |
| 410 | step 11 | 11 / 11 |  | same |
| 411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1033 / 1033 | same |
| 412 | step 11 | 11 / 11 |  | same |
| 413 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1128 / 1128 | same |
| 414 | step 11 | 11 / 11 |  | same |
| 415 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1128 / 1128 | same |
| 416 | step 11 | 11 / 11 |  | same |
| 417 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1233 / 1233 | same |
| 418 | step 11 | 11 / 11 |  | same |
| 419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1343 / 1343 | same |
| 420 | step 11 | 11 / 11 |  | same |
| 421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1437 / 1437 | same |
| 422 | step 11 | 11 / 11 |  | same |
| 423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1437 / 1437 | same |
| 424 | step 11 | 11 / 11 |  | same |
| 425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1549 / 1549 | same |
| 426 | step 11 | 11 / 11 |  | same |
| 427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1648 / 1648 | same |
| 428 | step 11 | 11 / 11 |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1751 / 1751 | same |
| 430 | step 11 | 11 / 11 |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1751 / 1751 | same |
| 432 | step 11 | 11 / 11 |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1857 / 1857 | same |
| 434 | step 11 | 11 / 11 |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1954 / 1954 | same |
| 436 | step 11 | 11 / 11 |  | same |
| 437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2059 / 2059 | same |
| 438 | step 11 | 11 / 11 |  | same |
| 439 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2059 / 2059 | same |
| 440 | step 11 | 11 / 11 |  | same |
| 441 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2170 / 2170 | same |
| 442 | step 11 | 11 / 11 |  | same |
| 443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2272 / 2272 | same |
| 444 | step 11 | 11 / 11 |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2368 / 2368 | same |
| 446 | step 11 | 11 / 11 |  | same |
| 447 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2368 / 2368 | same |
| 448 | step 11 | 11 / 11 |  | same |
| 449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2475 / 2475 | same |
| 450 | Harnessimp: peace | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2475 / 2475 | same |
| 452 | Harnessimp: restore Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Brawlo: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: purge foe | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: stat char Brawlo | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2833 / 2833 | same |
| 458 | Brawlo: score | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Brawlo: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 460 | final drain | 119 / 119 |  | same |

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

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 133: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1062, port 1062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 135: `Harnessimp: restore Brawlo`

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

### Step 136: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 137: `Harnessimp: purge`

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

### Step 138: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 139: `Harnessimp: stat char Brawlo`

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

### Step 140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1330, port 1330.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 141: `Harnessimp: rngseed 140104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140104.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 142: `Harnessimp: load mob 3093`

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

### Step 143: `Harnessimp: string char rottweiler name foe rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Brawlo: kill foe`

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

### Step 145: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes Brawlo.
The rottweiler's bite misses Brawlo.
Brawlo's slash misses the rottweiler.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes you.
That really did HURT!
The rottweiler's bite misses you.
Your slash misses the rottweiler.
The rottweiler is in excellent condition.

<<14>>
```

</details>

### Step 146: `Harnessimp: rngstat`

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

### Step 147: `step 11`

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

<<8>>
```

</details>

### Step 148: `Harnessimp: rngstat`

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

### Step 149: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes Brawlo.
The rottweiler's bite grazes Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.

<<20>>
```

</details>

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The rottweiler's bite grazes you.
That really did HURT!
You sure are BLEEDING!
The rottweiler's bite grazes you.
You are incapacitated and will slowly die, if not aided.

<<-4>>
```

</details>

### Step 150: `Harnessimp: rngstat`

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

### Step 151: `step 11`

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

### Step 152: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 170, port 170.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 153: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 154: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 170, port 170.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 155: `Harnessimp: transfer Brawlo`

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

### Step 156: `Harnessimp: restore Brawlo`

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

### Step 157: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 158: `Brawlo: stand`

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

### Step 159: `Brawlo: look in corpse`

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

### Step 160: `Brawlo: get all corpse`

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

### Step 161: `Brawlo: sacrifice corpse`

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

### Step 162: `Brawlo: wear all`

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

### Step 163: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 164: `Harnessimp: purge`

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

### Step 165: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 166: `Harnessimp: stat char Brawlo`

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

### Step 167: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 527, port 527.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 168: `Harnessimp: rngseed 140105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140105.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 169: `Harnessimp: load mob 3060`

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

### Step 170: `Harnessimp: string char cityguard name foe cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 171: `Harnessimp: load obj 3024`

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

### Step 172: `Harnessimp: give mace foe`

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

### Step 173: `Harnessimp: force foe wield mace`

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

### Step 174: `Brawlo: kill foe`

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

### Step 175: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
That really did HURT!
The cityguard parries your attack.
The cityguard is in excellent condition.

<<8>>
```

</details>

### Step 176: `Harnessimp: rngstat`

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

### Step 177: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits Brawlo.
Brawlo is incapacitated and will slowly die, if not aided.
The cityguard's pound mauls Brawlo.
Brawlo is DEAD!!
You hear Brawlo's death cry.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard's pound hits you.
You are incapacitated and will slowly die, if not aided.
You have been KILLED!!


<<1>>
```

</details>

### Step 178: `Harnessimp: rngstat`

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

### Step 179: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 180: `Harnessimp: rngstat`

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

### Step 181: `Harnessimp: transfer Brawlo`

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

### Step 182: `Harnessimp: restore Brawlo`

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

### Step 183: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 184: `Brawlo: stand`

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

### Step 185: `Brawlo: look in corpse`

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

### Step 186: `Brawlo: get all corpse`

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

### Step 187: `Brawlo: sacrifice corpse`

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

### Step 188: `Brawlo: wear all`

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

### Step 189: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 190: `Harnessimp: purge`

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

### Step 191: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 192: `Harnessimp: stat char Brawlo`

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

### Step 193: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 610, port 610.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 194: `Harnessimp: rngseed 140106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140106.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 195: `Harnessimp: load mob 3161`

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

### Step 196: `Harnessimp: string char lister name foe lister`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 197: `Brawlo: kill foe`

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

### Step 198: `step 11`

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

### Step 199: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 200: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 201: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 141, port 141.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 202: `Harnessimp: transfer Brawlo`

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

### Step 203: `Harnessimp: restore Brawlo`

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

### Step 204: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 205: `Brawlo: stand`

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

### Step 206: `Brawlo: look in corpse`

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

### Step 207: `Brawlo: get all corpse`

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

### Step 208: `Brawlo: sacrifice corpse`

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

### Step 209: `Brawlo: wear all`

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

### Step 210: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 211: `Harnessimp: purge`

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

### Step 212: `Harnessimp: purge foe`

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

### Step 213: `Harnessimp: stat char Brawlo`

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

### Step 214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 248, port 248.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 215: `Harnessimp: rngseed 140107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140107.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Harnessimp: load mob 3027`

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

### Step 217: `Harnessimp: string char knight name foe knight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: load obj 3029`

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

### Step 219: `Harnessimp: give flail foe`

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

### Step 220: `Harnessimp: force foe wield flail`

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

### Step 221: `Brawlo: kill foe`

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

### Step 222: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The knight's pound mauls Brawlo.
Brawlo is stunned, but will probably recover.
The knight's pound mauls Brawlo.
Brawlo is DEAD!!
Brawlo's head is shattered, and his brains splash all over you.

<<20>>
```

</details>

#### Brawlo

Same on both (7 lines).

<details><summary>output</summary>

```text

The knight's pound mauls you.
You are stunned, but will probably recover.
You have been KILLED!!


<<1>>
```

</details>

### Step 223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 113, port 113.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 224: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 113, port 113.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 226: `Harnessimp: transfer Brawlo`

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
     The splattered brains of Brawlo are lying here.
A knight is guarding the entrance.
Harnessimp the Swordpupil is here.

<<1>>
```

</details>

### Step 227: `Harnessimp: restore Brawlo`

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

### Step 228: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 229: `Brawlo: stand`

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

### Step 230: `Brawlo: look in corpse`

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

### Step 231: `Brawlo: get all corpse`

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

### Step 232: `Brawlo: sacrifice corpse`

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

### Step 233: `Brawlo: wear all`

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

### Step 234: `Brawlo: wield sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not have that item.

<<20>>
```

</details>

### Step 235: `Harnessimp: purge`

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

### Step 236: `Harnessimp: purge foe`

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

### Step 237: `Harnessimp: stat char Brawlo`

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

### Step 238: `Harnessimp: rngstat`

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

### Step 239: `Harnessimp: rngseed 140108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 240: `Harnessimp: load mob 9011`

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

### Step 241: `Harnessimp: string char primus name foe primus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Nah... You feel too relaxed...

<<1>>
```

</details>

### Step 243: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 244: `Harnessimp: rngstat`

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

### Step 245: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 246: `Harnessimp: rngstat`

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

### Step 247: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 248: `Harnessimp: rngstat`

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

### Step 249: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 250: `Harnessimp: rngstat`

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

### Step 251: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 252: `Harnessimp: rngstat`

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

### Step 253: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 254: `Harnessimp: rngstat`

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

### Step 255: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 503, port 503.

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

No output.

### Step 258: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 604, port 604.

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

No output.

### Step 260: `Harnessimp: rngstat`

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

### Step 261: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 262: `Harnessimp: rngstat`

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

### Step 263: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 264: `Harnessimp: rngstat`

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

### Step 265: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus eugzagz'.

<<1>>
```

</details>

### Step 266: `Harnessimp: rngstat`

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

### Step 267: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the word 'candusima'.
You feel fully refreshed!

<<1>>
```

</details>

### Step 268: `Harnessimp: rngstat`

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

### Step 269: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 270: `Harnessimp: rngstat`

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

### Step 271: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 272: `Harnessimp: rngstat`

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

### Step 273: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 274: `Harnessimp: rngstat`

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

### Step 275: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1305, port 1305.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 277: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 278: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1305, port 1305.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 279: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 280: `Harnessimp: rngstat`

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

### Step 281: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus sausabru'.

<<8>>
```

</details>

### Step 282: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1497, port 1497.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 283: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.
You feel someone protecting you.

<<8>>
```

</details>

### Step 284: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1604, port 1604.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 285: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1604, port 1604.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 287: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 288: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1703, port 1703.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 289: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1810, port 1810.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 291: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 292: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1908, port 1908.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 293: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 294: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1908, port 1908.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 295: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2007, port 2007.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 297: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus noselacri'.

<<8>>
```

</details>

### Step 298: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2107, port 2107.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 299: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2209, port 2209.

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

No output.

### Step 302: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2209, port 2209.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 303: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2304, port 2304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 305: `Harnessimp: restore Brawlo`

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

### Step 306: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 307: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 308: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 309: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 12  Exp: 1077
Armor: pierce: 80  bash: 80  slash: 80  magic: 80
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: resting  Wimpy: 0
Fighting: (none)
Thirst: 44  Hunger: 44  Full: 40  Drunk: 0
Carry number: 0  Carry weight: 0
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'armor' modifies armor class by -20 for 24 hours with bits none, level 40.

<<20>>
```

</details>

### Step 310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2555, port 2555.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 311: `Harnessimp: rngseed 140109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140109.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 312: `Harnessimp: load mob 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 313: `Harnessimp: string char hassan name foe hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 314: `Harnessimp: load obj 3026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 315: `Harnessimp: give battle foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a battle axe to Hassan.

<<20>>
```

</details>

### Step 316: `Harnessimp: force foe wield battle`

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

### Step 317: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Nah... You feel too relaxed...

<<20>>
```

</details>

### Step 318: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.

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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<20>>
```

</details>

### Step 321: `Harnessimp: rngstat`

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

### Step 322: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 323: `Harnessimp: rngstat`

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

### Step 324: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 325: `Harnessimp: rngstat`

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

### Step 326: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus sausabru'.

<<20>>
```

</details>

### Step 327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 382, port 382.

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

No output.

### Step 329: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 487, port 487.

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

No output.

### Step 331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 592, port 592.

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

No output.

### Step 333: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 592, port 592.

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

No output.

### Step 335: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 694, port 694.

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

No output.

### Step 337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 804, port 804.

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

No output.

### Step 339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 894, port 894.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 340: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 894, port 894.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 342: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (5 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus dies'.
You feel better!

<<20>>
```

</details>

### Step 343: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 998, port 998.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 344: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1113, port 1113.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 346: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<20>>
```

</details>

### Step 347: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1220, port 1220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 348: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1220, port 1220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 350: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 351: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1321, port 1321.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 352: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 353: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1429, port 1429.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 354: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the word 'abrazak'.

<<20>>
```

</details>

### Step 355: `Harnessimp: rngstat`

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

### Step 356: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 357: `Harnessimp: rngstat`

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

### Step 358: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1641, port 1641.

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

No output.

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1736, port 1736.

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

No output.

### Step 363: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1840, port 1840.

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

No output.

### Step 365: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1840, port 1840.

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

No output.

### Step 367: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1943, port 1943.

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

No output.

### Step 369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2051, port 2051.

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

No output.

### Step 371: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2156, port 2156.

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

No output.

### Step 373: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2156, port 2156.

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

No output.

### Step 375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2256, port 2256.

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

No output.

### Step 377: `Harnessimp: rngstat`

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

### Step 378: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 379: `Harnessimp: rngstat`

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

### Step 380: `Harnessimp: restore Brawlo`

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

### Step 381: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 382: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 383: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 384: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 12  Exp: 1077
Armor: pierce: 80  bash: 80  slash: 80  magic: 80
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: resting  Wimpy: 0
Fighting: (none)
Thirst: 42  Hunger: 42  Full: 36  Drunk: 0
Carry number: 0  Carry weight: 0
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'armor' modifies armor class by -20 for 22 hours with bits none, level 40.

<<20>>
```

</details>

### Step 385: `Harnessimp: rngstat`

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

### Step 386: `Harnessimp: rngseed 140110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140110.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 387: `Harnessimp: load mob 10449`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 388: `Harnessimp: string char lawyer name foe lawyer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 389: `Brawlo: kill foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (3 lines).

<details><summary>output</summary>

```text
Nah... You feel too relaxed...

<<20>>
```

</details>

### Step 390: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 246, port 246.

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
RNG calls stock 344, port 344.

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
RNG calls stock 434, port 434.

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
RNG calls stock 532, port 532.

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
RNG calls stock 532, port 532.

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
RNG calls stock 632, port 632.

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
RNG calls stock 734, port 734.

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
RNG calls stock 836, port 836.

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
RNG calls stock 836, port 836.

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
RNG calls stock 932, port 932.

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
RNG calls stock 1033, port 1033.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 412: `step 11`

Passes: stock 11, port 11 (ran 11).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus sausabru'.

<<20>>
```

</details>

### Step 413: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1128, port 1128.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 414: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 415: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1128, port 1128.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 416: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 417: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1233, port 1233.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 418: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1343, port 1343.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 420: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 421: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1437, port 1437.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 422: `step 11`

Passes: stock 11, port 11 (ran 11).

No output.

### Step 423: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1437, port 1437.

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

No output.

### Step 425: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1549, port 1549.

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

No output.

### Step 427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1648, port 1648.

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

No output.

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1751, port 1751.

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

No output.

### Step 431: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1751, port 1751.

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

No output.

### Step 433: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1857, port 1857.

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

No output.

### Step 435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1954, port 1954.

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

No output.

### Step 437: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2059, port 2059.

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

No output.

### Step 439: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2059, port 2059.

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

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text

The healer utters the words 'judicandus noselacri'.

<<20>>
```

</details>

### Step 441: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2170, port 2170.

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

No output.

### Step 443: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2272, port 2272.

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

No output.

### Step 445: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2368, port 2368.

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

No output.

### Step 447: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2368, port 2368.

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

No output.

### Step 449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2475, port 2475.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 450: `Harnessimp: peace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 451: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2475, port 2475.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 452: `Harnessimp: restore Brawlo`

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

### Step 453: `Brawlo: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 454: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 455: `Harnessimp: purge foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They aren't here.

<<20>>
```

</details>

### Step 456: `Harnessimp: stat char Brawlo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: Brawlo
Vnum: 0  Format: pc  Race: human  Group: 0  Sex: male  Room: 3054
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 20/20  Mana: 100/100  Move: 100/100  Practices: 5
Lv: 1  Class: warrior  Align: 0  Gold: 0  Silver: 12  Exp: 1077
Armor: pierce: 80  bash: 80  slash: 80  magic: 80
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: resting  Wimpy: 0
Fighting: (none)
Thirst: 41  Hunger: 41  Full: 34  Drunk: 0
Carry number: 0  Carry weight: 0
Age: 17  Played: 0  Last Level: 0  Timer: 0
Act: player no_summon
Comm: prompt combine
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description:
Long  description: (none)
Spell: 'armor' modifies armor class by -20 for 21 hours with bits none, level 40.

<<20>>
```

</details>

### Step 457: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2833, port 2833.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 458: `Brawlo: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (17 lines).

<details><summary>output</summary>

```text
You are Brawlo the Swordpupil, level 1, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 20/20 hit, 100/100 mana, 100/100 movement.
You have 5 practices and 3 training sessions.
You are carrying 0/46 items with weight 0/167 pounds.
Str: 16(16)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 1077 exp, and have 0 gold and 12 silver coins.
You need 923 exp to level.
Wimpy set to 0 hit points.
You are resting.
You are defenseless against piercing.
You are defenseless against bashing.
You are defenseless against slashing.
You are defenseless against magic.
You are neutral.

<<20>>
```

</details>

### Step 459: `Brawlo: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Brawlo

Same on both (4 lines).

<details><summary>output</summary>

```text
You are using:
Nothing.

<<20>>
```

</details>

### Step 460: `final drain`

Passes: stock 119, port 119 (ran 119).
The drain ended after 60 passes with no output.

#### Brawlo

Same on both (8 lines).

<details><summary>output</summary>

```text

The healer utters the word 'candusima'.
You feel fully refreshed!

<<20>>
The healer utters the word 'abrazak'.

<<20>>
```

</details>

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
