# Differential run: `idle_mortal`

| | |
|---|---|
| Scenario | `idle_mortal` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git f11840d |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 12 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6 |
| Steps | 2063, 4236 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Idler | 13 / 13 |  | 4 hunks, telnet |
| 7 | Idler: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | Harnessimp: rngseed 1020 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: transfer Idler | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: advance Idler 10 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: set char Harnessimp mana 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: restore Harnessimp | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: set char Idler hp 500 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: set char Idler mana 500 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: set char Idler move 500 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: set char Idler hunger 2 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: set char Idler thirst 3 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: set char Idler drunk 2 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: set obj torch v2 7 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: give torch Idler | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: force Idler hold torch | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: load obj 3153 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: set obj biscuit timer 4 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: drop biscuit | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: set obj bread timer 6 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: give bread Idler | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load obj 3012 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: set obj cinnamon timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: drop cinnamon | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load obj 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: set obj danish timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: drop danish | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: cast sanctuary Idler | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 39 | Harnessimp: cast bless Idler | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 41 | Harnessimp: cast haste Idler | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 43 | Harnessimp: cast 'giant strength' Idler | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 45 | Harnessimp: cast armor Idler | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 47 | Harnessimp: cast calm | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 49 | Harnessimp: load obj 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: cast fireproof lantern | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 52 | Harnessimp: drop lantern | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: load mob 3705 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 769 / 769 | same |
| 56 | Harnessimp: rngseed 1021 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1 / 1 | same |
| 58 | step 3 | 3 / 3 |  | same |
| 59 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5 / 5 | same |
| 60 | step 3 | 3 / 3 |  | same |
| 61 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 94 / 94 | same |
| 62 | step 3 | 3 / 3 |  | same |
| 63 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 64 | step 3 | 3 / 3 |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 66 | step 3 | 3 / 3 |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 106 / 106 | same |
| 68 | step 3 | 3 / 3 |  | same |
| 69 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 201 / 201 | same |
| 70 | step 3 | 3 / 3 |  | same |
| 71 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 205 / 205 | same |
| 72 | step 3 | 3 / 3 |  | same |
| 73 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 209 / 209 | same |
| 74 | step 3 | 3 / 3 |  | same |
| 75 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 213 / 213 | same |
| 76 | step 3 | 3 / 3 |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 303 / 303 | same |
| 78 | step 3 | 3 / 3 |  | same |
| 79 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 307 / 307 | same |
| 80 | step 3 | 3 / 3 |  | same |
| 81 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 311 / 311 | same |
| 82 | step 3 | 3 / 3 |  | same |
| 83 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 315 / 315 | same |
| 84 | step 3 | 3 / 3 |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 412 / 412 | same |
| 86 | step 3 | 3 / 3 |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 416 / 416 | same |
| 88 | step 3 | 3 / 3 |  | same |
| 89 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 420 / 420 | same |
| 90 | step 3 | 3 / 3 |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 424 / 424 | same |
| 92 | step 3 | 3 / 3 |  | same |
| 93 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 550 / 550 | same |
| 94 | step 3 | 3 / 3 |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 554 / 554 | same |
| 96 | step 3 | 3 / 3 |  | same |
| 97 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 558 / 558 | same |
| 98 | step 3 | 3 / 3 |  | same |
| 99 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 562 / 562 | same |
| 100 | step 3 | 3 / 3 |  | same |
| 101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 650 / 650 | same |
| 102 | step 3 | 3 / 3 |  | same |
| 103 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 654 / 654 | same |
| 104 | step 3 | 3 / 3 |  | same |
| 105 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 658 / 658 | same |
| 106 | step 3 | 3 / 3 |  | same |
| 107 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 662 / 662 | same |
| 108 | step 3 | 3 / 3 |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 754 / 754 | same |
| 110 | step 3 | 3 / 3 |  | same |
| 111 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 758 / 758 | same |
| 112 | step 3 | 3 / 3 |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 762 / 762 | same |
| 114 | step 3 | 3 / 3 |  | same |
| 115 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 766 / 766 | same |
| 116 | step 3 | 3 / 3 |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 862 / 862 | same |
| 118 | step 3 | 3 / 3 |  | same |
| 119 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 866 / 866 | same |
| 120 | step 3 | 3 / 3 |  | same |
| 121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 870 / 870 | same |
| 122 | step 3 | 3 / 3 |  | same |
| 123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 874 / 874 | same |
| 124 | step 3 | 3 / 3 |  | same |
| 125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 968 / 968 | same |
| 126 | step 3 | 3 / 3 |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 972 / 972 | same |
| 128 | step 3 | 3 / 3 |  | same |
| 129 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 976 / 976 | same |
| 130 | step 3 | 3 / 3 |  | same |
| 131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 980 / 980 | same |
| 132 | step 3 | 3 / 3 |  | same |
| 133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1079 / 1079 | same |
| 134 | step 3 | 3 / 3 |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1083 / 1083 | same |
| 136 | step 3 | 3 / 3 |  | same |
| 137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1087 / 1087 | same |
| 138 | step 3 | 3 / 3 |  | same |
| 139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1091 / 1091 | same |
| 140 | step 3 | 3 / 3 |  | same |
| 141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1195 / 1195 | same |
| 142 | step 3 | 3 / 3 |  | same |
| 143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1199 / 1199 | same |
| 144 | step 3 | 3 / 3 |  | same |
| 145 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1203 / 1203 | same |
| 146 | step 3 | 3 / 3 |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1207 / 1207 | same |
| 148 | step 3 | 3 / 3 |  | same |
| 149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1304 / 1304 | same |
| 150 | step 3 | 3 / 3 |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1308 / 1308 | same |
| 152 | step 3 | 3 / 3 |  | same |
| 153 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1312 / 1312 | same |
| 154 | step 3 | 3 / 3 |  | same |
| 155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1316 / 1316 | same |
| 156 | step 3 | 3 / 3 |  | same |
| 157 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1408 / 1408 | same |
| 158 | step 3 | 3 / 3 |  | same |
| 159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1412 / 1412 | same |
| 160 | step 3 | 3 / 3 |  | same |
| 161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1416 / 1416 | same |
| 162 | step 3 | 3 / 3 |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1420 / 1420 | same |
| 164 | step 3 | 3 / 3 |  | same |
| 165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1517 / 1517 | same |
| 166 | step 3 | 3 / 3 |  | same |
| 167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1521 / 1521 | same |
| 168 | step 3 | 3 / 3 |  | same |
| 169 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1525 / 1525 | same |
| 170 | step 3 | 3 / 3 |  | same |
| 171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1529 / 1529 | same |
| 172 | step 3 | 3 / 3 |  | same |
| 173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1627 / 1627 | same |
| 174 | step 3 | 3 / 3 |  | same |
| 175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1631 / 1631 | same |
| 176 | step 3 | 3 / 3 |  | same |
| 177 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1635 / 1635 | same |
| 178 | step 3 | 3 / 3 |  | same |
| 179 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1639 / 1639 | same |
| 180 | step 3 | 3 / 3 |  | same |
| 181 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1736 / 1736 | same |
| 182 | step 3 | 3 / 3 |  | same |
| 183 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1740 / 1740 | same |
| 184 | step 3 | 3 / 3 |  | same |
| 185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1744 / 1744 | same |
| 186 | step 3 | 3 / 3 |  | same |
| 187 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1748 / 1748 | same |
| 188 | step 3 | 3 / 3 |  | same |
| 189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1838 / 1838 | same |
| 190 | step 3 | 3 / 3 |  | same |
| 191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1842 / 1842 | same |
| 192 | step 3 | 3 / 3 |  | same |
| 193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1846 / 1846 | same |
| 194 | step 3 | 3 / 3 |  | same |
| 195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1850 / 1850 | same |
| 196 | step 3 | 3 / 3 |  | same |
| 197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1944 / 1944 | same |
| 198 | step 3 | 3 / 3 |  | same |
| 199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1948 / 1948 | same |
| 200 | step 3 | 3 / 3 |  | same |
| 201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1952 / 1952 | same |
| 202 | step 3 | 3 / 3 |  | same |
| 203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1956 / 1956 | same |
| 204 | step 3 | 3 / 3 |  | same |
| 205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2063 / 2063 | same |
| 206 | step 3 | 3 / 3 |  | same |
| 207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2067 / 2067 | same |
| 208 | step 3 | 3 / 3 |  | same |
| 209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2071 / 2071 | same |
| 210 | step 3 | 3 / 3 |  | same |
| 211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2075 / 2075 | same |
| 212 | step 3 | 3 / 3 |  | same |
| 213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2212 / 2212 | same |
| 214 | step 3 | 3 / 3 |  | same |
| 215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2216 / 2216 | same |
| 216 | step 3 | 3 / 3 |  | same |
| 217 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2220 / 2220 | same |
| 218 | step 3 | 3 / 3 |  | same |
| 219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2224 / 2224 | same |
| 220 | step 3 | 3 / 3 |  | same |
| 221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2328 / 2328 | same |
| 222 | step 3 | 3 / 3 |  | same |
| 223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2332 / 2332 | same |
| 224 | step 3 | 3 / 3 |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2336 / 2336 | same |
| 226 | step 3 | 3 / 3 |  | same |
| 227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2340 / 2340 | same |
| 228 | step 3 | 3 / 3 |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2443 / 2443 | same |
| 230 | step 3 | 3 / 3 |  | same |
| 231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2447 / 2447 | same |
| 232 | step 3 | 3 / 3 |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2451 / 2451 | same |
| 234 | step 3 | 3 / 3 |  | same |
| 235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2455 / 2455 | same |
| 236 | step 3 | 3 / 3 |  | same |
| 237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2563 / 2563 | same |
| 238 | step 3 | 3 / 3 |  | same |
| 239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2567 / 2567 | same |
| 240 | step 3 | 3 / 3 |  | same |
| 241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2571 / 2571 | same |
| 242 | step 3 | 3 / 3 |  | same |
| 243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2575 / 2575 | same |
| 244 | step 3 | 3 / 3 |  | same |
| 245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2691 / 2691 | same |
| 246 | step 3 | 3 / 3 |  | same |
| 247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2695 / 2695 | same |
| 248 | step 3 | 3 / 3 |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2699 / 2699 | same |
| 250 | step 3 | 3 / 3 |  | same |
| 251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2703 / 2703 | same |
| 252 | step 3 | 3 / 3 |  | same |
| 253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2803 / 2803 | same |
| 254 | step 3 | 3 / 3 |  | same |
| 255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2807 / 2807 | same |
| 256 | step 3 | 3 / 3 |  | same |
| 257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2811 / 2811 | same |
| 258 | step 3 | 3 / 3 |  | same |
| 259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2815 / 2815 | same |
| 260 | step 3 | 3 / 3 |  | same |
| 261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2914 / 2914 | same |
| 262 | step 3 | 3 / 3 |  | same |
| 263 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2918 / 2918 | same |
| 264 | step 3 | 3 / 3 |  | same |
| 265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2922 / 2922 | same |
| 266 | step 3 | 3 / 3 |  | same |
| 267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2926 / 2926 | same |
| 268 | step 3 | 3 / 3 |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3030 / 3030 | same |
| 270 | step 3 | 3 / 3 |  | same |
| 271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3034 / 3034 | same |
| 272 | step 3 | 3 / 3 |  | same |
| 273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3038 / 3038 | same |
| 274 | step 3 | 3 / 3 |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3042 / 3042 | same |
| 276 | step 3 | 3 / 3 |  | same |
| 277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3143 / 3143 | same |
| 278 | step 3 | 3 / 3 |  | same |
| 279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3147 / 3147 | same |
| 280 | step 3 | 3 / 3 |  | same |
| 281 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3151 / 3151 | same |
| 282 | step 3 | 3 / 3 |  | same |
| 283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3155 / 3155 | same |
| 284 | step 3 | 3 / 3 |  | same |
| 285 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3256 / 3256 | same |
| 286 | step 3 | 3 / 3 |  | same |
| 287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3260 / 3260 | same |
| 288 | step 3 | 3 / 3 |  | same |
| 289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3264 / 3264 | same |
| 290 | step 3 | 3 / 3 |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3268 / 3268 | same |
| 292 | step 3 | 3 / 3 |  | same |
| 293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3363 / 3363 | same |
| 294 | step 3 | 3 / 3 |  | same |
| 295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3367 / 3367 | same |
| 296 | step 3 | 3 / 3 |  | same |
| 297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3371 / 3371 | same |
| 298 | step 3 | 3 / 3 |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3375 / 3375 | same |
| 300 | step 3 | 3 / 3 |  | same |
| 301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3476 / 3476 | same |
| 302 | step 3 | 3 / 3 |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3480 / 3480 | same |
| 304 | step 3 | 3 / 3 |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3484 / 3484 | same |
| 306 | step 3 | 3 / 3 |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3488 / 3488 | same |
| 308 | step 3 | 3 / 3 |  | same |
| 309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3584 / 3584 | same |
| 310 | step 3 | 3 / 3 |  | same |
| 311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3588 / 3588 | same |
| 312 | step 3 | 3 / 3 |  | same |
| 313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3592 / 3592 | same |
| 314 | step 3 | 3 / 3 |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3596 / 3596 | same |
| 316 | step 3 | 3 / 3 |  | same |
| 317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3699 / 3699 | same |
| 318 | step 3 | 3 / 3 |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3703 / 3703 | same |
| 320 | step 3 | 3 / 3 |  | same |
| 321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3707 / 3707 | same |
| 322 | step 3 | 3 / 3 |  | same |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3711 / 3711 | same |
| 324 | step 3 | 3 / 3 |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3810 / 3810 | same |
| 326 | step 3 | 3 / 3 |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3814 / 3814 | same |
| 328 | step 3 | 3 / 3 |  | same |
| 329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3818 / 3818 | same |
| 330 | step 3 | 3 / 3 |  | same |
| 331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3822 / 3822 | same |
| 332 | step 3 | 3 / 3 |  | same |
| 333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3946 / 3946 | same |
| 334 | step 3 | 3 / 3 |  | same |
| 335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3950 / 3950 | same |
| 336 | step 3 | 3 / 3 |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3954 / 3954 | same |
| 338 | step 3 | 3 / 3 |  | same |
| 339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3958 / 3958 | same |
| 340 | step 3 | 3 / 3 |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4063 / 4063 | same |
| 342 | step 3 | 3 / 3 |  | same |
| 343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4067 / 4067 | same |
| 344 | step 3 | 3 / 3 |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4071 / 4071 | same |
| 346 | step 3 | 3 / 3 |  | same |
| 347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4075 / 4075 | same |
| 348 | step 3 | 3 / 3 |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4184 / 4184 | same |
| 350 | step 3 | 3 / 3 |  | same |
| 351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4188 / 4188 | same |
| 352 | step 3 | 3 / 3 |  | same |
| 353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4192 / 4192 | same |
| 354 | step 3 | 3 / 3 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4196 / 4196 | same |
| 356 | step 3 | 3 / 3 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4290 / 4290 | same |
| 358 | step 3 | 3 / 3 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4294 / 4294 | same |
| 360 | step 3 | 3 / 3 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4298 / 4298 | same |
| 362 | step 3 | 3 / 3 |  | same |
| 363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4302 / 4302 | same |
| 364 | step 3 | 3 / 3 |  | same |
| 365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4398 / 4398 | same |
| 366 | step 3 | 3 / 3 |  | same |
| 367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4402 / 4402 | same |
| 368 | step 3 | 3 / 3 |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4406 / 4406 | same |
| 370 | step 3 | 3 / 3 |  | same |
| 371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4410 / 4410 | same |
| 372 | step 3 | 3 / 3 |  | same |
| 373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4506 / 4506 | same |
| 374 | step 3 | 3 / 3 |  | same |
| 375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4510 / 4510 | same |
| 376 | step 3 | 3 / 3 |  | same |
| 377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4514 / 4514 | same |
| 378 | step 3 | 3 / 3 |  | same |
| 379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4518 / 4518 | same |
| 380 | step 3 | 3 / 3 |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4618 / 4618 | same |
| 382 | step 3 | 3 / 3 |  | same |
| 383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4622 / 4622 | same |
| 384 | step 3 | 3 / 3 |  | same |
| 385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4626 / 4626 | same |
| 386 | step 3 | 3 / 3 |  | same |
| 387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4630 / 4630 | same |
| 388 | step 3 | 3 / 3 |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4745 / 4745 | same |
| 390 | step 3 | 3 / 3 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4749 / 4749 | same |
| 392 | step 3 | 3 / 3 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4753 / 4753 | same |
| 394 | step 3 | 3 / 3 |  | same |
| 395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4757 / 4757 | same |
| 396 | step 3 | 3 / 3 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4856 / 4856 | same |
| 398 | step 3 | 3 / 3 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4860 / 4860 | same |
| 400 | step 3 | 3 / 3 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4864 / 4864 | same |
| 402 | step 3 | 3 / 3 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4868 / 4868 | same |
| 404 | step 3 | 3 / 3 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4966 / 4966 | same |
| 406 | step 3 | 3 / 3 |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4970 / 4970 | same |
| 408 | step 3 | 3 / 3 |  | same |
| 409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4974 / 4974 | same |
| 410 | step 3 | 3 / 3 |  | same |
| 411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4978 / 4978 | same |
| 412 | step 3 | 3 / 3 |  | same |
| 413 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5083 / 5083 | same |
| 414 | step 3 | 3 / 3 |  | same |
| 415 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5087 / 5087 | same |
| 416 | step 3 | 3 / 3 |  | same |
| 417 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5091 / 5091 | same |
| 418 | step 3 | 3 / 3 |  | same |
| 419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5095 / 5095 | same |
| 420 | step 3 | 3 / 3 |  | same |
| 421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5204 / 5204 | same |
| 422 | step 3 | 3 / 3 |  | same |
| 423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5208 / 5208 | same |
| 424 | step 3 | 3 / 3 |  | same |
| 425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5212 / 5212 | same |
| 426 | step 3 | 3 / 3 |  | same |
| 427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5216 / 5216 | same |
| 428 | step 3 | 3 / 3 |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5309 / 5309 | same |
| 430 | step 3 | 3 / 3 |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5313 / 5313 | same |
| 432 | step 3 | 3 / 3 |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5317 / 5317 | same |
| 434 | step 3 | 3 / 3 |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5321 / 5321 | same |
| 436 | step 3 | 3 / 3 |  | same |
| 437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5425 / 5425 | same |
| 438 | step 3 | 3 / 3 |  | same |
| 439 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5429 / 5429 | same |
| 440 | step 3 | 3 / 3 |  | same |
| 441 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5433 / 5433 | same |
| 442 | step 3 | 3 / 3 |  | same |
| 443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5437 / 5437 | same |
| 444 | step 3 | 3 / 3 |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5540 / 5540 | same |
| 446 | step 3 | 3 / 3 |  | same |
| 447 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5544 / 5544 | same |
| 448 | step 3 | 3 / 3 |  | same |
| 449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5548 / 5548 | same |
| 450 | step 3 | 3 / 3 |  | same |
| 451 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5552 / 5552 | same |
| 452 | step 3 | 3 / 3 |  | same |
| 453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5698 / 5698 | same |
| 454 | step 3 | 3 / 3 |  | same |
| 455 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5702 / 5702 | same |
| 456 | step 3 | 3 / 3 |  | same |
| 457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5706 / 5706 | same |
| 458 | step 3 | 3 / 3 |  | same |
| 459 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5710 / 5710 | same |
| 460 | step 3 | 3 / 3 |  | same |
| 461 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5809 / 5809 | same |
| 462 | step 3 | 3 / 3 |  | same |
| 463 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5813 / 5813 | same |
| 464 | step 3 | 3 / 3 |  | same |
| 465 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5817 / 5817 | same |
| 466 | step 3 | 3 / 3 |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5821 / 5821 | same |
| 468 | step 3 | 3 / 3 |  | same |
| 469 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5921 / 5921 | same |
| 470 | step 3 | 3 / 3 |  | same |
| 471 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5925 / 5925 | same |
| 472 | step 3 | 3 / 3 |  | same |
| 473 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5929 / 5929 | same |
| 474 | step 3 | 3 / 3 |  | same |
| 475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5933 / 5933 | same |
| 476 | step 3 | 3 / 3 |  | same |
| 477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6032 / 6032 | same |
| 478 | step 3 | 3 / 3 |  | same |
| 479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6036 / 6036 | same |
| 480 | step 3 | 3 / 3 |  | same |
| 481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6040 / 6040 | same |
| 482 | step 3 | 3 / 3 |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6044 / 6044 | same |
| 484 | step 3 | 3 / 3 |  | same |
| 485 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6140 / 6140 | same |
| 486 | step 3 | 3 / 3 |  | same |
| 487 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6144 / 6144 | same |
| 488 | step 3 | 3 / 3 |  | same |
| 489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6148 / 6148 | same |
| 490 | step 3 | 3 / 3 |  | same |
| 491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6152 / 6152 | same |
| 492 | step 3 | 3 / 3 |  | same |
| 493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6260 / 6260 | same |
| 494 | step 3 | 3 / 3 |  | same |
| 495 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6264 / 6264 | same |
| 496 | step 3 | 3 / 3 |  | same |
| 497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6268 / 6268 | same |
| 498 | step 3 | 3 / 3 |  | same |
| 499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6272 / 6272 | same |
| 500 | step 3 | 3 / 3 |  | same |
| 501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6375 / 6375 | same |
| 502 | step 3 | 3 / 3 |  | same |
| 503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6379 / 6379 | same |
| 504 | step 3 | 3 / 3 |  | same |
| 505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6383 / 6383 | same |
| 506 | step 3 | 3 / 3 |  | same |
| 507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6387 / 6387 | same |
| 508 | step 3 | 3 / 3 |  | same |
| 509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6480 / 6480 | same |
| 510 | step 3 | 3 / 3 |  | same |
| 511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6484 / 6484 | same |
| 512 | step 3 | 3 / 3 |  | same |
| 513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6488 / 6488 | same |
| 514 | step 3 | 3 / 3 |  | same |
| 515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6492 / 6492 | same |
| 516 | step 3 | 3 / 3 |  | same |
| 517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6595 / 6595 | same |
| 518 | step 3 | 3 / 3 |  | same |
| 519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6599 / 6599 | same |
| 520 | step 3 | 3 / 3 |  | same |
| 521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6603 / 6603 | same |
| 522 | step 3 | 3 / 3 |  | same |
| 523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6607 / 6607 | same |
| 524 | step 3 | 3 / 3 |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6708 / 6708 | same |
| 526 | step 3 | 3 / 3 |  | same |
| 527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6712 / 6712 | same |
| 528 | step 3 | 3 / 3 |  | same |
| 529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6716 / 6716 | same |
| 530 | step 3 | 3 / 3 |  | same |
| 531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6720 / 6720 | same |
| 532 | step 3 | 3 / 3 |  | same |
| 533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6826 / 6826 | same |
| 534 | step 3 | 3 / 3 |  | same |
| 535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6830 / 6830 | same |
| 536 | step 3 | 3 / 3 |  | same |
| 537 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6834 / 6834 | same |
| 538 | step 3 | 3 / 3 |  | same |
| 539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6838 / 6838 | same |
| 540 | step 3 | 3 / 3 |  | same |
| 541 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6950 / 6950 | same |
| 542 | step 3 | 3 / 3 |  | same |
| 543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6954 / 6954 | same |
| 544 | step 3 | 3 / 3 |  | same |
| 545 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6958 / 6958 | same |
| 546 | step 3 | 3 / 3 |  | same |
| 547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6962 / 6962 | same |
| 548 | step 3 | 3 / 3 |  | same |
| 549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7067 / 7067 | same |
| 550 | step 3 | 3 / 3 |  | same |
| 551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7071 / 7071 | same |
| 552 | step 3 | 3 / 3 |  | same |
| 553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7075 / 7075 | same |
| 554 | step 3 | 3 / 3 |  | same |
| 555 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7079 / 7079 | same |
| 556 | step 3 | 3 / 3 |  | same |
| 557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7182 / 7182 | same |
| 558 | step 3 | 3 / 3 |  | same |
| 559 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7186 / 7186 | same |
| 560 | step 3 | 3 / 3 |  | same |
| 561 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7190 / 7190 | same |
| 562 | step 3 | 3 / 3 |  | same |
| 563 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7194 / 7194 | same |
| 564 | step 3 | 3 / 3 |  | same |
| 565 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7296 / 7296 | same |
| 566 | step 3 | 3 / 3 |  | same |
| 567 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7300 / 7300 | same |
| 568 | step 3 | 3 / 3 |  | same |
| 569 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7304 / 7304 | same |
| 570 | step 3 | 3 / 3 |  | same |
| 571 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7308 / 7308 | same |
| 572 | step 3 | 3 / 3 |  | same |
| 573 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7431 / 7431 | same |
| 574 | step 3 | 3 / 3 |  | same |
| 575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7435 / 7435 | same |
| 576 | step 3 | 3 / 3 |  | same |
| 577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7439 / 7439 | same |
| 578 | step 3 | 3 / 3 |  | same |
| 579 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7443 / 7443 | same |
| 580 | step 3 | 3 / 3 |  | same |
| 581 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7544 / 7544 | same |
| 582 | step 3 | 3 / 3 |  | same |
| 583 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7548 / 7548 | same |
| 584 | step 3 | 3 / 3 |  | same |
| 585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7552 / 7552 | same |
| 586 | step 3 | 3 / 3 |  | same |
| 587 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7556 / 7556 | same |
| 588 | step 3 | 3 / 3 |  | same |
| 589 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7665 / 7665 | same |
| 590 | step 3 | 3 / 3 |  | same |
| 591 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7669 / 7669 | same |
| 592 | step 3 | 3 / 3 |  | same |
| 593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7673 / 7673 | same |
| 594 | step 3 | 3 / 3 |  | same |
| 595 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7677 / 7677 | same |
| 596 | step 3 | 3 / 3 |  | same |
| 597 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7786 / 7786 | same |
| 598 | step 3 | 3 / 3 |  | same |
| 599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7790 / 7790 | same |
| 600 | step 3 | 3 / 3 |  | same |
| 601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7794 / 7794 | same |
| 602 | step 3 | 3 / 3 |  | same |
| 603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7798 / 7798 | same |
| 604 | step 3 | 3 / 3 |  | same |
| 605 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7907 / 7907 | same |
| 606 | step 3 | 3 / 3 |  | same |
| 607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7911 / 7911 | same |
| 608 | step 3 | 3 / 3 |  | same |
| 609 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7915 / 7915 | same |
| 610 | step 3 | 3 / 3 |  | same |
| 611 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7919 / 7919 | same |
| 612 | step 3 | 3 / 3 |  | same |
| 613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8028 / 8028 | same |
| 614 | step 3 | 3 / 3 |  | same |
| 615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8032 / 8032 | same |
| 616 | step 3 | 3 / 3 |  | same |
| 617 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8036 / 8036 | same |
| 618 | step 3 | 3 / 3 |  | same |
| 619 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8040 / 8040 | same |
| 620 | step 3 | 3 / 3 |  | same |
| 621 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8141 / 8141 | same |
| 622 | step 3 | 3 / 3 |  | same |
| 623 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8145 / 8145 | same |
| 624 | step 3 | 3 / 3 |  | same |
| 625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8149 / 8149 | same |
| 626 | step 3 | 3 / 3 |  | same |
| 627 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8153 / 8153 | same |
| 628 | step 3 | 3 / 3 |  | same |
| 629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8269 / 8269 | same |
| 630 | step 3 | 3 / 3 |  | same |
| 631 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8273 / 8273 | same |
| 632 | step 3 | 3 / 3 |  | same |
| 633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8277 / 8277 | same |
| 634 | step 3 | 3 / 3 |  | same |
| 635 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8281 / 8281 | same |
| 636 | step 3 | 3 / 3 |  | same |
| 637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8395 / 8395 | same |
| 638 | step 3 | 3 / 3 |  | same |
| 639 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8399 / 8399 | same |
| 640 | step 3 | 3 / 3 |  | same |
| 641 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8403 / 8403 | same |
| 642 | step 3 | 3 / 3 |  | same |
| 643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8407 / 8407 | same |
| 644 | step 3 | 3 / 3 |  | same |
| 645 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8507 / 8507 | same |
| 646 | step 3 | 3 / 3 |  | same |
| 647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8511 / 8511 | same |
| 648 | step 3 | 3 / 3 |  | same |
| 649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8515 / 8515 | same |
| 650 | step 3 | 3 / 3 |  | same |
| 651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8519 / 8519 | same |
| 652 | step 3 | 3 / 3 |  | same |
| 653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8622 / 8622 | same |
| 654 | step 3 | 3 / 3 |  | same |
| 655 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8626 / 8626 | same |
| 656 | step 3 | 3 / 3 |  | same |
| 657 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8630 / 8630 | same |
| 658 | step 3 | 3 / 3 |  | same |
| 659 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8634 / 8634 | same |
| 660 | step 3 | 3 / 3 |  | same |
| 661 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8724 / 8724 | same |
| 662 | step 3 | 3 / 3 |  | same |
| 663 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8728 / 8728 | same |
| 664 | step 3 | 3 / 3 |  | same |
| 665 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8732 / 8732 | same |
| 666 | step 3 | 3 / 3 |  | same |
| 667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8736 / 8736 | same |
| 668 | step 3 | 3 / 3 |  | same |
| 669 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8840 / 8840 | same |
| 670 | step 3 | 3 / 3 |  | same |
| 671 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8844 / 8844 | same |
| 672 | step 3 | 3 / 3 |  | same |
| 673 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8848 / 8848 | same |
| 674 | step 3 | 3 / 3 |  | same |
| 675 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8852 / 8852 | same |
| 676 | step 3 | 3 / 3 |  | same |
| 677 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8951 / 8951 | same |
| 678 | step 3 | 3 / 3 |  | same |
| 679 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8955 / 8955 | same |
| 680 | step 3 | 3 / 3 |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8959 / 8959 | same |
| 682 | step 3 | 3 / 3 |  | same |
| 683 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8963 / 8963 | same |
| 684 | step 3 | 3 / 3 |  | same |
| 685 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9071 / 9071 | same |
| 686 | step 3 | 3 / 3 |  | same |
| 687 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9075 / 9075 | same |
| 688 | step 3 | 3 / 3 |  | same |
| 689 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9079 / 9079 | same |
| 690 | step 3 | 3 / 3 |  | same |
| 691 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9083 / 9083 | same |
| 692 | step 3 | 3 / 3 |  | same |
| 693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9221 / 9221 | same |
| 694 | step 3 | 3 / 3 |  | same |
| 695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9225 / 9225 | same |
| 696 | step 3 | 3 / 3 |  | same |
| 697 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9229 / 9229 | same |
| 698 | step 3 | 3 / 3 |  | same |
| 699 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9233 / 9233 | same |
| 700 | step 3 | 3 / 3 |  | same |
| 701 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9344 / 9344 | same |
| 702 | step 3 | 3 / 3 |  | same |
| 703 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9348 / 9348 | same |
| 704 | step 3 | 3 / 3 |  | same |
| 705 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9352 / 9352 | same |
| 706 | step 3 | 3 / 3 |  | same |
| 707 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9356 / 9356 | same |
| 708 | step 3 | 3 / 3 |  | same |
| 709 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9470 / 9470 | same |
| 710 | step 3 | 3 / 3 |  | same |
| 711 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9474 / 9474 | same |
| 712 | step 3 | 3 / 3 |  | same |
| 713 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9478 / 9478 | same |
| 714 | step 3 | 3 / 3 |  | same |
| 715 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9482 / 9482 | same |
| 716 | step 3 | 3 / 3 |  | same |
| 717 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9582 / 9582 | same |
| 718 | step 3 | 3 / 3 |  | same |
| 719 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9586 / 9586 | same |
| 720 | step 3 | 3 / 3 |  | same |
| 721 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9590 / 9590 | same |
| 722 | step 3 | 3 / 3 |  | same |
| 723 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9594 / 9594 | same |
| 724 | step 3 | 3 / 3 |  | same |
| 725 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9695 / 9695 | same |
| 726 | step 3 | 3 / 3 |  | same |
| 727 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9699 / 9699 | same |
| 728 | step 3 | 3 / 3 |  | same |
| 729 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9703 / 9703 | same |
| 730 | step 3 | 3 / 3 |  | same |
| 731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9707 / 9707 | same |
| 732 | step 3 | 3 / 3 |  | same |
| 733 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9809 / 9809 | same |
| 734 | step 3 | 3 / 3 |  | same |
| 735 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9813 / 9813 | same |
| 736 | step 3 | 3 / 3 |  | same |
| 737 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9817 / 9817 | same |
| 738 | step 3 | 3 / 3 |  | same |
| 739 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9821 / 9821 | same |
| 740 | step 3 | 3 / 3 |  | same |
| 741 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9932 / 9932 | same |
| 742 | step 3 | 3 / 3 |  | same |
| 743 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9936 / 9936 | same |
| 744 | step 3 | 3 / 3 |  | same |
| 745 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9940 / 9940 | same |
| 746 | step 3 | 3 / 3 |  | same |
| 747 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9944 / 9944 | same |
| 748 | step 3 | 3 / 3 |  | same |
| 749 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10050 / 10050 | same |
| 750 | step 3 | 3 / 3 |  | same |
| 751 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10054 / 10054 | same |
| 752 | step 3 | 3 / 3 |  | same |
| 753 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10058 / 10058 | same |
| 754 | step 3 | 3 / 3 |  | same |
| 755 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10062 / 10062 | same |
| 756 | step 3 | 3 / 3 |  | same |
| 757 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10162 / 10162 | same |
| 758 | step 3 | 3 / 3 |  | same |
| 759 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10166 / 10166 | same |
| 760 | step 3 | 3 / 3 |  | same |
| 761 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10170 / 10170 | same |
| 762 | step 3 | 3 / 3 |  | same |
| 763 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10174 / 10174 | same |
| 764 | step 3 | 3 / 3 |  | same |
| 765 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10288 / 10288 | same |
| 766 | step 3 | 3 / 3 |  | same |
| 767 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10292 / 10292 | same |
| 768 | step 3 | 3 / 3 |  | same |
| 769 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10296 / 10296 | same |
| 770 | step 3 | 3 / 3 |  | same |
| 771 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10300 / 10300 | same |
| 772 | step 3 | 3 / 3 |  | same |
| 773 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10418 / 10418 | same |
| 774 | step 3 | 3 / 3 |  | same |
| 775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10422 / 10422 | same |
| 776 | step 3 | 3 / 3 |  | same |
| 777 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10426 / 10426 | same |
| 778 | step 3 | 3 / 3 |  | same |
| 779 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10430 / 10430 | same |
| 780 | step 3 | 3 / 3 |  | same |
| 781 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10530 / 10530 | same |
| 782 | step 3 | 3 / 3 |  | same |
| 783 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10534 / 10534 | same |
| 784 | step 3 | 3 / 3 |  | same |
| 785 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10538 / 10538 | same |
| 786 | step 3 | 3 / 3 |  | same |
| 787 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10542 / 10542 | same |
| 788 | step 3 | 3 / 3 |  | same |
| 789 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10641 / 10641 | same |
| 790 | step 3 | 3 / 3 |  | same |
| 791 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10645 / 10645 | same |
| 792 | step 3 | 3 / 3 |  | same |
| 793 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10649 / 10649 | same |
| 794 | step 3 | 3 / 3 |  | same |
| 795 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10653 / 10653 | same |
| 796 | step 3 | 3 / 3 |  | same |
| 797 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10753 / 10753 | same |
| 798 | step 3 | 3 / 3 |  | same |
| 799 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10757 / 10757 | same |
| 800 | step 3 | 3 / 3 |  | same |
| 801 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10761 / 10761 | same |
| 802 | step 3 | 3 / 3 |  | same |
| 803 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10765 / 10765 | same |
| 804 | step 3 | 3 / 3 |  | same |
| 805 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10874 / 10874 | same |
| 806 | step 3 | 3 / 3 |  | same |
| 807 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10878 / 10878 | same |
| 808 | step 3 | 3 / 3 |  | same |
| 809 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10882 / 10882 | same |
| 810 | step 3 | 3 / 3 |  | same |
| 811 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10886 / 10886 | same |
| 812 | step 3 | 3 / 3 |  | same |
| 813 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11016 / 11016 | same |
| 814 | step 3 | 3 / 3 |  | same |
| 815 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11020 / 11020 | same |
| 816 | step 3 | 3 / 3 |  | same |
| 817 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11024 / 11024 | same |
| 818 | step 3 | 3 / 3 |  | same |
| 819 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11028 / 11028 | same |
| 820 | step 3 | 3 / 3 |  | same |
| 821 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11128 / 11128 | same |
| 822 | step 3 | 3 / 3 |  | same |
| 823 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11132 / 11132 | same |
| 824 | step 3 | 3 / 3 |  | same |
| 825 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11136 / 11136 | same |
| 826 | step 3 | 3 / 3 |  | same |
| 827 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11140 / 11140 | same |
| 828 | step 3 | 3 / 3 |  | same |
| 829 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11242 / 11242 | same |
| 830 | step 3 | 3 / 3 |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11246 / 11246 | same |
| 832 | step 3 | 3 / 3 |  | same |
| 833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11250 / 11250 | same |
| 834 | step 3 | 3 / 3 |  | same |
| 835 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11254 / 11254 | same |
| 836 | step 3 | 3 / 3 |  | same |
| 837 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11357 / 11357 | same |
| 838 | step 3 | 3 / 3 |  | same |
| 839 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11361 / 11361 | same |
| 840 | step 3 | 3 / 3 |  | same |
| 841 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11365 / 11365 | same |
| 842 | step 3 | 3 / 3 |  | same |
| 843 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11369 / 11369 | same |
| 844 | step 3 | 3 / 3 |  | same |
| 845 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11467 / 11467 | same |
| 846 | step 3 | 3 / 3 |  | same |
| 847 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11471 / 11471 | same |
| 848 | step 3 | 3 / 3 |  | same |
| 849 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11475 / 11475 | same |
| 850 | step 3 | 3 / 3 |  | same |
| 851 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11479 / 11479 | same |
| 852 | step 3 | 3 / 3 |  | same |
| 853 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11587 / 11587 | same |
| 854 | step 3 | 3 / 3 |  | same |
| 855 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11591 / 11591 | same |
| 856 | step 3 | 3 / 3 |  | same |
| 857 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11595 / 11595 | same |
| 858 | step 3 | 3 / 3 |  | same |
| 859 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11599 / 11599 | same |
| 860 | step 3 | 3 / 3 |  | same |
| 861 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11719 / 11719 | same |
| 862 | step 3 | 3 / 3 |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11723 / 11723 | same |
| 864 | step 3 | 3 / 3 |  | same |
| 865 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11727 / 11727 | same |
| 866 | step 3 | 3 / 3 |  | same |
| 867 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11731 / 11731 | same |
| 868 | step 3 | 3 / 3 |  | same |
| 869 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11831 / 11831 | same |
| 870 | step 3 | 3 / 3 |  | same |
| 871 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11835 / 11835 | same |
| 872 | step 3 | 3 / 3 |  | same |
| 873 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11839 / 11839 | same |
| 874 | step 3 | 3 / 3 |  | same |
| 875 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11843 / 11843 | same |
| 876 | step 3 | 3 / 3 |  | same |
| 877 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11953 / 11953 | same |
| 878 | step 3 | 3 / 3 |  | same |
| 879 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11957 / 11957 | same |
| 880 | step 3 | 3 / 3 |  | same |
| 881 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11961 / 11961 | same |
| 882 | step 3 | 3 / 3 |  | same |
| 883 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11965 / 11965 | same |
| 884 | step 3 | 3 / 3 |  | same |
| 885 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12068 / 12068 | same |
| 886 | step 3 | 3 / 3 |  | same |
| 887 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12072 / 12072 | same |
| 888 | step 3 | 3 / 3 |  | same |
| 889 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12076 / 12076 | same |
| 890 | step 3 | 3 / 3 |  | same |
| 891 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12080 / 12080 | same |
| 892 | step 3 | 3 / 3 |  | same |
| 893 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12178 / 12178 | same |
| 894 | step 3 | 3 / 3 |  | same |
| 895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12182 / 12182 | same |
| 896 | step 3 | 3 / 3 |  | same |
| 897 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12186 / 12186 | same |
| 898 | step 3 | 3 / 3 |  | same |
| 899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12190 / 12190 | same |
| 900 | step 3 | 3 / 3 |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12304 / 12304 | same |
| 902 | step 3 | 3 / 3 |  | same |
| 903 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12308 / 12308 | same |
| 904 | step 3 | 3 / 3 |  | same |
| 905 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12312 / 12312 | same |
| 906 | step 3 | 3 / 3 |  | same |
| 907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12316 / 12316 | same |
| 908 | step 3 | 3 / 3 |  | same |
| 909 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12414 / 12414 | same |
| 910 | step 3 | 3 / 3 |  | same |
| 911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12418 / 12418 | same |
| 912 | step 3 | 3 / 3 |  | same |
| 913 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12422 / 12422 | same |
| 914 | step 3 | 3 / 3 |  | same |
| 915 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12426 / 12426 | same |
| 916 | step 3 | 3 / 3 |  | same |
| 917 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12521 / 12521 | same |
| 918 | step 3 | 3 / 3 |  | same |
| 919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12525 / 12525 | same |
| 920 | step 3 | 3 / 3 |  | same |
| 921 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12529 / 12529 | same |
| 922 | step 3 | 3 / 3 |  | same |
| 923 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12533 / 12533 | same |
| 924 | step 3 | 3 / 3 |  | same |
| 925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12638 / 12638 | same |
| 926 | step 3 | 3 / 3 |  | same |
| 927 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12642 / 12642 | same |
| 928 | step 3 | 3 / 3 |  | same |
| 929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12646 / 12646 | same |
| 930 | step 3 | 3 / 3 |  | same |
| 931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12650 / 12650 | same |
| 932 | step 3 | 3 / 3 |  | same |
| 933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12771 / 12771 | same |
| 934 | step 3 | 3 / 3 |  | same |
| 935 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12775 / 12775 | same |
| 936 | step 3 | 3 / 3 |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12779 / 12779 | same |
| 938 | step 3 | 3 / 3 |  | same |
| 939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12783 / 12783 | same |
| 940 | step 3 | 3 / 3 |  | same |
| 941 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12893 / 12893 | same |
| 942 | step 3 | 3 / 3 |  | same |
| 943 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12897 / 12897 | same |
| 944 | step 3 | 3 / 3 |  | same |
| 945 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12901 / 12901 | same |
| 946 | step 3 | 3 / 3 |  | same |
| 947 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12905 / 12905 | same |
| 948 | step 3 | 3 / 3 |  | same |
| 949 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13007 / 13007 | same |
| 950 | step 3 | 3 / 3 |  | same |
| 951 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13011 / 13011 | same |
| 952 | step 3 | 3 / 3 |  | same |
| 953 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13015 / 13015 | same |
| 954 | step 3 | 3 / 3 |  | same |
| 955 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13019 / 13019 | same |
| 956 | step 3 | 3 / 3 |  | same |
| 957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13117 / 13117 | same |
| 958 | step 3 | 3 / 3 |  | same |
| 959 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13121 / 13121 | same |
| 960 | step 3 | 3 / 3 |  | same |
| 961 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13125 / 13125 | same |
| 962 | step 3 | 3 / 3 |  | same |
| 963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13129 / 13129 | same |
| 964 | step 3 | 3 / 3 |  | same |
| 965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13220 / 13220 | same |
| 966 | step 3 | 3 / 3 |  | same |
| 967 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13224 / 13224 | same |
| 968 | step 3 | 3 / 3 |  | same |
| 969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13228 / 13228 | same |
| 970 | step 3 | 3 / 3 |  | same |
| 971 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13232 / 13232 | same |
| 972 | step 3 | 3 / 3 |  | same |
| 973 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13341 / 13341 | same |
| 974 | step 3 | 3 / 3 |  | same |
| 975 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13345 / 13345 | same |
| 976 | step 3 | 3 / 3 |  | same |
| 977 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13349 / 13349 | same |
| 978 | step 3 | 3 / 3 |  | same |
| 979 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13353 / 13353 | same |
| 980 | step 3 | 3 / 3 |  | same |
| 981 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13453 / 13453 | same |
| 982 | step 3 | 3 / 3 |  | same |
| 983 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13457 / 13457 | same |
| 984 | step 3 | 3 / 3 |  | same |
| 985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13461 / 13461 | same |
| 986 | step 3 | 3 / 3 |  | same |
| 987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13465 / 13465 | same |
| 988 | step 3 | 3 / 3 |  | same |
| 989 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13563 / 13563 | same |
| 990 | step 3 | 3 / 3 |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13567 / 13567 | same |
| 992 | step 3 | 3 / 3 |  | same |
| 993 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13571 / 13571 | same |
| 994 | step 3 | 3 / 3 |  | same |
| 995 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13575 / 13575 | same |
| 996 | step 3 | 3 / 3 |  | same |
| 997 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13677 / 13677 | same |
| 998 | step 3 | 3 / 3 |  | same |
| 999 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13681 / 13681 | same |
| 1000 | step 3 | 3 / 3 |  | same |
| 1001 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13685 / 13685 | same |
| 1002 | step 3 | 3 / 3 |  | same |
| 1003 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13689 / 13689 | same |
| 1004 | step 3 | 3 / 3 |  | same |
| 1005 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13789 / 13789 | same |
| 1006 | step 3 | 3 / 3 |  | same |
| 1007 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13793 / 13793 | same |
| 1008 | step 3 | 3 / 3 |  | same |
| 1009 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13797 / 13797 | same |
| 1010 | step 3 | 3 / 3 |  | same |
| 1011 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13801 / 13801 | same |
| 1012 | step 3 | 3 / 3 |  | same |
| 1013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13906 / 13906 | same |
| 1014 | step 3 | 3 / 3 |  | same |
| 1015 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13910 / 13910 | same |
| 1016 | step 3 | 3 / 3 |  | same |
| 1017 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13914 / 13914 | same |
| 1018 | step 3 | 3 / 3 |  | same |
| 1019 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13918 / 13918 | same |
| 1020 | step 3 | 3 / 3 |  | same |
| 1021 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14022 / 14022 | same |
| 1022 | step 3 | 3 / 3 |  | same |
| 1023 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14026 / 14026 | same |
| 1024 | step 3 | 3 / 3 |  | same |
| 1025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14030 / 14030 | same |
| 1026 | step 3 | 3 / 3 |  | same |
| 1027 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14034 / 14034 | same |
| 1028 | step 3 | 3 / 3 |  | same |
| 1029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14138 / 14138 | same |
| 1030 | step 3 | 3 / 3 |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14142 / 14142 | same |
| 1032 | step 3 | 3 / 3 |  | same |
| 1033 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14146 / 14146 | same |
| 1034 | step 3 | 3 / 3 |  | same |
| 1035 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14150 / 14150 | same |
| 1036 | step 3 | 3 / 3 |  | same |
| 1037 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14258 / 14258 | same |
| 1038 | step 3 | 3 / 3 |  | same |
| 1039 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14262 / 14262 | same |
| 1040 | step 3 | 3 / 3 |  | same |
| 1041 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14266 / 14266 | same |
| 1042 | step 3 | 3 / 3 |  | same |
| 1043 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14270 / 14270 | same |
| 1044 | step 3 | 3 / 3 |  | same |
| 1045 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14379 / 14379 | same |
| 1046 | step 3 | 3 / 3 |  | same |
| 1047 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14383 / 14383 | same |
| 1048 | step 3 | 3 / 3 |  | same |
| 1049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14387 / 14387 | same |
| 1050 | step 3 | 3 / 3 |  | same |
| 1051 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14391 / 14391 | same |
| 1052 | step 3 | 3 / 3 |  | same |
| 1053 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14516 / 14516 | same |
| 1054 | step 3 | 3 / 3 |  | same |
| 1055 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14520 / 14520 | same |
| 1056 | step 3 | 3 / 3 |  | same |
| 1057 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14524 / 14524 | same |
| 1058 | step 3 | 3 / 3 |  | same |
| 1059 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14528 / 14528 | same |
| 1060 | step 3 | 3 / 3 |  | same |
| 1061 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14635 / 14635 | same |
| 1062 | step 3 | 3 / 3 |  | same |
| 1063 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14639 / 14639 | same |
| 1064 | step 3 | 3 / 3 |  | same |
| 1065 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14643 / 14643 | same |
| 1066 | step 3 | 3 / 3 |  | same |
| 1067 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14647 / 14647 | same |
| 1068 | step 3 | 3 / 3 |  | same |
| 1069 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14755 / 14755 | same |
| 1070 | step 3 | 3 / 3 |  | same |
| 1071 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14759 / 14759 | same |
| 1072 | step 3 | 3 / 3 |  | same |
| 1073 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14763 / 14763 | same |
| 1074 | step 3 | 3 / 3 |  | same |
| 1075 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14767 / 14767 | same |
| 1076 | step 3 | 3 / 3 |  | same |
| 1077 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14883 / 14883 | same |
| 1078 | step 3 | 3 / 3 |  | same |
| 1079 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14887 / 14887 | same |
| 1080 | step 3 | 3 / 3 |  | same |
| 1081 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14891 / 14891 | same |
| 1082 | step 3 | 3 / 3 |  | same |
| 1083 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14895 / 14895 | same |
| 1084 | step 3 | 3 / 3 |  | same |
| 1085 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15001 / 15001 | same |
| 1086 | step 3 | 3 / 3 |  | same |
| 1087 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15005 / 15005 | same |
| 1088 | step 3 | 3 / 3 |  | same |
| 1089 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15009 / 15009 | same |
| 1090 | step 3 | 3 / 3 |  | same |
| 1091 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15013 / 15013 | same |
| 1092 | step 3 | 3 / 3 |  | same |
| 1093 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15117 / 15117 | same |
| 1094 | step 3 | 3 / 3 |  | same |
| 1095 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15121 / 15121 | same |
| 1096 | step 3 | 3 / 3 |  | same |
| 1097 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15125 / 15125 | same |
| 1098 | step 3 | 3 / 3 |  | same |
| 1099 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15129 / 15129 | same |
| 1100 | step 3 | 3 / 3 |  | same |
| 1101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15231 / 15231 | same |
| 1102 | step 3 | 3 / 3 |  | same |
| 1103 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15235 / 15235 | same |
| 1104 | step 3 | 3 / 3 |  | same |
| 1105 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15239 / 15239 | same |
| 1106 | step 3 | 3 / 3 |  | same |
| 1107 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15243 / 15243 | same |
| 1108 | step 3 | 3 / 3 |  | same |
| 1109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15348 / 15348 | same |
| 1110 | step 3 | 3 / 3 |  | same |
| 1111 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15352 / 15352 | same |
| 1112 | step 3 | 3 / 3 |  | same |
| 1113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15356 / 15356 | same |
| 1114 | step 3 | 3 / 3 |  | same |
| 1115 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15360 / 15360 | same |
| 1116 | step 3 | 3 / 3 |  | same |
| 1117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15464 / 15464 | same |
| 1118 | step 3 | 3 / 3 |  | same |
| 1119 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15468 / 15468 | same |
| 1120 | step 3 | 3 / 3 |  | same |
| 1121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15472 / 15472 | same |
| 1122 | step 3 | 3 / 3 |  | same |
| 1123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15476 / 15476 | same |
| 1124 | step 3 | 3 / 3 |  | same |
| 1125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15582 / 15582 | same |
| 1126 | step 3 | 3 / 3 |  | same |
| 1127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15586 / 15586 | same |
| 1128 | step 3 | 3 / 3 |  | same |
| 1129 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15590 / 15590 | same |
| 1130 | step 3 | 3 / 3 |  | same |
| 1131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15594 / 15594 | same |
| 1132 | step 3 | 3 / 3 |  | same |
| 1133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15692 / 15692 | same |
| 1134 | step 3 | 3 / 3 |  | same |
| 1135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15696 / 15696 | same |
| 1136 | step 3 | 3 / 3 |  | same |
| 1137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15700 / 15700 | same |
| 1138 | step 3 | 3 / 3 |  | same |
| 1139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15704 / 15704 | same |
| 1140 | step 3 | 3 / 3 |  | same |
| 1141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15809 / 15809 | same |
| 1142 | step 3 | 3 / 3 |  | same |
| 1143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15813 / 15813 | same |
| 1144 | step 3 | 3 / 3 |  | same |
| 1145 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15817 / 15817 | same |
| 1146 | step 3 | 3 / 3 |  | same |
| 1147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15821 / 15821 | same |
| 1148 | step 3 | 3 / 3 |  | same |
| 1149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15927 / 15927 | same |
| 1150 | step 3 | 3 / 3 |  | same |
| 1151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15931 / 15931 | same |
| 1152 | step 3 | 3 / 3 |  | same |
| 1153 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15935 / 15935 | same |
| 1154 | step 3 | 3 / 3 |  | same |
| 1155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15939 / 15939 | same |
| 1156 | step 3 | 3 / 3 |  | same |
| 1157 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16039 / 16039 | same |
| 1158 | step 3 | 3 / 3 |  | same |
| 1159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16043 / 16043 | same |
| 1160 | step 3 | 3 / 3 |  | same |
| 1161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16047 / 16047 | same |
| 1162 | step 3 | 3 / 3 |  | same |
| 1163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16051 / 16051 | same |
| 1164 | step 3 | 3 / 3 |  | same |
| 1165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16158 / 16158 | same |
| 1166 | step 3 | 3 / 3 |  | same |
| 1167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16162 / 16162 | same |
| 1168 | step 3 | 3 / 3 |  | same |
| 1169 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16166 / 16166 | same |
| 1170 | step 3 | 3 / 3 |  | same |
| 1171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16170 / 16170 | same |
| 1172 | step 3 | 3 / 3 |  | same |
| 1173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16294 / 16294 | same |
| 1174 | step 3 | 3 / 3 |  | same |
| 1175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16298 / 16298 | same |
| 1176 | step 3 | 3 / 3 |  | same |
| 1177 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16302 / 16302 | same |
| 1178 | step 3 | 3 / 3 |  | same |
| 1179 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16306 / 16306 | same |
| 1180 | step 3 | 3 / 3 |  | same |
| 1181 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16414 / 16414 | same |
| 1182 | step 3 | 3 / 3 |  | same |
| 1183 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16418 / 16418 | same |
| 1184 | step 3 | 3 / 3 |  | same |
| 1185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16422 / 16422 | same |
| 1186 | step 3 | 3 / 3 |  | same |
| 1187 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16426 / 16426 | same |
| 1188 | step 3 | 3 / 3 |  | same |
| 1189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16526 / 16526 | same |
| 1190 | step 3 | 3 / 3 |  | same |
| 1191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16530 / 16530 | same |
| 1192 | step 3 | 3 / 3 |  | same |
| 1193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16534 / 16534 | same |
| 1194 | step 3 | 3 / 3 |  | same |
| 1195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16538 / 16538 | same |
| 1196 | step 3 | 3 / 3 |  | same |
| 1197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16643 / 16643 | same |
| 1198 | step 3 | 3 / 3 |  | same |
| 1199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16647 / 16647 | same |
| 1200 | step 3 | 3 / 3 |  | same |
| 1201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16651 / 16651 | same |
| 1202 | step 3 | 3 / 3 |  | same |
| 1203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16655 / 16655 | same |
| 1204 | step 3 | 3 / 3 |  | same |
| 1205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16760 / 16760 | same |
| 1206 | step 3 | 3 / 3 |  | same |
| 1207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16764 / 16764 | same |
| 1208 | step 3 | 3 / 3 |  | same |
| 1209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16768 / 16768 | same |
| 1210 | step 3 | 3 / 3 |  | same |
| 1211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16772 / 16772 | same |
| 1212 | step 3 | 3 / 3 |  | same |
| 1213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16866 / 16866 | same |
| 1214 | step 3 | 3 / 3 |  | same |
| 1215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16870 / 16870 | same |
| 1216 | step 3 | 3 / 3 |  | same |
| 1217 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16874 / 16874 | same |
| 1218 | step 3 | 3 / 3 |  | same |
| 1219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16878 / 16878 | same |
| 1220 | step 3 | 3 / 3 |  | same |
| 1221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16981 / 16981 | same |
| 1222 | step 3 | 3 / 3 |  | same |
| 1223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16985 / 16985 | same |
| 1224 | step 3 | 3 / 3 |  | same |
| 1225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16989 / 16989 | same |
| 1226 | step 3 | 3 / 3 |  | same |
| 1227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16993 / 16993 | same |
| 1228 | step 3 | 3 / 3 |  | same |
| 1229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17088 / 17088 | same |
| 1230 | step 3 | 3 / 3 |  | same |
| 1231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17092 / 17092 | same |
| 1232 | step 3 | 3 / 3 |  | same |
| 1233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17096 / 17096 | same |
| 1234 | step 3 | 3 / 3 |  | same |
| 1235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17100 / 17100 | same |
| 1236 | step 3 | 3 / 3 |  | same |
| 1237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17199 / 17199 | same |
| 1238 | step 3 | 3 / 3 |  | same |
| 1239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17203 / 17203 | same |
| 1240 | step 3 | 3 / 3 |  | same |
| 1241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17207 / 17207 | same |
| 1242 | step 3 | 3 / 3 |  | same |
| 1243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17211 / 17211 | same |
| 1244 | step 3 | 3 / 3 |  | same |
| 1245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17322 / 17322 | same |
| 1246 | step 3 | 3 / 3 |  | same |
| 1247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17326 / 17326 | same |
| 1248 | step 3 | 3 / 3 |  | same |
| 1249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17330 / 17330 | same |
| 1250 | step 3 | 3 / 3 |  | same |
| 1251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17334 / 17334 | same |
| 1252 | step 3 | 3 / 3 |  | same |
| 1253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17443 / 17443 | same |
| 1254 | step 3 | 3 / 3 |  | same |
| 1255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17447 / 17447 | same |
| 1256 | step 3 | 3 / 3 |  | same |
| 1257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17451 / 17451 | same |
| 1258 | step 3 | 3 / 3 |  | same |
| 1259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17455 / 17455 | same |
| 1260 | step 3 | 3 / 3 |  | same |
| 1261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17561 / 17561 | same |
| 1262 | step 3 | 3 / 3 |  | same |
| 1263 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17565 / 17565 | same |
| 1264 | step 3 | 3 / 3 |  | same |
| 1265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17569 / 17569 | same |
| 1266 | step 3 | 3 / 3 |  | same |
| 1267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17573 / 17573 | same |
| 1268 | step 3 | 3 / 3 |  | same |
| 1269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17675 / 17675 | same |
| 1270 | step 3 | 3 / 3 |  | same |
| 1271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17679 / 17679 | same |
| 1272 | step 3 | 3 / 3 |  | same |
| 1273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17683 / 17683 | same |
| 1274 | step 3 | 3 / 3 |  | same |
| 1275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17687 / 17687 | same |
| 1276 | step 3 | 3 / 3 |  | same |
| 1277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17795 / 17795 | same |
| 1278 | step 3 | 3 / 3 |  | same |
| 1279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17799 / 17799 | same |
| 1280 | step 3 | 3 / 3 |  | same |
| 1281 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17803 / 17803 | same |
| 1282 | step 3 | 3 / 3 |  | same |
| 1283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17807 / 17807 | same |
| 1284 | step 3 | 3 / 3 |  | same |
| 1285 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17909 / 17909 | same |
| 1286 | step 3 | 3 / 3 |  | same |
| 1287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17913 / 17913 | same |
| 1288 | step 3 | 3 / 3 |  | same |
| 1289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17917 / 17917 | same |
| 1290 | step 3 | 3 / 3 |  | same |
| 1291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17921 / 17921 | same |
| 1292 | step 3 | 3 / 3 |  | same |
| 1293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18049 / 18049 | same |
| 1294 | step 3 | 3 / 3 |  | same |
| 1295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18053 / 18053 | same |
| 1296 | step 3 | 3 / 3 |  | same |
| 1297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18057 / 18057 | same |
| 1298 | step 3 | 3 / 3 |  | same |
| 1299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18061 / 18061 | same |
| 1300 | step 3 | 3 / 3 |  | same |
| 1301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18161 / 18161 | same |
| 1302 | step 3 | 3 / 3 |  | same |
| 1303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18165 / 18165 | same |
| 1304 | step 3 | 3 / 3 |  | same |
| 1305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18169 / 18169 | same |
| 1306 | step 3 | 3 / 3 |  | same |
| 1307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18173 / 18173 | same |
| 1308 | step 3 | 3 / 3 |  | same |
| 1309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18271 / 18271 | same |
| 1310 | step 3 | 3 / 3 |  | same |
| 1311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18275 / 18275 | same |
| 1312 | step 3 | 3 / 3 |  | same |
| 1313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18279 / 18279 | same |
| 1314 | step 3 | 3 / 3 |  | same |
| 1315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18283 / 18283 | same |
| 1316 | step 3 | 3 / 3 |  | same |
| 1317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18392 / 18392 | same |
| 1318 | step 3 | 3 / 3 |  | same |
| 1319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18396 / 18396 | same |
| 1320 | step 3 | 3 / 3 |  | same |
| 1321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18400 / 18400 | same |
| 1322 | step 3 | 3 / 3 |  | same |
| 1323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18404 / 18404 | same |
| 1324 | step 3 | 3 / 3 |  | same |
| 1325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18497 / 18497 | same |
| 1326 | step 3 | 3 / 3 |  | same |
| 1327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18501 / 18501 | same |
| 1328 | step 3 | 3 / 3 |  | same |
| 1329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18505 / 18505 | same |
| 1330 | step 3 | 3 / 3 |  | same |
| 1331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18509 / 18509 | same |
| 1332 | step 3 | 3 / 3 |  | same |
| 1333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18610 / 18610 | same |
| 1334 | step 3 | 3 / 3 |  | same |
| 1335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18614 / 18614 | same |
| 1336 | step 3 | 3 / 3 |  | same |
| 1337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18618 / 18618 | same |
| 1338 | step 3 | 3 / 3 |  | same |
| 1339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18622 / 18622 | same |
| 1340 | step 3 | 3 / 3 |  | same |
| 1341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18724 / 18724 | same |
| 1342 | step 3 | 3 / 3 |  | same |
| 1343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18728 / 18728 | same |
| 1344 | step 3 | 3 / 3 |  | same |
| 1345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18732 / 18732 | same |
| 1346 | step 3 | 3 / 3 |  | same |
| 1347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18736 / 18736 | same |
| 1348 | step 3 | 3 / 3 |  | same |
| 1349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18836 / 18836 | same |
| 1350 | step 3 | 3 / 3 |  | same |
| 1351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18840 / 18840 | same |
| 1352 | step 3 | 3 / 3 |  | same |
| 1353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18844 / 18844 | same |
| 1354 | step 3 | 3 / 3 |  | same |
| 1355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18848 / 18848 | same |
| 1356 | step 3 | 3 / 3 |  | same |
| 1357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18949 / 18949 | same |
| 1358 | step 3 | 3 / 3 |  | same |
| 1359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18953 / 18953 | same |
| 1360 | step 3 | 3 / 3 |  | same |
| 1361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18957 / 18957 | same |
| 1362 | step 3 | 3 / 3 |  | same |
| 1363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18961 / 18961 | same |
| 1364 | step 3 | 3 / 3 |  | same |
| 1365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19060 / 19060 | same |
| 1366 | step 3 | 3 / 3 |  | same |
| 1367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19064 / 19064 | same |
| 1368 | step 3 | 3 / 3 |  | same |
| 1369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19068 / 19068 | same |
| 1370 | step 3 | 3 / 3 |  | same |
| 1371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19072 / 19072 | same |
| 1372 | step 3 | 3 / 3 |  | same |
| 1373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19180 / 19180 | same |
| 1374 | step 3 | 3 / 3 |  | same |
| 1375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19184 / 19184 | same |
| 1376 | step 3 | 3 / 3 |  | same |
| 1377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19188 / 19188 | same |
| 1378 | step 3 | 3 / 3 |  | same |
| 1379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19192 / 19192 | same |
| 1380 | step 3 | 3 / 3 |  | same |
| 1381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19293 / 19293 | same |
| 1382 | step 3 | 3 / 3 |  | same |
| 1383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19297 / 19297 | same |
| 1384 | step 3 | 3 / 3 |  | same |
| 1385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19301 / 19301 | same |
| 1386 | step 3 | 3 / 3 |  | same |
| 1387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19305 / 19305 | same |
| 1388 | step 3 | 3 / 3 |  | same |
| 1389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19405 / 19405 | same |
| 1390 | step 3 | 3 / 3 |  | same |
| 1391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19409 / 19409 | same |
| 1392 | step 3 | 3 / 3 |  | same |
| 1393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19413 / 19413 | same |
| 1394 | step 3 | 3 / 3 |  | same |
| 1395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19417 / 19417 | same |
| 1396 | step 3 | 3 / 3 |  | same |
| 1397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19526 / 19526 | same |
| 1398 | step 3 | 3 / 3 |  | same |
| 1399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19530 / 19530 | same |
| 1400 | step 3 | 3 / 3 |  | same |
| 1401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19534 / 19534 | same |
| 1402 | step 3 | 3 / 3 |  | same |
| 1403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19538 / 19538 | same |
| 1404 | step 3 | 3 / 3 |  | same |
| 1405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19648 / 19648 | same |
| 1406 | step 3 | 3 / 3 |  | same |
| 1407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19652 / 19652 | same |
| 1408 | step 3 | 3 / 3 |  | same |
| 1409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19656 / 19656 | same |
| 1410 | step 3 | 3 / 3 |  | same |
| 1411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19660 / 19660 | same |
| 1412 | step 3 | 3 / 3 |  | same |
| 1413 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19779 / 19779 | same |
| 1414 | step 3 | 3 / 3 |  | same |
| 1415 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19779 / 19779 | same |
| 1416 | step 3 | 3 / 3 |  | same |
| 1417 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19779 / 19779 | same |
| 1418 | step 3 | 3 / 3 |  | same |
| 1419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19779 / 19779 | same |
| 1420 | step 3 | 3 / 3 |  | same |
| 1421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19900 / 19900 | same |
| 1422 | step 3 | 3 / 3 |  | same |
| 1423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19900 / 19900 | same |
| 1424 | step 3 | 3 / 3 |  | same |
| 1425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19900 / 19900 | same |
| 1426 | step 3 | 3 / 3 |  | same |
| 1427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19900 / 19900 | same |
| 1428 | step 3 | 3 / 3 |  | same |
| 1429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20002 / 20002 | same |
| 1430 | step 3 | 3 / 3 |  | same |
| 1431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20002 / 20002 | same |
| 1432 | step 3 | 3 / 3 |  | same |
| 1433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20002 / 20002 | same |
| 1434 | step 3 | 3 / 3 |  | same |
| 1435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20002 / 20002 | same |
| 1436 | step 3 | 3 / 3 |  | same |
| 1437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20096 / 20096 | same |
| 1438 | step 3 | 3 / 3 |  | same |
| 1439 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20096 / 20096 | same |
| 1440 | step 3 | 3 / 3 |  | same |
| 1441 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20096 / 20096 | same |
| 1442 | step 3 | 3 / 3 |  | same |
| 1443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20096 / 20096 | same |
| 1444 | step 3 | 3 / 3 |  | same |
| 1445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20194 / 20194 | same |
| 1446 | step 3 | 3 / 3 |  | same |
| 1447 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20194 / 20194 | same |
| 1448 | step 3 | 3 / 3 |  | same |
| 1449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20194 / 20194 | same |
| 1450 | step 3 | 3 / 3 |  | same |
| 1451 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20194 / 20194 | same |
| 1452 | step 3 | 3 / 3 |  | same |
| 1453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20288 / 20288 | same |
| 1454 | step 3 | 3 / 3 |  | same |
| 1455 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20288 / 20288 | same |
| 1456 | step 3 | 3 / 3 |  | same |
| 1457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20288 / 20288 | same |
| 1458 | step 3 | 3 / 3 |  | same |
| 1459 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20288 / 20288 | same |
| 1460 | step 3 | 3 / 3 |  | same |
| 1461 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20382 / 20382 | same |
| 1462 | step 3 | 3 / 3 |  | same |
| 1463 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20382 / 20382 | same |
| 1464 | step 3 | 3 / 3 |  | same |
| 1465 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20382 / 20382 | same |
| 1466 | step 3 | 3 / 3 |  | same |
| 1467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20382 / 20382 | same |
| 1468 | step 3 | 3 / 3 |  | same |
| 1469 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20479 / 20479 | same |
| 1470 | step 3 | 3 / 3 |  | same |
| 1471 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20479 / 20479 | same |
| 1472 | step 3 | 3 / 3 |  | same |
| 1473 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20479 / 20479 | same |
| 1474 | step 3 | 3 / 3 |  | same |
| 1475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20479 / 20479 | same |
| 1476 | step 3 | 3 / 3 |  | same |
| 1477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20575 / 20575 | same |
| 1478 | step 3 | 3 / 3 |  | same |
| 1479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20575 / 20575 | same |
| 1480 | step 3 | 3 / 3 |  | same |
| 1481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20575 / 20575 | same |
| 1482 | step 3 | 3 / 3 |  | same |
| 1483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20575 / 20575 | same |
| 1484 | step 3 | 3 / 3 |  | same |
| 1485 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20674 / 20674 | same |
| 1486 | step 3 | 3 / 3 |  | same |
| 1487 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20674 / 20674 | same |
| 1488 | step 3 | 3 / 3 |  | same |
| 1489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20674 / 20674 | same |
| 1490 | step 3 | 3 / 3 |  | same |
| 1491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20674 / 20674 | same |
| 1492 | step 3 | 3 / 3 |  | same |
| 1493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20771 / 20771 | same |
| 1494 | step 3 | 3 / 3 |  | same |
| 1495 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20771 / 20771 | same |
| 1496 | step 3 | 3 / 3 |  | same |
| 1497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20771 / 20771 | same |
| 1498 | step 3 | 3 / 3 |  | same |
| 1499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20771 / 20771 | same |
| 1500 | step 3 | 3 / 3 |  | same |
| 1501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20879 / 20879 | same |
| 1502 | step 3 | 3 / 3 |  | same |
| 1503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20879 / 20879 | same |
| 1504 | step 3 | 3 / 3 |  | same |
| 1505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20879 / 20879 | same |
| 1506 | step 3 | 3 / 3 |  | same |
| 1507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20879 / 20879 | same |
| 1508 | step 3 | 3 / 3 |  | same |
| 1509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20977 / 20977 | same |
| 1510 | step 3 | 3 / 3 |  | same |
| 1511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20977 / 20977 | same |
| 1512 | step 3 | 3 / 3 |  | same |
| 1513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20977 / 20977 | same |
| 1514 | step 3 | 3 / 3 |  | same |
| 1515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20977 / 20977 | same |
| 1516 | step 3 | 3 / 3 |  | same |
| 1517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21074 / 21074 | same |
| 1518 | step 3 | 3 / 3 |  | same |
| 1519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21074 / 21074 | same |
| 1520 | step 3 | 3 / 3 |  | same |
| 1521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21074 / 21074 | same |
| 1522 | step 3 | 3 / 3 |  | same |
| 1523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21074 / 21074 | same |
| 1524 | step 3 | 3 / 3 |  | same |
| 1525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21167 / 21167 | same |
| 1526 | step 3 | 3 / 3 |  | same |
| 1527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21167 / 21167 | same |
| 1528 | step 3 | 3 / 3 |  | same |
| 1529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21167 / 21167 | same |
| 1530 | step 3 | 3 / 3 |  | same |
| 1531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21167 / 21167 | same |
| 1532 | step 3 | 3 / 3 |  | same |
| 1533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21282 / 21282 | same |
| 1534 | step 3 | 3 / 3 |  | same |
| 1535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21282 / 21282 | same |
| 1536 | step 3 | 3 / 3 |  | same |
| 1537 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21282 / 21282 | same |
| 1538 | step 3 | 3 / 3 |  | same |
| 1539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21282 / 21282 | same |
| 1540 | step 3 | 3 / 3 |  | same |
| 1541 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21381 / 21381 | same |
| 1542 | step 3 | 3 / 3 |  | same |
| 1543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21381 / 21381 | same |
| 1544 | step 3 | 3 / 3 |  | same |
| 1545 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21381 / 21381 | same |
| 1546 | step 3 | 3 / 3 |  | same |
| 1547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21381 / 21381 | same |
| 1548 | step 3 | 3 / 3 |  | same |
| 1549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21476 / 21476 | same |
| 1550 | step 3 | 3 / 3 |  | same |
| 1551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21476 / 21476 | same |
| 1552 | step 3 | 3 / 3 |  | same |
| 1553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21476 / 21476 | same |
| 1554 | step 3 | 3 / 3 |  | same |
| 1555 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21476 / 21476 | same |
| 1556 | step 3 | 3 / 3 |  | same |
| 1557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21574 / 21574 | same |
| 1558 | step 3 | 3 / 3 |  | same |
| 1559 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21574 / 21574 | same |
| 1560 | step 3 | 3 / 3 |  | same |
| 1561 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21574 / 21574 | same |
| 1562 | step 3 | 3 / 3 |  | same |
| 1563 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21574 / 21574 | same |
| 1564 | step 3 | 3 / 3 |  | same |
| 1565 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21671 / 21671 | same |
| 1566 | step 3 | 3 / 3 |  | same |
| 1567 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21671 / 21671 | same |
| 1568 | step 3 | 3 / 3 |  | same |
| 1569 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21671 / 21671 | same |
| 1570 | step 3 | 3 / 3 |  | same |
| 1571 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21671 / 21671 | same |
| 1572 | step 3 | 3 / 3 |  | same |
| 1573 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21766 / 21766 | same |
| 1574 | step 3 | 3 / 3 |  | same |
| 1575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21766 / 21766 | same |
| 1576 | step 3 | 3 / 3 |  | same |
| 1577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21766 / 21766 | same |
| 1578 | step 3 | 3 / 3 |  | same |
| 1579 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21766 / 21766 | same |
| 1580 | step 3 | 3 / 3 |  | same |
| 1581 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21866 / 21866 | same |
| 1582 | step 3 | 3 / 3 |  | same |
| 1583 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21866 / 21866 | same |
| 1584 | step 3 | 3 / 3 |  | same |
| 1585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21866 / 21866 | same |
| 1586 | step 3 | 3 / 3 |  | same |
| 1587 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21866 / 21866 | same |
| 1588 | step 3 | 3 / 3 |  | same |
| 1589 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21966 / 21966 | same |
| 1590 | step 3 | 3 / 3 |  | same |
| 1591 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21966 / 21966 | same |
| 1592 | step 3 | 3 / 3 |  | same |
| 1593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21966 / 21966 | same |
| 1594 | step 3 | 3 / 3 |  | same |
| 1595 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21966 / 21966 | same |
| 1596 | step 3 | 3 / 3 |  | same |
| 1597 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22062 / 22062 | same |
| 1598 | step 3 | 3 / 3 |  | same |
| 1599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22062 / 22062 | same |
| 1600 | step 3 | 3 / 3 |  | same |
| 1601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22062 / 22062 | same |
| 1602 | step 3 | 3 / 3 |  | same |
| 1603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22062 / 22062 | same |
| 1604 | step 3 | 3 / 3 |  | same |
| 1605 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22162 / 22162 | same |
| 1606 | step 3 | 3 / 3 |  | same |
| 1607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22162 / 22162 | same |
| 1608 | step 3 | 3 / 3 |  | same |
| 1609 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22162 / 22162 | same |
| 1610 | step 3 | 3 / 3 |  | same |
| 1611 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22162 / 22162 | same |
| 1612 | step 3 | 3 / 3 |  | same |
| 1613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22257 / 22257 | same |
| 1614 | step 3 | 3 / 3 |  | same |
| 1615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22257 / 22257 | same |
| 1616 | step 3 | 3 / 3 |  | same |
| 1617 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22257 / 22257 | same |
| 1618 | step 3 | 3 / 3 |  | same |
| 1619 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22257 / 22257 | same |
| 1620 | step 3 | 3 / 3 |  | same |
| 1621 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22355 / 22355 | same |
| 1622 | step 3 | 3 / 3 |  | same |
| 1623 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22355 / 22355 | same |
| 1624 | step 3 | 3 / 3 |  | same |
| 1625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22355 / 22355 | same |
| 1626 | step 3 | 3 / 3 |  | same |
| 1627 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22355 / 22355 | same |
| 1628 | step 3 | 3 / 3 |  | same |
| 1629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22455 / 22455 | same |
| 1630 | step 3 | 3 / 3 |  | same |
| 1631 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22455 / 22455 | same |
| 1632 | step 3 | 3 / 3 |  | same |
| 1633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22455 / 22455 | same |
| 1634 | step 3 | 3 / 3 |  | same |
| 1635 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22455 / 22455 | same |
| 1636 | step 3 | 3 / 3 |  | same |
| 1637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22545 / 22545 | same |
| 1638 | step 3 | 3 / 3 |  | same |
| 1639 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22545 / 22545 | same |
| 1640 | step 3 | 3 / 3 |  | same |
| 1641 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22545 / 22545 | same |
| 1642 | step 3 | 3 / 3 |  | same |
| 1643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22545 / 22545 | same |
| 1644 | step 3 | 3 / 3 |  | same |
| 1645 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22647 / 22647 | same |
| 1646 | step 3 | 3 / 3 |  | same |
| 1647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22647 / 22647 | same |
| 1648 | step 3 | 3 / 3 |  | same |
| 1649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22647 / 22647 | same |
| 1650 | step 3 | 3 / 3 |  | same |
| 1651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22647 / 22647 | same |
| 1652 | step 3 | 3 / 3 |  | same |
| 1653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22765 / 22765 | same |
| 1654 | step 3 | 3 / 3 |  | same |
| 1655 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22765 / 22765 | same |
| 1656 | step 3 | 3 / 3 |  | same |
| 1657 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22765 / 22765 | same |
| 1658 | step 3 | 3 / 3 |  | same |
| 1659 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22765 / 22765 | same |
| 1660 | step 3 | 3 / 3 |  | same |
| 1661 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22859 / 22859 | same |
| 1662 | step 3 | 3 / 3 |  | same |
| 1663 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22859 / 22859 | same |
| 1664 | step 3 | 3 / 3 |  | same |
| 1665 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22859 / 22859 | same |
| 1666 | step 3 | 3 / 3 |  | same |
| 1667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22859 / 22859 | same |
| 1668 | step 3 | 3 / 3 |  | same |
| 1669 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22957 / 22957 | same |
| 1670 | step 3 | 3 / 3 |  | same |
| 1671 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22957 / 22957 | same |
| 1672 | step 3 | 3 / 3 |  | same |
| 1673 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22957 / 22957 | same |
| 1674 | step 3 | 3 / 3 |  | same |
| 1675 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22957 / 22957 | same |
| 1676 | step 3 | 3 / 3 |  | same |
| 1677 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23058 / 23058 | same |
| 1678 | step 3 | 3 / 3 |  | same |
| 1679 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23058 / 23058 | same |
| 1680 | step 3 | 3 / 3 |  | same |
| 1681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23058 / 23058 | same |
| 1682 | step 3 | 3 / 3 |  | same |
| 1683 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23058 / 23058 | same |
| 1684 | step 3 | 3 / 3 |  | same |
| 1685 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23154 / 23154 | same |
| 1686 | step 3 | 3 / 3 |  | same |
| 1687 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23154 / 23154 | same |
| 1688 | step 3 | 3 / 3 |  | same |
| 1689 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23154 / 23154 | same |
| 1690 | step 3 | 3 / 3 |  | same |
| 1691 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23154 / 23154 | same |
| 1692 | step 3 | 3 / 3 |  | same |
| 1693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23258 / 23258 | same |
| 1694 | step 3 | 3 / 3 |  | same |
| 1695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23258 / 23258 | same |
| 1696 | step 3 | 3 / 3 |  | same |
| 1697 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23258 / 23258 | same |
| 1698 | step 3 | 3 / 3 |  | same |
| 1699 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23258 / 23258 | same |
| 1700 | step 3 | 3 / 3 |  | same |
| 1701 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23353 / 23353 | same |
| 1702 | step 3 | 3 / 3 |  | same |
| 1703 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23353 / 23353 | same |
| 1704 | step 3 | 3 / 3 |  | same |
| 1705 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23353 / 23353 | same |
| 1706 | step 3 | 3 / 3 |  | same |
| 1707 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23353 / 23353 | same |
| 1708 | step 3 | 3 / 3 |  | same |
| 1709 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23446 / 23446 | same |
| 1710 | step 3 | 3 / 3 |  | same |
| 1711 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23446 / 23446 | same |
| 1712 | step 3 | 3 / 3 |  | same |
| 1713 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23446 / 23446 | same |
| 1714 | step 3 | 3 / 3 |  | same |
| 1715 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23446 / 23446 | same |
| 1716 | step 3 | 3 / 3 |  | same |
| 1717 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23539 / 23539 | same |
| 1718 | step 3 | 3 / 3 |  | same |
| 1719 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23539 / 23539 | same |
| 1720 | step 3 | 3 / 3 |  | same |
| 1721 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23539 / 23539 | same |
| 1722 | step 3 | 3 / 3 |  | same |
| 1723 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23539 / 23539 | same |
| 1724 | step 3 | 3 / 3 |  | same |
| 1725 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23644 / 23644 | same |
| 1726 | step 3 | 3 / 3 |  | same |
| 1727 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23644 / 23644 | same |
| 1728 | step 3 | 3 / 3 |  | same |
| 1729 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23644 / 23644 | same |
| 1730 | step 3 | 3 / 3 |  | same |
| 1731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23644 / 23644 | same |
| 1732 | step 3 | 3 / 3 |  | same |
| 1733 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23761 / 23761 | same |
| 1734 | step 3 | 3 / 3 |  | same |
| 1735 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23761 / 23761 | same |
| 1736 | step 3 | 3 / 3 |  | same |
| 1737 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23761 / 23761 | same |
| 1738 | step 3 | 3 / 3 |  | same |
| 1739 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23761 / 23761 | same |
| 1740 | step 3 | 3 / 3 |  | same |
| 1741 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23859 / 23859 | same |
| 1742 | step 3 | 3 / 3 |  | same |
| 1743 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23859 / 23859 | same |
| 1744 | step 3 | 3 / 3 |  | same |
| 1745 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23859 / 23859 | same |
| 1746 | step 3 | 3 / 3 |  | same |
| 1747 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23859 / 23859 | same |
| 1748 | step 3 | 3 / 3 |  | same |
| 1749 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23958 / 23958 | same |
| 1750 | step 3 | 3 / 3 |  | same |
| 1751 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23958 / 23958 | same |
| 1752 | step 3 | 3 / 3 |  | same |
| 1753 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23958 / 23958 | same |
| 1754 | step 3 | 3 / 3 |  | same |
| 1755 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23958 / 23958 | same |
| 1756 | step 3 | 3 / 3 |  | same |
| 1757 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24057 / 24057 | same |
| 1758 | step 3 | 3 / 3 |  | same |
| 1759 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24057 / 24057 | same |
| 1760 | step 3 | 3 / 3 |  | same |
| 1761 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24057 / 24057 | same |
| 1762 | step 3 | 3 / 3 |  | same |
| 1763 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24057 / 24057 | same |
| 1764 | step 3 | 3 / 3 |  | same |
| 1765 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24159 / 24159 | same |
| 1766 | step 3 | 3 / 3 |  | same |
| 1767 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24159 / 24159 | same |
| 1768 | step 3 | 3 / 3 |  | same |
| 1769 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24159 / 24159 | same |
| 1770 | step 3 | 3 / 3 |  | same |
| 1771 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24159 / 24159 | same |
| 1772 | step 3 | 3 / 3 |  | same |
| 1773 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24278 / 24278 | same |
| 1774 | step 3 | 3 / 3 |  | same |
| 1775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24278 / 24278 | same |
| 1776 | step 3 | 3 / 3 |  | same |
| 1777 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24278 / 24278 | same |
| 1778 | step 3 | 3 / 3 |  | same |
| 1779 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24278 / 24278 | same |
| 1780 | step 3 | 3 / 3 |  | same |
| 1781 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24372 / 24372 | same |
| 1782 | step 3 | 3 / 3 |  | same |
| 1783 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24372 / 24372 | same |
| 1784 | step 3 | 3 / 3 |  | same |
| 1785 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24372 / 24372 | same |
| 1786 | step 3 | 3 / 3 |  | same |
| 1787 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24372 / 24372 | same |
| 1788 | step 3 | 3 / 3 |  | same |
| 1789 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24485 / 24485 | same |
| 1790 | step 3 | 3 / 3 |  | same |
| 1791 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24485 / 24485 | same |
| 1792 | step 3 | 3 / 3 |  | same |
| 1793 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24485 / 24485 | same |
| 1794 | step 3 | 3 / 3 |  | same |
| 1795 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24485 / 24485 | same |
| 1796 | step 3 | 3 / 3 |  | same |
| 1797 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24590 / 24590 | same |
| 1798 | step 3 | 3 / 3 |  | same |
| 1799 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24590 / 24590 | same |
| 1800 | step 3 | 3 / 3 |  | same |
| 1801 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24590 / 24590 | same |
| 1802 | step 3 | 3 / 3 |  | same |
| 1803 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24590 / 24590 | same |
| 1804 | step 3 | 3 / 3 |  | same |
| 1805 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24688 / 24688 | same |
| 1806 | step 3 | 3 / 3 |  | same |
| 1807 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24688 / 24688 | same |
| 1808 | step 3 | 3 / 3 |  | same |
| 1809 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24688 / 24688 | same |
| 1810 | step 3 | 3 / 3 |  | same |
| 1811 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24688 / 24688 | same |
| 1812 | step 3 | 3 / 3 |  | same |
| 1813 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24779 / 24779 | same |
| 1814 | step 3 | 3 / 3 |  | same |
| 1815 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24779 / 24779 | same |
| 1816 | step 3 | 3 / 3 |  | same |
| 1817 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24779 / 24779 | same |
| 1818 | step 3 | 3 / 3 |  | same |
| 1819 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24779 / 24779 | same |
| 1820 | step 3 | 3 / 3 |  | same |
| 1821 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24871 / 24871 | same |
| 1822 | step 3 | 3 / 3 |  | same |
| 1823 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24871 / 24871 | same |
| 1824 | step 3 | 3 / 3 |  | same |
| 1825 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24871 / 24871 | same |
| 1826 | step 3 | 3 / 3 |  | same |
| 1827 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24871 / 24871 | same |
| 1828 | step 3 | 3 / 3 |  | same |
| 1829 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24971 / 24971 | same |
| 1830 | step 3 | 3 / 3 |  | same |
| 1831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24971 / 24971 | same |
| 1832 | step 3 | 3 / 3 |  | same |
| 1833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24971 / 24971 | same |
| 1834 | step 3 | 3 / 3 |  | same |
| 1835 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24971 / 24971 | same |
| 1836 | step 3 | 3 / 3 |  | same |
| 1837 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25066 / 25066 | same |
| 1838 | step 3 | 3 / 3 |  | same |
| 1839 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25066 / 25066 | same |
| 1840 | step 3 | 3 / 3 |  | same |
| 1841 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25066 / 25066 | same |
| 1842 | step 3 | 3 / 3 |  | same |
| 1843 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25066 / 25066 | same |
| 1844 | step 3 | 3 / 3 |  | same |
| 1845 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25161 / 25161 | same |
| 1846 | step 3 | 3 / 3 |  | same |
| 1847 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25161 / 25161 | same |
| 1848 | step 3 | 3 / 3 |  | same |
| 1849 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25161 / 25161 | same |
| 1850 | step 3 | 3 / 3 |  | same |
| 1851 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25161 / 25161 | same |
| 1852 | step 3 | 3 / 3 |  | same |
| 1853 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25264 / 25264 | same |
| 1854 | step 3 | 3 / 3 |  | same |
| 1855 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25264 / 25264 | same |
| 1856 | step 3 | 3 / 3 |  | same |
| 1857 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25264 / 25264 | same |
| 1858 | step 3 | 3 / 3 |  | same |
| 1859 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25264 / 25264 | same |
| 1860 | step 3 | 3 / 3 |  | same |
| 1861 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25364 / 25364 | same |
| 1862 | step 3 | 3 / 3 |  | same |
| 1863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25364 / 25364 | same |
| 1864 | step 3 | 3 / 3 |  | same |
| 1865 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25364 / 25364 | same |
| 1866 | step 3 | 3 / 3 |  | same |
| 1867 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25364 / 25364 | same |
| 1868 | step 3 | 3 / 3 |  | same |
| 1869 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25466 / 25466 | same |
| 1870 | step 3 | 3 / 3 |  | same |
| 1871 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25466 / 25466 | same |
| 1872 | step 3 | 3 / 3 |  | same |
| 1873 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25466 / 25466 | same |
| 1874 | step 3 | 3 / 3 |  | same |
| 1875 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25466 / 25466 | same |
| 1876 | step 3 | 3 / 3 |  | same |
| 1877 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25562 / 25562 | same |
| 1878 | step 3 | 3 / 3 |  | same |
| 1879 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25562 / 25562 | same |
| 1880 | step 3 | 3 / 3 |  | same |
| 1881 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25562 / 25562 | same |
| 1882 | step 3 | 3 / 3 |  | same |
| 1883 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25562 / 25562 | same |
| 1884 | step 3 | 3 / 3 |  | same |
| 1885 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25654 / 25654 | same |
| 1886 | step 3 | 3 / 3 |  | same |
| 1887 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25654 / 25654 | same |
| 1888 | step 3 | 3 / 3 |  | same |
| 1889 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25654 / 25654 | same |
| 1890 | step 3 | 3 / 3 |  | same |
| 1891 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25654 / 25654 | same |
| 1892 | step 3 | 3 / 3 |  | same |
| 1893 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25767 / 25767 | same |
| 1894 | step 3 | 3 / 3 |  | same |
| 1895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25767 / 25767 | same |
| 1896 | step 3 | 3 / 3 |  | same |
| 1897 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25767 / 25767 | same |
| 1898 | step 3 | 3 / 3 |  | same |
| 1899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25767 / 25767 | same |
| 1900 | step 3 | 3 / 3 |  | same |
| 1901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25867 / 25867 | same |
| 1902 | step 3 | 3 / 3 |  | same |
| 1903 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25867 / 25867 | same |
| 1904 | step 3 | 3 / 3 |  | same |
| 1905 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25867 / 25867 | same |
| 1906 | step 3 | 3 / 3 |  | same |
| 1907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25867 / 25867 | same |
| 1908 | step 3 | 3 / 3 |  | same |
| 1909 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25971 / 25971 | same |
| 1910 | step 3 | 3 / 3 |  | same |
| 1911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25971 / 25971 | same |
| 1912 | step 3 | 3 / 3 |  | same |
| 1913 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25971 / 25971 | same |
| 1914 | step 3 | 3 / 3 |  | same |
| 1915 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25971 / 25971 | same |
| 1916 | step 3 | 3 / 3 |  | same |
| 1917 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26063 / 26063 | same |
| 1918 | step 3 | 3 / 3 |  | same |
| 1919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26063 / 26063 | same |
| 1920 | step 3 | 3 / 3 |  | same |
| 1921 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26063 / 26063 | same |
| 1922 | step 3 | 3 / 3 |  | same |
| 1923 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26063 / 26063 | same |
| 1924 | step 3 | 3 / 3 |  | same |
| 1925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26163 / 26163 | same |
| 1926 | step 3 | 3 / 3 |  | same |
| 1927 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26163 / 26163 | same |
| 1928 | step 3 | 3 / 3 |  | same |
| 1929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26163 / 26163 | same |
| 1930 | step 3 | 3 / 3 |  | same |
| 1931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26163 / 26163 | same |
| 1932 | step 3 | 3 / 3 |  | same |
| 1933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26257 / 26257 | same |
| 1934 | step 3 | 3 / 3 |  | same |
| 1935 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26257 / 26257 | same |
| 1936 | step 3 | 3 / 3 |  | same |
| 1937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26257 / 26257 | same |
| 1938 | step 3 | 3 / 3 |  | same |
| 1939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26257 / 26257 | same |
| 1940 | step 3 | 3 / 3 |  | same |
| 1941 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26354 / 26354 | same |
| 1942 | step 3 | 3 / 3 |  | same |
| 1943 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26354 / 26354 | same |
| 1944 | step 3 | 3 / 3 |  | same |
| 1945 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26354 / 26354 | same |
| 1946 | step 3 | 3 / 3 |  | same |
| 1947 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26354 / 26354 | same |
| 1948 | step 3 | 3 / 3 |  | same |
| 1949 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26458 / 26458 | same |
| 1950 | step 3 | 3 / 3 |  | same |
| 1951 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26458 / 26458 | same |
| 1952 | step 3 | 3 / 3 |  | same |
| 1953 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26458 / 26458 | same |
| 1954 | step 3 | 3 / 3 |  | same |
| 1955 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26458 / 26458 | same |
| 1956 | step 3 | 3 / 3 |  | same |
| 1957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26549 / 26549 | same |
| 1958 | step 3 | 3 / 3 |  | same |
| 1959 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26549 / 26549 | same |
| 1960 | step 3 | 3 / 3 |  | same |
| 1961 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26549 / 26549 | same |
| 1962 | step 3 | 3 / 3 |  | same |
| 1963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26549 / 26549 | same |
| 1964 | step 3 | 3 / 3 |  | same |
| 1965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26651 / 26651 | same |
| 1966 | step 3 | 3 / 3 |  | same |
| 1967 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26651 / 26651 | same |
| 1968 | step 3 | 3 / 3 |  | same |
| 1969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26651 / 26651 | same |
| 1970 | step 3 | 3 / 3 |  | same |
| 1971 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26651 / 26651 | same |
| 1972 | step 3 | 3 / 3 |  | same |
| 1973 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26753 / 26753 | same |
| 1974 | step 3 | 3 / 3 |  | same |
| 1975 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26753 / 26753 | same |
| 1976 | step 3 | 3 / 3 |  | same |
| 1977 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26753 / 26753 | same |
| 1978 | step 3 | 3 / 3 |  | same |
| 1979 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26753 / 26753 | same |
| 1980 | step 3 | 3 / 3 |  | same |
| 1981 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26851 / 26851 | same |
| 1982 | step 3 | 3 / 3 |  | same |
| 1983 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26851 / 26851 | same |
| 1984 | step 3 | 3 / 3 |  | same |
| 1985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26851 / 26851 | same |
| 1986 | step 3 | 3 / 3 |  | same |
| 1987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26851 / 26851 | same |
| 1988 | step 3 | 3 / 3 |  | same |
| 1989 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26945 / 26945 | same |
| 1990 | step 3 | 3 / 3 |  | same |
| 1991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26945 / 26945 | same |
| 1992 | step 3 | 3 / 3 |  | same |
| 1993 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26945 / 26945 | same |
| 1994 | step 3 | 3 / 3 |  | same |
| 1995 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26945 / 26945 | same |
| 1996 | step 3 | 3 / 3 |  | same |
| 1997 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27048 / 27048 | same |
| 1998 | step 3 | 3 / 3 |  | same |
| 1999 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27048 / 27048 | same |
| 2000 | step 3 | 3 / 3 |  | same |
| 2001 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27048 / 27048 | same |
| 2002 | step 3 | 3 / 3 |  | same |
| 2003 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27048 / 27048 | same |
| 2004 | step 3 | 3 / 3 |  | same |
| 2005 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27148 / 27148 | same |
| 2006 | step 3 | 3 / 3 |  | same |
| 2007 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27148 / 27148 | same |
| 2008 | step 3 | 3 / 3 |  | same |
| 2009 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27148 / 27148 | same |
| 2010 | step 3 | 3 / 3 |  | same |
| 2011 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27148 / 27148 | same |
| 2012 | step 3 | 3 / 3 |  | same |
| 2013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27263 / 27263 | same |
| 2014 | step 3 | 3 / 3 |  | same |
| 2015 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27263 / 27263 | same |
| 2016 | step 3 | 3 / 3 |  | same |
| 2017 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27263 / 27263 | same |
| 2018 | step 3 | 3 / 3 |  | same |
| 2019 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27263 / 27263 | same |
| 2020 | step 3 | 3 / 3 |  | same |
| 2021 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27364 / 27364 | same |
| 2022 | step 3 | 3 / 3 |  | same |
| 2023 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27364 / 27364 | same |
| 2024 | step 3 | 3 / 3 |  | same |
| 2025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27364 / 27364 | same |
| 2026 | step 3 | 3 / 3 |  | same |
| 2027 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27364 / 27364 | same |
| 2028 | step 3 | 3 / 3 |  | same |
| 2029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27460 / 27460 | same |
| 2030 | step 3 | 3 / 3 |  | same |
| 2031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27460 / 27460 | same |
| 2032 | step 3 | 3 / 3 |  | same |
| 2033 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27460 / 27460 | same |
| 2034 | step 3 | 3 / 3 |  | same |
| 2035 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27460 / 27460 | same |
| 2036 | step 3 | 3 / 3 |  | same |
| 2037 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27562 / 27562 | same |
| 2038 | step 3 | 3 / 3 |  | same |
| 2039 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27562 / 27562 | same |
| 2040 | step 3 | 3 / 3 |  | same |
| 2041 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27562 / 27562 | same |
| 2042 | step 3 | 3 / 3 |  | same |
| 2043 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27562 / 27562 | same |
| 2044 | step 3 | 3 / 3 |  | same |
| 2045 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27658 / 27658 | same |
| 2046 | step 3 | 3 / 3 |  | same |
| 2047 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27658 / 27658 | same |
| 2048 | step 3 | 3 / 3 |  | same |
| 2049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27658 / 27658 | same |
| 2050 | step 3 | 3 / 3 |  | same |
| 2051 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27658 / 27658 | same |
| 2052 | step 3 | 3 / 3 |  | same |
| 2053 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27763 / 27763 | same |
| 2054 | step 3 | 3 / 3 |  | same |
| 2055 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27763 / 27763 | same |
| 2056 | step 3 | 3 / 3 |  | same |
| 2057 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27763 / 27763 | same |
| 2058 | Idler: score | 1 (prompt) / 1 (prompt) |  | same |
| 2059 | Idler: affects | 1 (prompt) / 1 (prompt) |  | same |
| 2060 | Idler: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 2061 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 2062 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27767 / 27767 | same |
| 2063 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Idler`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Idler: stock WILL ECHO after 'Give me a password for Idler: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Idler: ', WILL ECHO after 'Give me a password for Idler: Please retype password: ', WONT ECHO after 'Give me a password for Idler: Please retype password: '.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idler has entered the game.

<<20>>
```

</details>

#### Idler

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>By what name do you wish to be known? Did I get that right, Idler (Y/N)? New character.
Give me a password for Idler:␠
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

&lt;20hp 100m 100mv&gt;</pre></td><td><pre>By what name do you wish to be known? Did I get that right, Idler (Y/N)? New character.
Give me a password for Idler: Please retype password: The following races are available:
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
@@ hunk 6.1 (changed) NOT ALLOWED @@
-Give me a password for Idler:␠
-Please retype password:␠
-The following races are available:
+Give me a password for Idler: Please retype password: The following races are available:
@@ hunk 6.2 (changed) NOT ALLOWED @@
-What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior]:
+What is your race (help for more information)? What is your sex (M/F)? Select a class [mage cleric thief warrior ]:
@@ hunk 6.3 (changed) NOT ALLOWED @@
-[Hit Return to continue]
+it Return to continue]
@@ hunk 6.4 (port only) NOT ALLOWED @@
+
+
+Terminal Type is ANSI (80 columns, 24 rows)
```

### Step 7: `Idler: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idler

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `Harnessimp: rngseed 1020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 9: `Harnessimp: goto 3105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 10: `Harnessimp: transfer Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Idler arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Idler

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 11: `Harnessimp: advance Idler 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 12: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 13: `Harnessimp: set char Harnessimp mana 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 14: `Harnessimp: restore Harnessimp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 15: `Harnessimp: set char Idler hp 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Harnessimp: set char Idler mana 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: set char Idler move 500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 18: `Harnessimp: set char Idler hunger 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Harnessimp: set char Idler thirst 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: set char Idler drunk 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

### Step 22: `Harnessimp: set obj torch v2 7`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: give torch Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a torch to Idler.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a torch.

<<20>>
```

</details>

### Step 24: `Harnessimp: force Idler hold torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Idler stops using a war banner.
Idler lights a torch and holds it.
Ok.

<<20>>
```

</details>

#### Idler

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp forces you to 'hold torch'.
You stop using a war banner.
You light a torch and hold it.

<<20>>
```

</details>

### Step 25: `Harnessimp: load obj 3153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a biscuit!

<<20>>
```

</details>

### Step 26: `Harnessimp: set obj biscuit timer 4`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 27: `Harnessimp: drop biscuit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a biscuit.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a biscuit.

<<20>>
```

</details>

### Step 28: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 29: `Harnessimp: set obj bread timer 6`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 30: `Harnessimp: give bread Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Idler.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

### Step 31: `Harnessimp: load obj 3012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a cinnamon roll!

<<20>>
```

</details>

### Step 32: `Harnessimp: set obj cinnamon timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 33: `Harnessimp: drop cinnamon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cinnamon roll.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a cinnamon roll.

<<20>>
```

</details>

### Step 34: `Harnessimp: load obj 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a blueberry danish!

<<20>>
```

</details>

### Step 35: `Harnessimp: set obj danish timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 36: `Harnessimp: drop danish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a blueberry danish.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a blueberry danish.

<<20>>
```

</details>

### Step 37: `Harnessimp: cast sanctuary Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Idler is surrounded by a white aura.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'sanctuary'.
You are surrounded by a white aura.

<<20>>
```

</details>

### Step 38: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 39: `Harnessimp: cast bless Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You grant Idler the favor of your god.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'bless'.
You feel righteous.

<<20>>
```

</details>

### Step 40: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Harnessimp: cast haste Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Idler is moving more quickly.
Ok.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'haste'.
You feel yourself moving more quickly.

<<20>>
```

</details>

### Step 42: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 43: `Harnessimp: cast 'giant strength' Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Idler's muscles surge with heightened power.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'giant strength'.
Your muscles surge with heightened power!

<<20>>
```

</details>

### Step 44: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 45: `Harnessimp: cast armor Idler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Idler is protected by your magic.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'armor'.
You feel someone protecting you.

<<20>>
```

</details>

### Step 46: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 47: `Harnessimp: cast calm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A wave of calm passes over you.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'calm'.
A wave of calm passes over you.

<<20>>
```

</details>

### Step 48: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Harnessimp: load obj 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hooded brass lantern!

<<20>>
```

</details>

### Step 50: `Harnessimp: cast fireproof lantern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You protect a hooded brass lantern from fire.

<<20>>
```

</details>

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'fireproof'.
A hooded brass lantern is surrounded by a protective aura.

<<20>>
```

</details>

### Step 51: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 52: `Harnessimp: drop lantern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a hooded brass lantern.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a hooded brass lantern.

<<20>>
```

</details>

### Step 53: `Harnessimp: load mob 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the aggressive monster!

<<20>>
```

</details>

### Step 54: `Harnessimp: load mob 3705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the wimpy aggressive monster!

<<20>>
```

</details>

### Step 55: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 769, port 769.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 56: `Harnessimp: rngseed 1021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 57: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1, port 1.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 58: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 59: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5, port 5.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 60: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 61: `Harnessimp: rngstat`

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

### Step 62: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 63: `Harnessimp: rngstat`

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

### Step 64: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 65: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 66: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 67: `Harnessimp: rngstat`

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

### Step 68: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 69: `Harnessimp: rngstat`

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

### Step 70: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 71: `Harnessimp: rngstat`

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

### Step 72: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 73: `Harnessimp: rngstat`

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

### Step 74: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 75: `Harnessimp: rngstat`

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

### Step 76: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 77: `Harnessimp: rngstat`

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

### Step 78: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 79: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 307, port 307.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 80: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 81: `Harnessimp: rngstat`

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

### Step 82: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 83: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 315, port 315.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 84: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 85: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 412, port 412.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 86: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 87: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 416, port 416.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 88: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 89: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 420, port 420.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 90: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 91: `Harnessimp: rngstat`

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

### Step 92: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 93: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 550, port 550.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 94: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 95: `Harnessimp: rngstat`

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

### Step 96: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 97: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 558, port 558.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 98: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 99: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 562, port 562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 100: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 101: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 650, port 650.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 102: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 103: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 654, port 654.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 104: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 105: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 658, port 658.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 106: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 107: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 662, port 662.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 108: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 109: `Harnessimp: rngstat`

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

### Step 110: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 111: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 758, port 758.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 112: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 762, port 762.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 114: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 115: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 766, port 766.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 116: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 862, port 862.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 118: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 119: `Harnessimp: rngstat`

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

### Step 120: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 121: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 870, port 870.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 122: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 123: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 874, port 874.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 124: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 125: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 968, port 968.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 126: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 127: `Harnessimp: rngstat`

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

### Step 128: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 129: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 976, port 976.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 130: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 131: `Harnessimp: rngstat`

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

### Step 132: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 133: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1079, port 1079.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 134: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1083, port 1083.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 136: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 137: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1087, port 1087.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 138: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 139: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1091, port 1091.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 140: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 141: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1195, port 1195.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 142: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 143: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1199, port 1199.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 144: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 145: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1203, port 1203.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 146: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 147: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1207, port 1207.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 148: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 149: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1304, port 1304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 150: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 151: `Harnessimp: rngstat`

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

### Step 152: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 153: `Harnessimp: rngstat`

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

### Step 154: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 155: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1316, port 1316.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 156: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 157: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1408, port 1408.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 158: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 159: `Harnessimp: rngstat`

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

### Step 160: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 161: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1416, port 1416.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 162: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1420, port 1420.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 164: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 165: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1517, port 1517.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 166: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 167: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1521, port 1521.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 168: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 169: `Harnessimp: rngstat`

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

### Step 170: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 171: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1529, port 1529.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 172: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 173: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1627, port 1627.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 174: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 175: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1631, port 1631.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 176: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 177: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1635, port 1635.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 178: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 179: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1639, port 1639.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 180: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 181: `Harnessimp: rngstat`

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

### Step 182: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 183: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1740, port 1740.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 184: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 185: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1744, port 1744.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 186: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 187: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1748, port 1748.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 188: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 189: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1838, port 1838.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 190: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 191: `Harnessimp: rngstat`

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

### Step 192: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 193: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1846, port 1846.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 194: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 195: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1850, port 1850.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 196: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1944, port 1944.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 198: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 199: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1948, port 1948.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 200: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 201: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1952, port 1952.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 202: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 203: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1956, port 1956.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 204: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 205: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2063, port 2063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 206: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 207: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2067, port 2067.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 208: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 209: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2071, port 2071.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 210: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 211: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2075, port 2075.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 212: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

A blueberry danish decomposes.
A cinnamon roll decomposes.

<<20>>
```

</details>

#### Idler

Same on both (8 lines).

<details><summary>output</summary>

```text

A torch flickers.
You are sober.
You are hungry.
A blueberry danish decomposes.
A cinnamon roll decomposes.

<<24>>
```

</details>

### Step 213: `Harnessimp: rngstat`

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

### Step 214: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2216, port 2216.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 216: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 217: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2220, port 2220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 218: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2224, port 2224.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 220: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 221: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2328, port 2328.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 222: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2332, port 2332.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 224: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2336, port 2336.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 226: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 227: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2340, port 2340.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 228: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2443, port 2443.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 230: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 231: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2447, port 2447.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 232: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2451, port 2451.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 234: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2455, port 2455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 236: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2563, port 2563.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 238: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2567, port 2567.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 240: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 241: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2571, port 2571.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 242: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 243: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2575, port 2575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 244: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 245: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2691, port 2691.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 246: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 247: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2695, port 2695.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 248: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2699, port 2699.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 250: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 251: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2703, port 2703.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 252: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 253: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2803, port 2803.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 254: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 255: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2807, port 2807.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 256: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 257: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2811, port 2811.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 258: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 259: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2815, port 2815.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 260: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 261: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2914, port 2914.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 262: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 263: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2918, port 2918.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 264: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 265: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2922, port 2922.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 266: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 267: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2926, port 2926.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 268: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3030, port 3030.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 270: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3034, port 3034.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 272: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 273: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3038, port 3038.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 274: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3042, port 3042.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 276: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 277: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3143, port 3143.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 278: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3147, port 3147.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 280: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 281: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3151, port 3151.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 282: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 283: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3155, port 3155.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 284: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 285: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3256, port 3256.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 286: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 287: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3260, port 3260.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 288: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 289: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3264, port 3264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 290: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3268, port 3268.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 292: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 293: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3363, port 3363.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 294: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 295: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3367, port 3367.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 296: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3371, port 3371.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 298: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3375, port 3375.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 300: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 301: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3476, port 3476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 302: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 303: `Harnessimp: rngstat`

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

### Step 304: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 305: `Harnessimp: rngstat`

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

### Step 306: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 307: `Harnessimp: rngstat`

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

### Step 308: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 309: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3584, port 3584.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 310: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 311: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3588, port 3588.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 312: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 313: `Harnessimp: rngstat`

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

### Step 314: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3596, port 3596.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 316: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 317: `Harnessimp: rngstat`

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

### Step 318: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3703, port 3703.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 320: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 321: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3707, port 3707.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 322: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 323: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3711, port 3711.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 324: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 325: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3810, port 3810.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 326: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3814, port 3814.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 328: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 329: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3818, port 3818.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 330: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3822, port 3822.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 332: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (6 lines).

<details><summary>output</summary>

```text

A torch flickers.
You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 333: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3946, port 3946.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 334: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 335: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3950, port 3950.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 336: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3954, port 3954.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 338: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3958, port 3958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 340: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4063, port 4063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 342: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 343: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4067, port 4067.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 344: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4071, port 4071.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 346: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 347: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4075, port 4075.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 348: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 349: `Harnessimp: rngstat`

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

### Step 350: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 351: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4188, port 4188.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 352: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 353: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4192, port 4192.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 354: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 355: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4196, port 4196.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 356: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 357: `Harnessimp: rngstat`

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

### Step 358: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4294, port 4294.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 360: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4298, port 4298.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 362: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 363: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4302, port 4302.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 364: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 365: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4398, port 4398.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 366: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 367: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4402, port 4402.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 368: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4406, port 4406.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 370: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 371: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4410, port 4410.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 372: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 373: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4506, port 4506.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 374: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4510, port 4510.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 376: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 377: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4514, port 4514.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 378: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 379: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4518, port 4518.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 380: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4618, port 4618.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 382: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 383: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4622, port 4622.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 384: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 385: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4626, port 4626.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 386: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 387: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4630, port 4630.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 388: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 389: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4745, port 4745.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 390: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4749, port 4749.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 392: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4753, port 4753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 394: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 395: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4757, port 4757.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 396: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4856, port 4856.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 398: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4860, port 4860.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 400: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4864, port 4864.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 402: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 403: `Harnessimp: rngstat`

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

### Step 404: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4966, port 4966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 406: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4970, port 4970.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 408: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 409: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4974, port 4974.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 410: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 411: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4978, port 4978.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 412: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 413: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5083, port 5083.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 414: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 415: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5087, port 5087.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 416: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 417: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5091, port 5091.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 418: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5095, port 5095.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 420: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 421: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5204, port 5204.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 422: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 423: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5208, port 5208.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 424: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 425: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5212, port 5212.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 426: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5216, port 5216.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 428: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5309, port 5309.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 430: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 431: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5313, port 5313.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 432: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 433: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5317, port 5317.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 434: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5321, port 5321.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 436: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 437: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5425, port 5425.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 438: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 439: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5429, port 5429.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 440: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 441: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5433, port 5433.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 442: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 443: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5437, port 5437.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 444: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 445: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5540, port 5540.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 446: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 447: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5544, port 5544.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 448: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5548, port 5548.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 450: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 451: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5552, port 5552.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 452: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

A biscuit decomposes.

<<20>>
```

</details>

#### Idler

Same on both (7 lines).

<details><summary>output</summary>

```text

A torch flickers.
You are thirsty.
You are hungry.
A biscuit decomposes.

<<25>>
```

</details>

### Step 453: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5698, port 5698.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 454: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 455: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5702, port 5702.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 456: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 457: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5706, port 5706.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 458: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 459: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5710, port 5710.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 460: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 461: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5809, port 5809.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 462: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 463: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5813, port 5813.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 464: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 465: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5817, port 5817.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 466: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5821, port 5821.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 468: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 469: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5921, port 5921.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 470: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 471: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5925, port 5925.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 472: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 473: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5929, port 5929.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 474: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 475: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5933, port 5933.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 476: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 477: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6032, port 6032.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 478: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 479: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6036, port 6036.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 480: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 481: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6040, port 6040.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 482: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6044, port 6044.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 484: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 485: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6140, port 6140.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 486: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 487: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6144, port 6144.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 488: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 489: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6148, port 6148.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 490: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6152, port 6152.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 492: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 493: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6260, port 6260.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 494: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 495: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6264, port 6264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 496: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 497: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6268, port 6268.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 498: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 499: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6272, port 6272.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 500: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 501: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6375, port 6375.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 502: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 503: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6379, port 6379.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 504: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 505: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6383, port 6383.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 506: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6387, port 6387.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 508: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 509: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6480, port 6480.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 510: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 511: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6484, port 6484.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 512: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6488, port 6488.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 514: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6492, port 6492.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 516: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6595, port 6595.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 518: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6599, port 6599.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 520: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 521: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6603, port 6603.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 522: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6607, port 6607.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 524: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6708, port 6708.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 526: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6712, port 6712.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 528: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 529: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6716, port 6716.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 530: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 531: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6720, port 6720.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 532: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 533: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6826, port 6826.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 534: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 535: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6830, port 6830.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 536: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 537: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6834, port 6834.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 538: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 539: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6838, port 6838.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 540: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 541: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6950, port 6950.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 542: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 543: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6954, port 6954.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 544: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 545: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6958, port 6958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 546: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6962, port 6962.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 548: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7067, port 7067.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 550: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 551: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7071, port 7071.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 552: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7075, port 7075.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 554: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 555: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7079, port 7079.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 556: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 557: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7182, port 7182.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 558: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 559: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7186, port 7186.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 560: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 561: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7190, port 7190.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 562: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 563: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7194, port 7194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 564: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 565: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7296, port 7296.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 566: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 567: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7300, port 7300.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 568: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 569: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7304, port 7304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 570: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 571: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7308, port 7308.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 572: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

#### Idler

Same on both (7 lines).

<details><summary>output</summary>

```text

The lightning has stopped.
A torch flickers.
You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 573: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7431, port 7431.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 574: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7435, port 7435.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 576: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 577: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7439, port 7439.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 578: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 579: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7443, port 7443.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 580: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 581: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7544, port 7544.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 582: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 583: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7548, port 7548.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 584: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 585: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7552, port 7552.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 586: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 587: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7556, port 7556.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 588: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 589: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7665, port 7665.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 590: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 591: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7669, port 7669.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 592: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 593: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7673, port 7673.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 594: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 595: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7677, port 7677.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 596: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 597: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7786, port 7786.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 598: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 599: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7790, port 7790.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 600: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 601: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7794, port 7794.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 602: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7798, port 7798.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 604: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 605: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7907, port 7907.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 606: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 607: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7911, port 7911.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 608: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 609: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7915, port 7915.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 610: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 611: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7919, port 7919.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 612: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 613: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8028, port 8028.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 614: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 615: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8032, port 8032.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 616: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 617: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8036, port 8036.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 618: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 619: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8040, port 8040.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 620: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 621: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8141, port 8141.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 622: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 623: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8145, port 8145.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 624: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 625: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8149, port 8149.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 626: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 627: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8153, port 8153.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 628: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 629: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8269, port 8269.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 630: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 631: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8273, port 8273.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 632: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 633: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8277, port 8277.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 634: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 635: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8281, port 8281.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 636: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8395, port 8395.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 638: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 639: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8399, port 8399.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 640: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 641: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8403, port 8403.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 642: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 643: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8407, port 8407.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 644: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 645: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8507, port 8507.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 646: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8511, port 8511.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 648: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 649: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8515, port 8515.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 650: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 651: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8519, port 8519.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 652: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 653: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8622, port 8622.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 654: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 655: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8626, port 8626.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 656: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 657: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8630, port 8630.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 658: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 659: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8634, port 8634.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 660: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 661: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8724, port 8724.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 662: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 663: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8728, port 8728.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 664: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 665: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8732, port 8732.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 666: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 667: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8736, port 8736.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 668: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 669: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8840, port 8840.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 670: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 671: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8844, port 8844.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 672: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 673: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8848, port 8848.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 674: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 675: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8852, port 8852.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 676: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 677: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8951, port 8951.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 678: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 679: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8955, port 8955.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 680: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8959, port 8959.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 682: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 683: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8963, port 8963.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 684: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 685: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9071, port 9071.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 686: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 687: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9075, port 9075.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 688: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 689: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9079, port 9079.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 690: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 691: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9083, port 9083.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 692: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (7 lines).

<details><summary>output</summary>

```text

A torch flickers.
You are thirsty.
You are hungry.
A bread decomposes.

<<25>>
```

</details>

### Step 693: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9221, port 9221.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 694: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 695: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9225, port 9225.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 696: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 697: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9229, port 9229.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 698: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 699: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9233, port 9233.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 700: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 701: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9344, port 9344.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 702: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 703: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9348, port 9348.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 704: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 705: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9352, port 9352.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 706: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 707: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9356, port 9356.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 708: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 709: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9470, port 9470.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 710: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 711: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9474, port 9474.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 712: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 713: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9478, port 9478.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 714: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 715: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9482, port 9482.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 716: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 717: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9582, port 9582.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 718: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 719: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9586, port 9586.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 720: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 721: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9590, port 9590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 722: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 723: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9594, port 9594.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 724: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 725: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9695, port 9695.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 726: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 727: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9699, port 9699.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 728: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 729: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9703, port 9703.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 730: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 731: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9707, port 9707.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 732: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 733: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9809, port 9809.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 734: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 735: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9813, port 9813.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 736: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 737: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9817, port 9817.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 738: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 739: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9821, port 9821.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 740: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 741: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9932, port 9932.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 742: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 743: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9936, port 9936.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 744: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 745: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9940, port 9940.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 746: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 747: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9944, port 9944.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 748: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 749: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10050, port 10050.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 750: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 751: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10054, port 10054.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 752: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 753: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10058, port 10058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 754: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 755: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10062, port 10062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 756: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 757: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10162, port 10162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 758: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 759: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10166, port 10166.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 760: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 761: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10170, port 10170.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 762: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 763: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10174, port 10174.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 764: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 765: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10288, port 10288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 766: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 767: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10292, port 10292.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 768: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 769: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10296, port 10296.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 770: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 771: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10300, port 10300.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 772: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 773: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10418, port 10418.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 774: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 775: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10422, port 10422.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 776: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 777: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10426, port 10426.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 778: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 779: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10430, port 10430.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 780: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 781: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10530, port 10530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 782: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 783: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10534, port 10534.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 784: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 785: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10538, port 10538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 786: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 787: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10542, port 10542.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 788: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 789: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10641, port 10641.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 790: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 791: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10645, port 10645.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 792: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 793: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10649, port 10649.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 794: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 795: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10653, port 10653.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 796: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 797: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10753, port 10753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 798: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 799: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10757, port 10757.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 800: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 801: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10761, port 10761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 802: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 803: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10765, port 10765.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 804: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 805: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10874, port 10874.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 806: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 807: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10878, port 10878.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 808: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 809: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10882, port 10882.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 810: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 811: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10886, port 10886.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 812: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

The rain stopped.
A torch goes out.

<<20>>
```

</details>

#### Idler

Same on both (7 lines).

<details><summary>output</summary>

```text

The rain stopped.
A torch flickers and goes out.
You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 813: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11016, port 11016.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 814: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 815: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11020, port 11020.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 816: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 817: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11024, port 11024.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 818: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 819: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11028, port 11028.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 820: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 821: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11128, port 11128.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 822: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 823: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11132, port 11132.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 824: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 825: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11136, port 11136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 826: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 827: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11140, port 11140.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 828: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 829: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11242, port 11242.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 830: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 831: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11246, port 11246.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 832: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 833: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11250, port 11250.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 834: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 835: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11254, port 11254.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 836: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 837: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11357, port 11357.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 838: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 839: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11361, port 11361.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 840: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 841: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11365, port 11365.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 842: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 843: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11369, port 11369.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 844: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 845: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11467, port 11467.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 846: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 847: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11471, port 11471.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 848: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 849: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11475, port 11475.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 850: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 851: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11479, port 11479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 852: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 853: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11587, port 11587.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 854: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 855: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11591, port 11591.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 856: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 857: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11595, port 11595.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 858: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 859: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11599, port 11599.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 860: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 861: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11719, port 11719.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 862: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11723, port 11723.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 864: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 865: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11727, port 11727.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 866: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 867: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11731, port 11731.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 868: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 869: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11831, port 11831.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 870: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 871: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11835, port 11835.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 872: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 873: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11839, port 11839.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 874: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 875: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11843, port 11843.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 876: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 877: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11953, port 11953.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 878: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 879: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11957, port 11957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 880: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 881: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11961, port 11961.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 882: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 883: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11965, port 11965.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 884: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 885: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12068, port 12068.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 886: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 887: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12072, port 12072.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 888: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 889: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12076, port 12076.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 890: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 891: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12080, port 12080.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 892: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 893: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12178, port 12178.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 894: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 895: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12182, port 12182.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 896: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 897: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12186, port 12186.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 898: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 899: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12190, port 12190.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 900: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12304, port 12304.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 902: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 903: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12308, port 12308.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 904: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 905: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12312, port 12312.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 906: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 907: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12316, port 12316.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 908: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 909: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12414, port 12414.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 910: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 911: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12418, port 12418.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 912: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 913: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12422, port 12422.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 914: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 915: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12426, port 12426.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 916: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 917: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12521, port 12521.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 918: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 919: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12525, port 12525.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 920: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 921: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12529, port 12529.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 922: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 923: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12533, port 12533.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 924: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 925: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12638, port 12638.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 926: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 927: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12642, port 12642.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 928: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 929: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12646, port 12646.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 930: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 931: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12650, port 12650.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 932: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

#### Idler

Same on both (7 lines).

<details><summary>output</summary>

```text

The day has begun.
You are thirsty.
You are hungry.
The white aura around your body fades.

<<25>>
```

</details>

### Step 933: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12771, port 12771.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 934: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 935: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12775, port 12775.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 936: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12779, port 12779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 938: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 939: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12783, port 12783.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 940: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 941: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12893, port 12893.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 942: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 943: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12897, port 12897.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 944: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 945: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12901, port 12901.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 946: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 947: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12905, port 12905.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 948: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 949: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13007, port 13007.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 950: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 951: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13011, port 13011.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 952: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 953: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13015, port 13015.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 954: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 955: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13019, port 13019.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 956: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 957: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13117, port 13117.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 958: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 959: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13121, port 13121.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 960: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 961: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13125, port 13125.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 962: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 963: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13129, port 13129.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 964: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 965: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13220, port 13220.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 966: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 967: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13224, port 13224.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 968: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 969: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13228, port 13228.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 970: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 971: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13232, port 13232.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 972: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 973: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13341, port 13341.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 974: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 975: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13345, port 13345.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 976: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 977: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13349, port 13349.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 978: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 979: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13353, port 13353.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 980: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 981: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13453, port 13453.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 982: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 983: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13457, port 13457.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 984: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 985: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13461, port 13461.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 986: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 987: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13465, port 13465.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 988: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 989: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13563, port 13563.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 990: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 991: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13567, port 13567.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 992: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 993: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13571, port 13571.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 994: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 995: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13575, port 13575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 996: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 997: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13677, port 13677.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 998: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 999: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13681, port 13681.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1000: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1001: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13685, port 13685.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1002: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1003: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13689, port 13689.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1004: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1005: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13789, port 13789.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1006: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1007: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13793, port 13793.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1008: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1009: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13797, port 13797.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1010: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1011: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13801, port 13801.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1012: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1013: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13906, port 13906.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1014: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1015: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13910, port 13910.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1016: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1017: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13914, port 13914.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1018: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1019: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13918, port 13918.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1020: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1021: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14022, port 14022.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1022: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1023: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14026, port 14026.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1024: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1025: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14030, port 14030.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1026: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1027: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14034, port 14034.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1028: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1029: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14138, port 14138.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1030: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1031: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14142, port 14142.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1032: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1033: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14146, port 14146.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1034: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1035: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14150, port 14150.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1036: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1037: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14258, port 14258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1038: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1039: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14262, port 14262.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1040: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1041: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14266, port 14266.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1042: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1043: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14270, port 14270.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1044: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1045: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14379, port 14379.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1046: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1047: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14383, port 14383.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1048: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1049: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14387, port 14387.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1050: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1051: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14391, port 14391.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1052: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

#### Idler

Same on both (6 lines).

<details><summary>output</summary>

```text

The sun rises in the east.
You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 1053: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14516, port 14516.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1054: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1055: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14520, port 14520.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1056: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1057: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14524, port 14524.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1058: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1059: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14528, port 14528.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1060: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1061: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14635, port 14635.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1062: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1063: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14639, port 14639.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1064: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1065: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14643, port 14643.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1066: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1067: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14647, port 14647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1068: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1069: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14755, port 14755.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1070: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1071: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14759, port 14759.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1072: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1073: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14763, port 14763.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1074: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1075: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14767, port 14767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1076: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1077: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14883, port 14883.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1078: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1079: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14887, port 14887.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1080: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1081: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14891, port 14891.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1082: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1083: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14895, port 14895.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1084: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1085: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15001, port 15001.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1086: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1087: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15005, port 15005.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1088: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1089: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15009, port 15009.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1090: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1091: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15013, port 15013.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1092: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1093: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15117, port 15117.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1094: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1095: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15121, port 15121.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1096: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1097: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15125, port 15125.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1098: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1099: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15129, port 15129.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1100: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1101: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15231, port 15231.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1102: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1103: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15235, port 15235.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1104: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1105: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15239, port 15239.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1106: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1107: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15243, port 15243.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1108: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1109: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15348, port 15348.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1110: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1111: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15352, port 15352.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1112: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1113: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15356, port 15356.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1114: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1115: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15360, port 15360.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1116: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15464, port 15464.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1118: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1119: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15468, port 15468.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1120: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1121: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15472, port 15472.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1122: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1123: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15476, port 15476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1124: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1125: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15582, port 15582.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1126: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1127: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15586, port 15586.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1128: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1129: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15590, port 15590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1130: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1131: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15594, port 15594.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1132: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1133: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15692, port 15692.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1134: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1135: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15696, port 15696.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1136: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1137: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15700, port 15700.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1138: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1139: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15704, port 15704.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1140: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1141: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15809, port 15809.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1142: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1143: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15813, port 15813.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1144: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1145: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15817, port 15817.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1146: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1147: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15821, port 15821.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1148: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1149: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15927, port 15927.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1150: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15931, port 15931.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1152: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1153: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15935, port 15935.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1154: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1155: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15939, port 15939.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1156: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1157: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16039, port 16039.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1158: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1159: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16043, port 16043.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1160: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1161: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16047, port 16047.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1162: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1163: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16051, port 16051.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1164: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1165: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16158, port 16158.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1166: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1167: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16162, port 16162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1168: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1169: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16166, port 16166.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1170: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1171: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16170, port 16170.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1172: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 1173: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16294, port 16294.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1174: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1175: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16298, port 16298.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1176: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1177: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16302, port 16302.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1178: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1179: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16306, port 16306.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1180: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1181: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16414, port 16414.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1182: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1183: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16418, port 16418.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1184: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1185: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16422, port 16422.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1186: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1187: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16426, port 16426.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1188: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1189: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16526, port 16526.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1190: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1191: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16530, port 16530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1192: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1193: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16534, port 16534.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1194: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1195: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16538, port 16538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1196: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16643, port 16643.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1198: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1199: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16647, port 16647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1200: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1201: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16651, port 16651.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1202: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1203: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16655, port 16655.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1204: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1205: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16760, port 16760.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1206: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1207: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16764, port 16764.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1208: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1209: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16768, port 16768.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1210: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1211: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16772, port 16772.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1212: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1213: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16866, port 16866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1214: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16870, port 16870.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1216: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1217: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16874, port 16874.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1218: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16878, port 16878.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1220: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1221: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16981, port 16981.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1222: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1223: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16985, port 16985.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1224: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1225: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16989, port 16989.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1226: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1227: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16993, port 16993.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1228: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17088, port 17088.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1230: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1231: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17092, port 17092.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1232: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17096, port 17096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1234: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17100, port 17100.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1236: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17199, port 17199.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1238: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17203, port 17203.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1240: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1241: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17207, port 17207.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1242: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1243: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17211, port 17211.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1244: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1245: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17322, port 17322.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1246: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1247: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17326, port 17326.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1248: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17330, port 17330.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1250: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1251: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17334, port 17334.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1252: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1253: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17443, port 17443.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1254: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1255: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17447, port 17447.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1256: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1257: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17451, port 17451.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1258: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1259: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17455, port 17455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1260: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1261: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17561, port 17561.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1262: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1263: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17565, port 17565.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1264: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1265: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17569, port 17569.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1266: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1267: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17573, port 17573.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1268: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17675, port 17675.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1270: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17679, port 17679.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1272: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1273: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17683, port 17683.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1274: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17687, port 17687.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1276: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1277: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17795, port 17795.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1278: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17799, port 17799.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1280: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1281: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17803, port 17803.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1282: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1283: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17807, port 17807.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1284: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1285: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17909, port 17909.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1286: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1287: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17913, port 17913.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1288: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1289: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17917, port 17917.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1290: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1291: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17921, port 17921.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1292: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<25>>
```

</details>

### Step 1293: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18049, port 18049.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1294: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1295: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18053, port 18053.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1296: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1297: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18057, port 18057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1298: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18061, port 18061.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1300: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1301: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18161, port 18161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1302: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18165, port 18165.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1304: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1305: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18169, port 18169.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1306: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1307: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18173, port 18173.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1308: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1309: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18271, port 18271.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1310: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1311: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18275, port 18275.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1312: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1313: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18279, port 18279.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1314: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1315: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18283, port 18283.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1316: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1317: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18392, port 18392.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1318: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1319: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18396, port 18396.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1320: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1321: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18400, port 18400.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1322: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1323: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18404, port 18404.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1324: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1325: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18497, port 18497.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1326: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1327: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18501, port 18501.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1328: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1329: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18505, port 18505.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1330: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1331: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18509, port 18509.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1332: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1333: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18610, port 18610.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1334: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1335: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18614, port 18614.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1336: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1337: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18618, port 18618.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1338: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1339: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18622, port 18622.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1340: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1341: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18724, port 18724.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1342: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1343: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18728, port 18728.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1344: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1345: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18732, port 18732.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1346: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1347: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18736, port 18736.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1348: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18836, port 18836.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1350: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1351: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18840, port 18840.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1352: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1353: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18844, port 18844.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1354: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1355: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18848, port 18848.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1356: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1357: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18949, port 18949.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1358: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18953, port 18953.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1360: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18957, port 18957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1362: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1363: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18961, port 18961.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1364: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1365: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19060, port 19060.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1366: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1367: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19064, port 19064.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1368: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1369: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19068, port 19068.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1370: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1371: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19072, port 19072.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1372: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1373: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19180, port 19180.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1374: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19184, port 19184.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1376: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1377: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19188, port 19188.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1378: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1379: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19192, port 19192.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1380: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1381: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19293, port 19293.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1382: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1383: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19297, port 19297.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1384: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1385: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19301, port 19301.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1386: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1387: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19305, port 19305.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1388: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<25>>
```

</details>

### Step 1389: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19405, port 19405.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1390: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19409, port 19409.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1392: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1393: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19413, port 19413.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1394: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1395: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19417, port 19417.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1396: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor leaves south.

<<20>>
```

</details>

#### Idler

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor leaves south.

<<25>>
```

</details>

### Step 1397: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19526, port 19526.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1398: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1399: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19530, port 19530.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1400: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1401: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19534, port 19534.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1402: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1403: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19538, port 19538.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1404: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1405: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19648, port 19648.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1406: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1407: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19652, port 19652.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1408: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1409: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19656, port 19656.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1410: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1411: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19660, port 19660.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1412: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Idler disappears into the void.
You have lost your peace of mind.
A hooded brass lantern's protective aura fades.

<<20>>
```

</details>

#### Idler

Same on both (8 lines).

<details><summary>output</summary>

```text

You disappear into the void.
You are thirsty.
You are hungry.
You have lost your peace of mind.
You feel yourself slow down.

<<25>>
```

</details>

### Step 1413: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19779, port 19779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1414: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1415: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19779, port 19779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1416: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1417: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19779, port 19779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1418: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1419: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19779, port 19779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1420: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1421: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19900, port 19900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1422: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1423: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19900, port 19900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1424: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1425: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19900, port 19900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1426: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19900, port 19900.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1428: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1429: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20002, port 20002.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1430: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1431: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20002, port 20002.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1432: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1433: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20002, port 20002.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1434: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1435: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20002, port 20002.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1436: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1437: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20096, port 20096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1438: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1439: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20096, port 20096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1440: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1441: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20096, port 20096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1442: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1443: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20096, port 20096.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1444: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1445: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20194, port 20194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1446: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1447: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20194, port 20194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1448: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1449: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20194, port 20194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1450: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1451: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20194, port 20194.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1452: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1453: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20288, port 20288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1454: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1455: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20288, port 20288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1456: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1457: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20288, port 20288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1458: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1459: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20288, port 20288.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1460: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1461: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20382, port 20382.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1462: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1463: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20382, port 20382.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1464: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1465: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20382, port 20382.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1466: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20382, port 20382.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1468: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1469: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20479, port 20479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1470: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1471: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20479, port 20479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1472: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1473: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20479, port 20479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1474: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1475: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20479, port 20479.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1476: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1477: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20575, port 20575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1478: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1479: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20575, port 20575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1480: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1481: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20575, port 20575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1482: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1483: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20575, port 20575.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1484: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1485: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20674, port 20674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1486: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1487: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20674, port 20674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1488: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1489: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20674, port 20674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1490: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20674, port 20674.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1492: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1493: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20771, port 20771.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1494: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1495: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20771, port 20771.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1496: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1497: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20771, port 20771.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1498: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1499: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20771, port 20771.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1500: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1501: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20879, port 20879.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1502: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1503: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20879, port 20879.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1504: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1505: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20879, port 20879.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1506: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1507: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20879, port 20879.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1508: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1509: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20977, port 20977.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1510: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1511: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20977, port 20977.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1512: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20977, port 20977.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1514: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1515: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20977, port 20977.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1516: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1517: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21074, port 21074.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1518: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1519: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21074, port 21074.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1520: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1521: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21074, port 21074.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1522: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1523: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21074, port 21074.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1524: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21167, port 21167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1526: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1527: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21167, port 21167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1528: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1529: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21167, port 21167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1530: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1531: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21167, port 21167.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1532: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<26>>
```

</details>

### Step 1533: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21282, port 21282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1534: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1535: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21282, port 21282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1536: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1537: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21282, port 21282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1538: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1539: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21282, port 21282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1540: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1541: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21381, port 21381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1542: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1543: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21381, port 21381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1544: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1545: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21381, port 21381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1546: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21381, port 21381.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1548: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1549: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21476, port 21476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1550: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1551: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21476, port 21476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1552: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21476, port 21476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1554: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1555: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21476, port 21476.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1556: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1557: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21574, port 21574.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1558: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1559: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21574, port 21574.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1560: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1561: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21574, port 21574.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1562: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1563: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21574, port 21574.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1564: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1565: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21671, port 21671.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1566: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1567: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21671, port 21671.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1568: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1569: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21671, port 21671.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1570: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1571: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21671, port 21671.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1572: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1573: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21766, port 21766.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1574: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1575: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21766, port 21766.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1576: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1577: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21766, port 21766.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1578: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1579: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21766, port 21766.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1580: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1581: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21866, port 21866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1582: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1583: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21866, port 21866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1584: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1585: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21866, port 21866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1586: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1587: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21866, port 21866.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1588: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1589: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21966, port 21966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1590: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1591: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21966, port 21966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1592: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1593: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21966, port 21966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1594: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1595: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21966, port 21966.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1596: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1597: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22062, port 22062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1598: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1599: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22062, port 22062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1600: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1601: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22062, port 22062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1602: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1603: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22062, port 22062.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1604: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1605: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22162, port 22162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1606: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1607: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22162, port 22162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1608: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1609: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22162, port 22162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1610: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1611: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22162, port 22162.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1612: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1613: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22257, port 22257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1614: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1615: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22257, port 22257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1616: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1617: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22257, port 22257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1618: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1619: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22257, port 22257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1620: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1621: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22355, port 22355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1622: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1623: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22355, port 22355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1624: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1625: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22355, port 22355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1626: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1627: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22355, port 22355.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1628: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1629: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22455, port 22455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1630: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1631: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22455, port 22455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1632: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1633: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22455, port 22455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1634: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1635: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22455, port 22455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1636: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1637: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22545, port 22545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1638: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1639: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22545, port 22545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1640: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1641: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22545, port 22545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1642: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1643: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22545, port 22545.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1644: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1645: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22647, port 22647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1646: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1647: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22647, port 22647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1648: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1649: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22647, port 22647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1650: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1651: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22647, port 22647.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1652: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<27>>
```

</details>

### Step 1653: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22765, port 22765.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1654: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1655: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22765, port 22765.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1656: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1657: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22765, port 22765.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1658: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1659: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22765, port 22765.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1660: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1661: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22859, port 22859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1662: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1663: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22859, port 22859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1664: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1665: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22859, port 22859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1666: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1667: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22859, port 22859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1668: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1669: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22957, port 22957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1670: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1671: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22957, port 22957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1672: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1673: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22957, port 22957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1674: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1675: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22957, port 22957.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1676: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1677: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23058, port 23058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1678: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1679: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23058, port 23058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1680: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23058, port 23058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1682: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1683: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23058, port 23058.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1684: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1685: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23154, port 23154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1686: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1687: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23154, port 23154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1688: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1689: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23154, port 23154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1690: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1691: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23154, port 23154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1692: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1693: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23258, port 23258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1694: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1695: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23258, port 23258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1696: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1697: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23258, port 23258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1698: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1699: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23258, port 23258.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1700: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1701: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23353, port 23353.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1702: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1703: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23353, port 23353.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1704: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1705: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23353, port 23353.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1706: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1707: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23353, port 23353.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1708: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1709: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23446, port 23446.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1710: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1711: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23446, port 23446.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1712: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1713: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23446, port 23446.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1714: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1715: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23446, port 23446.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1716: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1717: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23539, port 23539.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1718: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1719: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23539, port 23539.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1720: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1721: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23539, port 23539.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1722: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1723: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23539, port 23539.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1724: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1725: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23644, port 23644.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1726: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1727: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23644, port 23644.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1728: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1729: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23644, port 23644.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1730: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1731: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23644, port 23644.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1732: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1733: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23761, port 23761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1734: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1735: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23761, port 23761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1736: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1737: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23761, port 23761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1738: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1739: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23761, port 23761.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1740: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1741: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23859, port 23859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1742: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1743: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23859, port 23859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1744: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1745: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23859, port 23859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1746: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1747: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23859, port 23859.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1748: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1749: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23958, port 23958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1750: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1751: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23958, port 23958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1752: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1753: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23958, port 23958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1754: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1755: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23958, port 23958.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1756: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1757: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24057, port 24057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1758: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1759: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24057, port 24057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1760: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1761: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24057, port 24057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1762: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1763: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24057, port 24057.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1764: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1765: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24159, port 24159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1766: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1767: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24159, port 24159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1768: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1769: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24159, port 24159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1770: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1771: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24159, port 24159.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1772: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<28>>
```

</details>

### Step 1773: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24278, port 24278.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1774: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1775: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24278, port 24278.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1776: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1777: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24278, port 24278.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1778: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1779: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24278, port 24278.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1780: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1781: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24372, port 24372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1782: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1783: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24372, port 24372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1784: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1785: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24372, port 24372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1786: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1787: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24372, port 24372.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1788: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1789: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24485, port 24485.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1790: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1791: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24485, port 24485.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1792: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1793: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24485, port 24485.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1794: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1795: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24485, port 24485.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1796: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1797: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24590, port 24590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1798: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1799: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24590, port 24590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1800: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1801: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24590, port 24590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1802: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1803: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24590, port 24590.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1804: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1805: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24688, port 24688.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1806: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1807: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24688, port 24688.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1808: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1809: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24688, port 24688.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1810: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1811: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24688, port 24688.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1812: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1813: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24779, port 24779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1814: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1815: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24779, port 24779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1816: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1817: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24779, port 24779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1818: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1819: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24779, port 24779.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1820: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1821: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24871, port 24871.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1822: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1823: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24871, port 24871.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1824: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1825: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24871, port 24871.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1826: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1827: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24871, port 24871.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1828: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1829: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24971, port 24971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1830: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1831: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24971, port 24971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1832: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1833: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24971, port 24971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1834: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1835: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24971, port 24971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1836: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1837: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25066, port 25066.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1838: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1839: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25066, port 25066.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1840: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1841: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25066, port 25066.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1842: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1843: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25066, port 25066.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1844: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1845: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25161, port 25161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1846: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1847: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25161, port 25161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1848: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1849: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25161, port 25161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1850: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1851: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25161, port 25161.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1852: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1853: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25264, port 25264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1854: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1855: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25264, port 25264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1856: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1857: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25264, port 25264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1858: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1859: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25264, port 25264.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1860: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1861: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25364, port 25364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1862: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1863: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25364, port 25364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1864: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1865: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25364, port 25364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1866: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1867: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25364, port 25364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1868: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1869: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25466, port 25466.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1870: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1871: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25466, port 25466.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1872: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1873: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25466, port 25466.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1874: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1875: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25466, port 25466.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1876: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1877: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25562, port 25562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1878: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1879: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25562, port 25562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1880: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1881: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25562, port 25562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1882: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1883: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25562, port 25562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1884: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1885: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25654, port 25654.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1886: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1887: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25654, port 25654.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1888: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1889: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25654, port 25654.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1890: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1891: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25654, port 25654.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1892: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<29>>
```

</details>

### Step 1893: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25767, port 25767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1894: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1895: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25767, port 25767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1896: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1897: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25767, port 25767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1898: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1899: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25767, port 25767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1900: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25867, port 25867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1902: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1903: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25867, port 25867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1904: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1905: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25867, port 25867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1906: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1907: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25867, port 25867.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1908: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1909: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25971, port 25971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1910: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1911: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25971, port 25971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1912: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1913: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25971, port 25971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1914: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1915: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25971, port 25971.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1916: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1917: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26063, port 26063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1918: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1919: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26063, port 26063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1920: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1921: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26063, port 26063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1922: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1923: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26063, port 26063.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1924: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1925: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26163, port 26163.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1926: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1927: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26163, port 26163.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1928: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1929: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26163, port 26163.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1930: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1931: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26163, port 26163.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1932: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1933: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26257, port 26257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1934: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1935: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26257, port 26257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1936: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1937: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26257, port 26257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1938: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1939: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26257, port 26257.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1940: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1941: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26354, port 26354.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1942: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1943: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26354, port 26354.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1944: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1945: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26354, port 26354.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1946: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1947: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26354, port 26354.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1948: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1949: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26458, port 26458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1950: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1951: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26458, port 26458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1952: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1953: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26458, port 26458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1954: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1955: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26458, port 26458.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1956: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1957: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26549, port 26549.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1958: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1959: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26549, port 26549.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1960: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1961: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26549, port 26549.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1962: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1963: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26549, port 26549.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1964: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1965: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26651, port 26651.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1966: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1967: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26651, port 26651.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1968: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1969: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26651, port 26651.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1970: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1971: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26651, port 26651.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1972: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1973: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26753, port 26753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1974: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1975: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26753, port 26753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1976: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1977: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26753, port 26753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1978: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1979: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26753, port 26753.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1980: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1981: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26851, port 26851.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1982: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1983: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26851, port 26851.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1984: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1985: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26851, port 26851.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1986: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1987: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26851, port 26851.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1988: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1989: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26945, port 26945.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1990: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1991: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26945, port 26945.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1992: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1993: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26945, port 26945.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1994: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1995: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26945, port 26945.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1996: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1997: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27048, port 27048.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1998: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 1999: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27048, port 27048.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2000: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2001: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27048, port 27048.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2002: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2003: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27048, port 27048.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2004: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2005: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27148, port 27148.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2006: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2007: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27148, port 27148.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2008: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2009: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27148, port 27148.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2010: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2011: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27148, port 27148.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2012: `step 3`

Passes: stock 3, port 3 (ran 3).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<30>>
```

</details>

### Step 2013: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27263, port 27263.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2014: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2015: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27263, port 27263.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2016: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2017: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27263, port 27263.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2018: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2019: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27263, port 27263.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2020: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2021: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27364, port 27364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2022: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2023: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27364, port 27364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2024: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2025: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27364, port 27364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2026: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2027: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27364, port 27364.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2028: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2029: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27460, port 27460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2030: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2031: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27460, port 27460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2032: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2033: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27460, port 27460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2034: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2035: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27460, port 27460.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2036: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2037: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27562, port 27562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2038: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2039: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27562, port 27562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2040: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2041: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27562, port 27562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2042: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2043: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27562, port 27562.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2044: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2045: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27658, port 27658.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2046: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2047: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27658, port 27658.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2048: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2049: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27658, port 27658.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2050: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2051: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27658, port 27658.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2052: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2053: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27763, port 27763.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2054: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2055: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27763, port 27763.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2056: `step 3`

Passes: stock 3, port 3 (ran 3).

No output.

### Step 2057: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27763, port 27763.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2058: `Idler: score`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Idler has returned from the void.

<<20>>
```

</details>

#### Idler

Same on both (19 lines).

<details><summary>output</summary>

```text
You are Idler the Combatant, level 10, 17 years old (0 hours).
Race: human  Sex: male  Class: warrior
You have 30/500 hit, 102/500 mana, 141/500 movement.
You have 14 practices and 12 training sessions.
You are carrying 5/55 items with weight 14/275 pounds.
Str: 16(20)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
You have scored 10000 exp, and have 0 gold and 0 silver coins.
You need 1000 exp to level.
Wimpy set to 0 hit points.
You are thirsty.
You are hungry.
You are standing.
You are barely protected from piercing.
You are barely protected from bashing.
You are barely protected from slashing.
You are defenseless against magic.
Alignment: 0.  You are neutral.

<<30>>
```

</details>

### Step 2059: `Idler: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idler

Same on both (6 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: armor
Spell: giant strength
Spell: bless

<<30>>
```

</details>

### Step 2060: `Idler: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idler

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
     a map of the city of Midgaard
     (Glowing) a war banner

<<30>>
```

</details>

### Step 2061: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
     A hooded brass lantern has been left here.
Idler the Combatant is here.
There is a wimpy aggressive monster leashed here.
There is an aggressive monster leashed here.

<<20>>
```

</details>

### Step 2062: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27767, port 27767.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 2063: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| 1.1 | login Harnessimp | changed | Give me a password for Harnessimp:␠ / Please retype passwor… | Give me a password for Harnessimp: Please retype password: … | DIVERGENCE | Task 11 | The imp's new-password prompt and its retype get no \n\r after the typed line (stock comm.c 1751-1753 and 1782-1784). Smoke hunk 1.1; not fixed here. |
| 1.2 | login Harnessimp | changed | What is your race (help for more information)? What is your… | What is your race (help for more information)? What is your… | DIVERGENCE | Task 11 | The class list ends "warrior ]:" in the port; stock joins the names with single spaces (comm.c 1884-1891). Smoke hunk 1.2. |
| 1.3 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd's "[Hit Return to continue]" loses "[H" to the port's color codes. Smoke hunk 1.3. |
| 1.4 | login Harnessimp | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | The port prints "Terminal Type is ANSI ..." after the motd; stock CON_READ_MOTD (comm.c 2062-2130) does not. Smoke hunk 1.4. |
| 3.1 | Harnessimp: quit | timing | ended at pass 1 | ended at pass 2 | DIVERGENCE | Task 11 | The imp's `quit` closes the socket one pass late in the port (stock act_comm.c 1428 closes it in the same pass). Smoke hunk 3.1. |
| 4.1 | login Harnessimp | changed |  [Hit Return to continue] |  it Return to continue] | DIVERGENCE | Task 12 | The imotd's "[Hit Return to continue]" loses "[H" (the second login, as an immortal). Smoke hunk 4.1. |
| 4.2 | login Harnessimp | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The motd after the imotd loses "[H" the same way. Smoke hunk 4.2. |
| 4.3 | login Harnessimp | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | The terminal-type line again, at the imp's second login. Smoke hunk 4.3. |
| 6.1 | login Idler | changed | Give me a password for Idler:␠ / Please retype password:␠ /… | Give me a password for Idler: Please retype password: The f… | DIVERGENCE | Task 11 | The mortal's new-password prompt and its retype get no \n\r after the typed line (stock comm.c 1751-1753 and 1782-1784). Same as hunk 1.1 (smoke 1.1), for the second new character; not fixed here. |
| 6.2 | login Idler | changed | What is your race (help for more information)? What is your… | What is your race (help for more information)? What is your… | DIVERGENCE | Task 11 | The class list ends "warrior ]:" in the port at the mortal's creation (stock comm.c 1884-1891 joins with single spaces). Same as hunk 1.2 (smoke 1.2). |
| 6.3 | login Idler | changed | [Hit Return to continue] | it Return to continue] | DIVERGENCE | Task 12 | The mortal's motd "[Hit Return to continue]" loses "[H" to the port's color codes. Same as hunk 1.3 (smoke 1.3). |
| 6.4 | login Idler | port only | (none) |  /  / Terminal Type is ANSI (80 columns, 24 rows) | DIVERGENCE | Task 11 | The port prints "Terminal Type is ANSI ..." after the mortal's motd; stock CON_READ_MOTD (comm.c 2062-2130) does not. Same as hunk 1.4 (smoke 1.4). |

### Triage notes

- **No DRIFT START.** The setup seed (1020) ends with an rngcheck at 769 on both servers. The idle seed (1021) has 1,002 rngchecks: 1,001 over the 4,000 idle passes, one every 4 passes, and one after the mortal types again. All agree; the last reads 27,767 on both.
- **Draw by draw.** A per-call trace (the same tools as the `idle` report) was taken for the first 1,200 idle passes, in a run cut to 300 checks. All 9,081 draws match in pass, value, update loop and caller: mobile_update 7,660 (79 in spec_cast_adept), aggr_update 1,267, char_update 106 (hit_gain 6, mana_gain 14, and 86 number_range(0, 4) for affect strength, update.c 713), weather_update 30, area_update 12 (create_mobile 10), and obj_update 6 (the lantern's fireproof affect, update.c 869).
- **What the mortal adds.** Stock char_update skips an immortal for the light, the idle timer, the void and the conditions (update.c 662-705). gain_condition returns at once for one (update.c 337-338), and aggr_update skips one (update.c 1016-1020). So a level-10 mortal (advanced by the imp) waits here too, with no input for 4,000 passes. Every line it and the imp got matches, at the same pass:
  - conditions: "You are sober.", then "You are hungry." and "You are thirsty." each hour (update.c 333-366);
  - the torch with 7 hours left: "A torch flickers." five times, then "A torch flickers and goes out." to the mortal and "A torch goes out." to the imp (update.c 664-679);
  - decay (update.c 903-981): the blueberry danish and the cinnamon roll end in the same hour, and both servers print the danish first (object_list is newest first; db.c create_object prepends); the biscuit on the floor and the bread in the mortal's hands decompose later;
  - affects (update.c 707-733): "The white aura around your body fades.", "You feel yourself slow down.", and "You have lost your peace of mind." once each for the imp and the mortal (calm gives two affects of one type that end in the same hour, so the paf_next rule prints one line), then "A hooded brass lantern's protective aura fades." (obj_update, update.c 863-900);
  - the void after 12 hours: "Idler disappears into the void." and "You disappear into the void." (update.c 684-699), then "Idler has returned from the void." when the mortal types `score` (comm.c stop_idling);
  - hit and mana gain draw for the mortal below its maximums (update.c 147-285); its final `score`, `affects` and `inventory` match.
- **aggr_update.** The aggressive monster (3704, school.are, level 1, sentinel) sees the level-10 mortal, so it draws number_bits(1) in every pass (4 draws per check), then finds no victim (`ch->level >= vch->level - 5` fails: update.c 1053), so there is no fight. The wimpy aggressive monster (3705) stops at ACT_WIMPY for an awake mortal (update.c 1035) and draws nothing on either server.
- **Setup commands.** The first run typed `mset` and `sset`. Stock has neither in cmd_table (it answers "Huh?") and reaches them through `set char` and `set skill` (act_wiz.c do_set). The port keeps `mset` and `sset` as immortal extras (owner ruling, "Port extras kept"). The scenario now types `set char` and `set skill`, so this report has no such hunk.
- **The 12 hunks not allowed are smoke's login hunks.** The imp is made as smoke does (1.1-1.4, 3.1, 4.1-4.3), and the mortal is a new character (6.1-6.4, the same four as 1.1-1.4). Tasks 11 and 12 own them. They come before the seed.
- 2,063 steps, 4,236 passes on each server.
