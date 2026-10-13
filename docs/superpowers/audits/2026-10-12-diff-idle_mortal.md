# Differential run: `idle_mortal`

| | |
|---|---|
| Scenario | `idle_mortal` |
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
| Steps | 2063, 4235 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Idler | 13 / 13 |  | telnet |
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
| 61 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 96 / 96 | same |
| 62 | step 3 | 3 / 3 |  | same |
| 63 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 64 | step 3 | 3 / 3 |  | same |
| 65 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 66 | step 3 | 3 / 3 |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 108 / 108 | same |
| 68 | step 3 | 3 / 3 |  | same |
| 69 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 204 / 204 | same |
| 70 | step 3 | 3 / 3 |  | same |
| 71 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 208 / 208 | same |
| 72 | step 3 | 3 / 3 |  | same |
| 73 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 212 / 212 | same |
| 74 | step 3 | 3 / 3 |  | same |
| 75 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 216 / 216 | same |
| 76 | step 3 | 3 / 3 |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 304 / 304 | same |
| 78 | step 3 | 3 / 3 |  | same |
| 79 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 308 / 308 | same |
| 80 | step 3 | 3 / 3 |  | same |
| 81 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 312 / 312 | same |
| 82 | step 3 | 3 / 3 |  | same |
| 83 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 316 / 316 | same |
| 84 | step 3 | 3 / 3 |  | same |
| 85 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 411 / 411 | same |
| 86 | step 3 | 3 / 3 |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 415 / 415 | same |
| 88 | step 3 | 3 / 3 |  | same |
| 89 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 419 / 419 | same |
| 90 | step 3 | 3 / 3 |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 423 / 423 | same |
| 92 | step 3 | 3 / 3 |  | same |
| 93 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 549 / 549 | same |
| 94 | step 3 | 3 / 3 |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 553 / 553 | same |
| 96 | step 3 | 3 / 3 |  | same |
| 97 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 557 / 557 | same |
| 98 | step 3 | 3 / 3 |  | same |
| 99 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 561 / 561 | same |
| 100 | step 3 | 3 / 3 |  | same |
| 101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 649 / 649 | same |
| 102 | step 3 | 3 / 3 |  | same |
| 103 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 653 / 653 | same |
| 104 | step 3 | 3 / 3 |  | same |
| 105 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 657 / 657 | same |
| 106 | step 3 | 3 / 3 |  | same |
| 107 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 661 / 661 | same |
| 108 | step 3 | 3 / 3 |  | same |
| 109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 753 / 753 | same |
| 110 | step 3 | 3 / 3 |  | same |
| 111 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 757 / 757 | same |
| 112 | step 3 | 3 / 3 |  | same |
| 113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 761 / 761 | same |
| 114 | step 3 | 3 / 3 |  | same |
| 115 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 765 / 765 | same |
| 116 | step 3 | 3 / 3 |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 861 / 861 | same |
| 118 | step 3 | 3 / 3 |  | same |
| 119 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 865 / 865 | same |
| 120 | step 3 | 3 / 3 |  | same |
| 121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 869 / 869 | same |
| 122 | step 3 | 3 / 3 |  | same |
| 123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 873 / 873 | same |
| 124 | step 3 | 3 / 3 |  | same |
| 125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 967 / 967 | same |
| 126 | step 3 | 3 / 3 |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 971 / 971 | same |
| 128 | step 3 | 3 / 3 |  | same |
| 129 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 975 / 975 | same |
| 130 | step 3 | 3 / 3 |  | same |
| 131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 979 / 979 | same |
| 132 | step 3 | 3 / 3 |  | same |
| 133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1078 / 1078 | same |
| 134 | step 3 | 3 / 3 |  | same |
| 135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1082 / 1082 | same |
| 136 | step 3 | 3 / 3 |  | same |
| 137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1086 / 1086 | same |
| 138 | step 3 | 3 / 3 |  | same |
| 139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1090 / 1090 | same |
| 140 | step 3 | 3 / 3 |  | same |
| 141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1194 / 1194 | same |
| 142 | step 3 | 3 / 3 |  | same |
| 143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1198 / 1198 | same |
| 144 | step 3 | 3 / 3 |  | same |
| 145 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1202 / 1202 | same |
| 146 | step 3 | 3 / 3 |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1206 / 1206 | same |
| 148 | step 3 | 3 / 3 |  | same |
| 149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1303 / 1303 | same |
| 150 | step 3 | 3 / 3 |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1307 / 1307 | same |
| 152 | step 3 | 3 / 3 |  | same |
| 153 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1311 / 1311 | same |
| 154 | step 3 | 3 / 3 |  | same |
| 155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1315 / 1315 | same |
| 156 | step 3 | 3 / 3 |  | same |
| 157 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1407 / 1407 | same |
| 158 | step 3 | 3 / 3 |  | same |
| 159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1411 / 1411 | same |
| 160 | step 3 | 3 / 3 |  | same |
| 161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1415 / 1415 | same |
| 162 | step 3 | 3 / 3 |  | same |
| 163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1419 / 1419 | same |
| 164 | step 3 | 3 / 3 |  | same |
| 165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1516 / 1516 | same |
| 166 | step 3 | 3 / 3 |  | same |
| 167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1520 / 1520 | same |
| 168 | step 3 | 3 / 3 |  | same |
| 169 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1524 / 1524 | same |
| 170 | step 3 | 3 / 3 |  | same |
| 171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1528 / 1528 | same |
| 172 | step 3 | 3 / 3 |  | same |
| 173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1626 / 1626 | same |
| 174 | step 3 | 3 / 3 |  | same |
| 175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1630 / 1630 | same |
| 176 | step 3 | 3 / 3 |  | same |
| 177 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1634 / 1634 | same |
| 178 | step 3 | 3 / 3 |  | same |
| 179 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1638 / 1638 | same |
| 180 | step 3 | 3 / 3 |  | same |
| 181 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1735 / 1735 | same |
| 182 | step 3 | 3 / 3 |  | same |
| 183 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1739 / 1739 | same |
| 184 | step 3 | 3 / 3 |  | same |
| 185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1743 / 1743 | same |
| 186 | step 3 | 3 / 3 |  | same |
| 187 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1747 / 1747 | same |
| 188 | step 3 | 3 / 3 |  | same |
| 189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1837 / 1837 | same |
| 190 | step 3 | 3 / 3 |  | same |
| 191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1841 / 1841 | same |
| 192 | step 3 | 3 / 3 |  | same |
| 193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1845 / 1845 | same |
| 194 | step 3 | 3 / 3 |  | same |
| 195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1849 / 1849 | same |
| 196 | step 3 | 3 / 3 |  | same |
| 197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1943 / 1943 | same |
| 198 | step 3 | 3 / 3 |  | same |
| 199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1947 / 1947 | same |
| 200 | step 3 | 3 / 3 |  | same |
| 201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1951 / 1951 | same |
| 202 | step 3 | 3 / 3 |  | same |
| 203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1955 / 1955 | same |
| 204 | step 3 | 3 / 3 |  | same |
| 205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2062 / 2062 | same |
| 206 | step 3 | 3 / 3 |  | same |
| 207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2066 / 2066 | same |
| 208 | step 3 | 3 / 3 |  | same |
| 209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2070 / 2070 | same |
| 210 | step 3 | 3 / 3 |  | same |
| 211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2074 / 2074 | same |
| 212 | step 3 | 3 / 3 |  | same |
| 213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2211 / 2211 | same |
| 214 | step 3 | 3 / 3 |  | same |
| 215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2215 / 2215 | same |
| 216 | step 3 | 3 / 3 |  | same |
| 217 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2219 / 2219 | same |
| 218 | step 3 | 3 / 3 |  | same |
| 219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2223 / 2223 | same |
| 220 | step 3 | 3 / 3 |  | same |
| 221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2327 / 2327 | same |
| 222 | step 3 | 3 / 3 |  | same |
| 223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2331 / 2331 | same |
| 224 | step 3 | 3 / 3 |  | same |
| 225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2335 / 2335 | same |
| 226 | step 3 | 3 / 3 |  | same |
| 227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2339 / 2339 | same |
| 228 | step 3 | 3 / 3 |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2442 / 2442 | same |
| 230 | step 3 | 3 / 3 |  | same |
| 231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2446 / 2446 | same |
| 232 | step 3 | 3 / 3 |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2450 / 2450 | same |
| 234 | step 3 | 3 / 3 |  | same |
| 235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2454 / 2454 | same |
| 236 | step 3 | 3 / 3 |  | same |
| 237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2562 / 2562 | same |
| 238 | step 3 | 3 / 3 |  | same |
| 239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2566 / 2566 | same |
| 240 | step 3 | 3 / 3 |  | same |
| 241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2570 / 2570 | same |
| 242 | step 3 | 3 / 3 |  | same |
| 243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2574 / 2574 | same |
| 244 | step 3 | 3 / 3 |  | same |
| 245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2690 / 2690 | same |
| 246 | step 3 | 3 / 3 |  | same |
| 247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2694 / 2694 | same |
| 248 | step 3 | 3 / 3 |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2698 / 2698 | same |
| 250 | step 3 | 3 / 3 |  | same |
| 251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2702 / 2702 | same |
| 252 | step 3 | 3 / 3 |  | same |
| 253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2802 / 2802 | same |
| 254 | step 3 | 3 / 3 |  | same |
| 255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2806 / 2806 | same |
| 256 | step 3 | 3 / 3 |  | same |
| 257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2810 / 2810 | same |
| 258 | step 3 | 3 / 3 |  | same |
| 259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2814 / 2814 | same |
| 260 | step 3 | 3 / 3 |  | same |
| 261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2913 / 2913 | same |
| 262 | step 3 | 3 / 3 |  | same |
| 263 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2917 / 2917 | same |
| 264 | step 3 | 3 / 3 |  | same |
| 265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2921 / 2921 | same |
| 266 | step 3 | 3 / 3 |  | same |
| 267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2925 / 2925 | same |
| 268 | step 3 | 3 / 3 |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3029 / 3029 | same |
| 270 | step 3 | 3 / 3 |  | same |
| 271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3033 / 3033 | same |
| 272 | step 3 | 3 / 3 |  | same |
| 273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3037 / 3037 | same |
| 274 | step 3 | 3 / 3 |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3041 / 3041 | same |
| 276 | step 3 | 3 / 3 |  | same |
| 277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3142 / 3142 | same |
| 278 | step 3 | 3 / 3 |  | same |
| 279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3146 / 3146 | same |
| 280 | step 3 | 3 / 3 |  | same |
| 281 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3150 / 3150 | same |
| 282 | step 3 | 3 / 3 |  | same |
| 283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3154 / 3154 | same |
| 284 | step 3 | 3 / 3 |  | same |
| 285 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3255 / 3255 | same |
| 286 | step 3 | 3 / 3 |  | same |
| 287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3259 / 3259 | same |
| 288 | step 3 | 3 / 3 |  | same |
| 289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3263 / 3263 | same |
| 290 | step 3 | 3 / 3 |  | same |
| 291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3267 / 3267 | same |
| 292 | step 3 | 3 / 3 |  | same |
| 293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3362 / 3362 | same |
| 294 | step 3 | 3 / 3 |  | same |
| 295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3366 / 3366 | same |
| 296 | step 3 | 3 / 3 |  | same |
| 297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3370 / 3370 | same |
| 298 | step 3 | 3 / 3 |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3374 / 3374 | same |
| 300 | step 3 | 3 / 3 |  | same |
| 301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3475 / 3475 | same |
| 302 | step 3 | 3 / 3 |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3479 / 3479 | same |
| 304 | step 3 | 3 / 3 |  | same |
| 305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3483 / 3483 | same |
| 306 | step 3 | 3 / 3 |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3487 / 3487 | same |
| 308 | step 3 | 3 / 3 |  | same |
| 309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3583 / 3583 | same |
| 310 | step 3 | 3 / 3 |  | same |
| 311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3587 / 3587 | same |
| 312 | step 3 | 3 / 3 |  | same |
| 313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3591 / 3591 | same |
| 314 | step 3 | 3 / 3 |  | same |
| 315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3595 / 3595 | same |
| 316 | step 3 | 3 / 3 |  | same |
| 317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3698 / 3698 | same |
| 318 | step 3 | 3 / 3 |  | same |
| 319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3702 / 3702 | same |
| 320 | step 3 | 3 / 3 |  | same |
| 321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3706 / 3706 | same |
| 322 | step 3 | 3 / 3 |  | same |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3710 / 3710 | same |
| 324 | step 3 | 3 / 3 |  | same |
| 325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3809 / 3809 | same |
| 326 | step 3 | 3 / 3 |  | same |
| 327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3813 / 3813 | same |
| 328 | step 3 | 3 / 3 |  | same |
| 329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3817 / 3817 | same |
| 330 | step 3 | 3 / 3 |  | same |
| 331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3821 / 3821 | same |
| 332 | step 3 | 3 / 3 |  | same |
| 333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3945 / 3945 | same |
| 334 | step 3 | 3 / 3 |  | same |
| 335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3949 / 3949 | same |
| 336 | step 3 | 3 / 3 |  | same |
| 337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3953 / 3953 | same |
| 338 | step 3 | 3 / 3 |  | same |
| 339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3957 / 3957 | same |
| 340 | step 3 | 3 / 3 |  | same |
| 341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4062 / 4062 | same |
| 342 | step 3 | 3 / 3 |  | same |
| 343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4066 / 4066 | same |
| 344 | step 3 | 3 / 3 |  | same |
| 345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4070 / 4070 | same |
| 346 | step 3 | 3 / 3 |  | same |
| 347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4074 / 4074 | same |
| 348 | step 3 | 3 / 3 |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4183 / 4183 | same |
| 350 | step 3 | 3 / 3 |  | same |
| 351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4187 / 4187 | same |
| 352 | step 3 | 3 / 3 |  | same |
| 353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4191 / 4191 | same |
| 354 | step 3 | 3 / 3 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4195 / 4195 | same |
| 356 | step 3 | 3 / 3 |  | same |
| 357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4289 / 4289 | same |
| 358 | step 3 | 3 / 3 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4293 / 4293 | same |
| 360 | step 3 | 3 / 3 |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4297 / 4297 | same |
| 362 | step 3 | 3 / 3 |  | same |
| 363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4301 / 4301 | same |
| 364 | step 3 | 3 / 3 |  | same |
| 365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4397 / 4397 | same |
| 366 | step 3 | 3 / 3 |  | same |
| 367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4401 / 4401 | same |
| 368 | step 3 | 3 / 3 |  | same |
| 369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4405 / 4405 | same |
| 370 | step 3 | 3 / 3 |  | same |
| 371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4409 / 4409 | same |
| 372 | step 3 | 3 / 3 |  | same |
| 373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4505 / 4505 | same |
| 374 | step 3 | 3 / 3 |  | same |
| 375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4509 / 4509 | same |
| 376 | step 3 | 3 / 3 |  | same |
| 377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4513 / 4513 | same |
| 378 | step 3 | 3 / 3 |  | same |
| 379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4517 / 4517 | same |
| 380 | step 3 | 3 / 3 |  | same |
| 381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4617 / 4617 | same |
| 382 | step 3 | 3 / 3 |  | same |
| 383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4621 / 4621 | same |
| 384 | step 3 | 3 / 3 |  | same |
| 385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4625 / 4625 | same |
| 386 | step 3 | 3 / 3 |  | same |
| 387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4629 / 4629 | same |
| 388 | step 3 | 3 / 3 |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4744 / 4744 | same |
| 390 | step 3 | 3 / 3 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4748 / 4748 | same |
| 392 | step 3 | 3 / 3 |  | same |
| 393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4752 / 4752 | same |
| 394 | step 3 | 3 / 3 |  | same |
| 395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4756 / 4756 | same |
| 396 | step 3 | 3 / 3 |  | same |
| 397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4855 / 4855 | same |
| 398 | step 3 | 3 / 3 |  | same |
| 399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4859 / 4859 | same |
| 400 | step 3 | 3 / 3 |  | same |
| 401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4863 / 4863 | same |
| 402 | step 3 | 3 / 3 |  | same |
| 403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4867 / 4867 | same |
| 404 | step 3 | 3 / 3 |  | same |
| 405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4965 / 4965 | same |
| 406 | step 3 | 3 / 3 |  | same |
| 407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4969 / 4969 | same |
| 408 | step 3 | 3 / 3 |  | same |
| 409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4973 / 4973 | same |
| 410 | step 3 | 3 / 3 |  | same |
| 411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4977 / 4977 | same |
| 412 | step 3 | 3 / 3 |  | same |
| 413 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5082 / 5082 | same |
| 414 | step 3 | 3 / 3 |  | same |
| 415 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5086 / 5086 | same |
| 416 | step 3 | 3 / 3 |  | same |
| 417 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5090 / 5090 | same |
| 418 | step 3 | 3 / 3 |  | same |
| 419 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5094 / 5094 | same |
| 420 | step 3 | 3 / 3 |  | same |
| 421 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5203 / 5203 | same |
| 422 | step 3 | 3 / 3 |  | same |
| 423 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5207 / 5207 | same |
| 424 | step 3 | 3 / 3 |  | same |
| 425 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5211 / 5211 | same |
| 426 | step 3 | 3 / 3 |  | same |
| 427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5215 / 5215 | same |
| 428 | step 3 | 3 / 3 |  | same |
| 429 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5308 / 5308 | same |
| 430 | step 3 | 3 / 3 |  | same |
| 431 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5312 / 5312 | same |
| 432 | step 3 | 3 / 3 |  | same |
| 433 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5316 / 5316 | same |
| 434 | step 3 | 3 / 3 |  | same |
| 435 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5320 / 5320 | same |
| 436 | step 3 | 3 / 3 |  | same |
| 437 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5424 / 5424 | same |
| 438 | step 3 | 3 / 3 |  | same |
| 439 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5428 / 5428 | same |
| 440 | step 3 | 3 / 3 |  | same |
| 441 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5432 / 5432 | same |
| 442 | step 3 | 3 / 3 |  | same |
| 443 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5436 / 5436 | same |
| 444 | step 3 | 3 / 3 |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5539 / 5539 | same |
| 446 | step 3 | 3 / 3 |  | same |
| 447 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5543 / 5543 | same |
| 448 | step 3 | 3 / 3 |  | same |
| 449 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5547 / 5547 | same |
| 450 | step 3 | 3 / 3 |  | same |
| 451 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5551 / 5551 | same |
| 452 | step 3 | 3 / 3 |  | same |
| 453 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5697 / 5697 | same |
| 454 | step 3 | 3 / 3 |  | same |
| 455 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5701 / 5701 | same |
| 456 | step 3 | 3 / 3 |  | same |
| 457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5705 / 5705 | same |
| 458 | step 3 | 3 / 3 |  | same |
| 459 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5709 / 5709 | same |
| 460 | step 3 | 3 / 3 |  | same |
| 461 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5808 / 5808 | same |
| 462 | step 3 | 3 / 3 |  | same |
| 463 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5812 / 5812 | same |
| 464 | step 3 | 3 / 3 |  | same |
| 465 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5816 / 5816 | same |
| 466 | step 3 | 3 / 3 |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5820 / 5820 | same |
| 468 | step 3 | 3 / 3 |  | same |
| 469 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5920 / 5920 | same |
| 470 | step 3 | 3 / 3 |  | same |
| 471 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5924 / 5924 | same |
| 472 | step 3 | 3 / 3 |  | same |
| 473 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5928 / 5928 | same |
| 474 | step 3 | 3 / 3 |  | same |
| 475 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5932 / 5932 | same |
| 476 | step 3 | 3 / 3 |  | same |
| 477 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6031 / 6031 | same |
| 478 | step 3 | 3 / 3 |  | same |
| 479 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6035 / 6035 | same |
| 480 | step 3 | 3 / 3 |  | same |
| 481 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6039 / 6039 | same |
| 482 | step 3 | 3 / 3 |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6043 / 6043 | same |
| 484 | step 3 | 3 / 3 |  | same |
| 485 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6139 / 6139 | same |
| 486 | step 3 | 3 / 3 |  | same |
| 487 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6143 / 6143 | same |
| 488 | step 3 | 3 / 3 |  | same |
| 489 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6147 / 6147 | same |
| 490 | step 3 | 3 / 3 |  | same |
| 491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6151 / 6151 | same |
| 492 | step 3 | 3 / 3 |  | same |
| 493 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6259 / 6259 | same |
| 494 | step 3 | 3 / 3 |  | same |
| 495 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6263 / 6263 | same |
| 496 | step 3 | 3 / 3 |  | same |
| 497 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6267 / 6267 | same |
| 498 | step 3 | 3 / 3 |  | same |
| 499 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6271 / 6271 | same |
| 500 | step 3 | 3 / 3 |  | same |
| 501 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6374 / 6374 | same |
| 502 | step 3 | 3 / 3 |  | same |
| 503 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6378 / 6378 | same |
| 504 | step 3 | 3 / 3 |  | same |
| 505 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6382 / 6382 | same |
| 506 | step 3 | 3 / 3 |  | same |
| 507 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6386 / 6386 | same |
| 508 | step 3 | 3 / 3 |  | same |
| 509 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6479 / 6479 | same |
| 510 | step 3 | 3 / 3 |  | same |
| 511 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6483 / 6483 | same |
| 512 | step 3 | 3 / 3 |  | same |
| 513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6487 / 6487 | same |
| 514 | step 3 | 3 / 3 |  | same |
| 515 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6491 / 6491 | same |
| 516 | step 3 | 3 / 3 |  | same |
| 517 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6594 / 6594 | same |
| 518 | step 3 | 3 / 3 |  | same |
| 519 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6598 / 6598 | same |
| 520 | step 3 | 3 / 3 |  | same |
| 521 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6602 / 6602 | same |
| 522 | step 3 | 3 / 3 |  | same |
| 523 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6606 / 6606 | same |
| 524 | step 3 | 3 / 3 |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6707 / 6707 | same |
| 526 | step 3 | 3 / 3 |  | same |
| 527 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6711 / 6711 | same |
| 528 | step 3 | 3 / 3 |  | same |
| 529 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6715 / 6715 | same |
| 530 | step 3 | 3 / 3 |  | same |
| 531 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6719 / 6719 | same |
| 532 | step 3 | 3 / 3 |  | same |
| 533 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6825 / 6825 | same |
| 534 | step 3 | 3 / 3 |  | same |
| 535 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6829 / 6829 | same |
| 536 | step 3 | 3 / 3 |  | same |
| 537 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6833 / 6833 | same |
| 538 | step 3 | 3 / 3 |  | same |
| 539 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6837 / 6837 | same |
| 540 | step 3 | 3 / 3 |  | same |
| 541 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6949 / 6949 | same |
| 542 | step 3 | 3 / 3 |  | same |
| 543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6953 / 6953 | same |
| 544 | step 3 | 3 / 3 |  | same |
| 545 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6957 / 6957 | same |
| 546 | step 3 | 3 / 3 |  | same |
| 547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6961 / 6961 | same |
| 548 | step 3 | 3 / 3 |  | same |
| 549 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7066 / 7066 | same |
| 550 | step 3 | 3 / 3 |  | same |
| 551 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7070 / 7070 | same |
| 552 | step 3 | 3 / 3 |  | same |
| 553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7074 / 7074 | same |
| 554 | step 3 | 3 / 3 |  | same |
| 555 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7078 / 7078 | same |
| 556 | step 3 | 3 / 3 |  | same |
| 557 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7181 / 7181 | same |
| 558 | step 3 | 3 / 3 |  | same |
| 559 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7185 / 7185 | same |
| 560 | step 3 | 3 / 3 |  | same |
| 561 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7189 / 7189 | same |
| 562 | step 3 | 3 / 3 |  | same |
| 563 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7193 / 7193 | same |
| 564 | step 3 | 3 / 3 |  | same |
| 565 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7295 / 7295 | same |
| 566 | step 3 | 3 / 3 |  | same |
| 567 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7299 / 7299 | same |
| 568 | step 3 | 3 / 3 |  | same |
| 569 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7303 / 7303 | same |
| 570 | step 3 | 3 / 3 |  | same |
| 571 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7307 / 7307 | same |
| 572 | step 3 | 3 / 3 |  | same |
| 573 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7430 / 7430 | same |
| 574 | step 3 | 3 / 3 |  | same |
| 575 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7434 / 7434 | same |
| 576 | step 3 | 3 / 3 |  | same |
| 577 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7438 / 7438 | same |
| 578 | step 3 | 3 / 3 |  | same |
| 579 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7442 / 7442 | same |
| 580 | step 3 | 3 / 3 |  | same |
| 581 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7543 / 7543 | same |
| 582 | step 3 | 3 / 3 |  | same |
| 583 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7547 / 7547 | same |
| 584 | step 3 | 3 / 3 |  | same |
| 585 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7551 / 7551 | same |
| 586 | step 3 | 3 / 3 |  | same |
| 587 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7555 / 7555 | same |
| 588 | step 3 | 3 / 3 |  | same |
| 589 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7664 / 7664 | same |
| 590 | step 3 | 3 / 3 |  | same |
| 591 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7668 / 7668 | same |
| 592 | step 3 | 3 / 3 |  | same |
| 593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7672 / 7672 | same |
| 594 | step 3 | 3 / 3 |  | same |
| 595 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7676 / 7676 | same |
| 596 | step 3 | 3 / 3 |  | same |
| 597 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7785 / 7785 | same |
| 598 | step 3 | 3 / 3 |  | same |
| 599 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7789 / 7789 | same |
| 600 | step 3 | 3 / 3 |  | same |
| 601 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7793 / 7793 | same |
| 602 | step 3 | 3 / 3 |  | same |
| 603 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7797 / 7797 | same |
| 604 | step 3 | 3 / 3 |  | same |
| 605 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7906 / 7906 | same |
| 606 | step 3 | 3 / 3 |  | same |
| 607 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7910 / 7910 | same |
| 608 | step 3 | 3 / 3 |  | same |
| 609 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7914 / 7914 | same |
| 610 | step 3 | 3 / 3 |  | same |
| 611 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7918 / 7918 | same |
| 612 | step 3 | 3 / 3 |  | same |
| 613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8027 / 8027 | same |
| 614 | step 3 | 3 / 3 |  | same |
| 615 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8031 / 8031 | same |
| 616 | step 3 | 3 / 3 |  | same |
| 617 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8035 / 8035 | same |
| 618 | step 3 | 3 / 3 |  | same |
| 619 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8039 / 8039 | same |
| 620 | step 3 | 3 / 3 |  | same |
| 621 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8140 / 8140 | same |
| 622 | step 3 | 3 / 3 |  | same |
| 623 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8144 / 8144 | same |
| 624 | step 3 | 3 / 3 |  | same |
| 625 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8148 / 8148 | same |
| 626 | step 3 | 3 / 3 |  | same |
| 627 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8152 / 8152 | same |
| 628 | step 3 | 3 / 3 |  | same |
| 629 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8268 / 8268 | same |
| 630 | step 3 | 3 / 3 |  | same |
| 631 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8272 / 8272 | same |
| 632 | step 3 | 3 / 3 |  | same |
| 633 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8276 / 8276 | same |
| 634 | step 3 | 3 / 3 |  | same |
| 635 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8280 / 8280 | same |
| 636 | step 3 | 3 / 3 |  | same |
| 637 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8394 / 8394 | same |
| 638 | step 3 | 3 / 3 |  | same |
| 639 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8398 / 8398 | same |
| 640 | step 3 | 3 / 3 |  | same |
| 641 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8402 / 8402 | same |
| 642 | step 3 | 3 / 3 |  | same |
| 643 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8406 / 8406 | same |
| 644 | step 3 | 3 / 3 |  | same |
| 645 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8506 / 8506 | same |
| 646 | step 3 | 3 / 3 |  | same |
| 647 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8510 / 8510 | same |
| 648 | step 3 | 3 / 3 |  | same |
| 649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8514 / 8514 | same |
| 650 | step 3 | 3 / 3 |  | same |
| 651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8518 / 8518 | same |
| 652 | step 3 | 3 / 3 |  | same |
| 653 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8621 / 8621 | same |
| 654 | step 3 | 3 / 3 |  | same |
| 655 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8625 / 8625 | same |
| 656 | step 3 | 3 / 3 |  | same |
| 657 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8629 / 8629 | same |
| 658 | step 3 | 3 / 3 |  | same |
| 659 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8633 / 8633 | same |
| 660 | step 3 | 3 / 3 |  | same |
| 661 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8723 / 8723 | same |
| 662 | step 3 | 3 / 3 |  | same |
| 663 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8727 / 8727 | same |
| 664 | step 3 | 3 / 3 |  | same |
| 665 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8731 / 8731 | same |
| 666 | step 3 | 3 / 3 |  | same |
| 667 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8735 / 8735 | same |
| 668 | step 3 | 3 / 3 |  | same |
| 669 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8839 / 8839 | same |
| 670 | step 3 | 3 / 3 |  | same |
| 671 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8843 / 8843 | same |
| 672 | step 3 | 3 / 3 |  | same |
| 673 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8847 / 8847 | same |
| 674 | step 3 | 3 / 3 |  | same |
| 675 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8851 / 8851 | same |
| 676 | step 3 | 3 / 3 |  | same |
| 677 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8950 / 8950 | same |
| 678 | step 3 | 3 / 3 |  | same |
| 679 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8954 / 8954 | same |
| 680 | step 3 | 3 / 3 |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8958 / 8958 | same |
| 682 | step 3 | 3 / 3 |  | same |
| 683 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8962 / 8962 | same |
| 684 | step 3 | 3 / 3 |  | same |
| 685 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9070 / 9070 | same |
| 686 | step 3 | 3 / 3 |  | same |
| 687 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9074 / 9074 | same |
| 688 | step 3 | 3 / 3 |  | same |
| 689 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9078 / 9078 | same |
| 690 | step 3 | 3 / 3 |  | same |
| 691 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9082 / 9082 | same |
| 692 | step 3 | 3 / 3 |  | same |
| 693 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9220 / 9220 | same |
| 694 | step 3 | 3 / 3 |  | same |
| 695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9224 / 9224 | same |
| 696 | step 3 | 3 / 3 |  | same |
| 697 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9228 / 9228 | same |
| 698 | step 3 | 3 / 3 |  | same |
| 699 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9232 / 9232 | same |
| 700 | step 3 | 3 / 3 |  | same |
| 701 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9343 / 9343 | same |
| 702 | step 3 | 3 / 3 |  | same |
| 703 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9347 / 9347 | same |
| 704 | step 3 | 3 / 3 |  | same |
| 705 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9351 / 9351 | same |
| 706 | step 3 | 3 / 3 |  | same |
| 707 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9355 / 9355 | same |
| 708 | step 3 | 3 / 3 |  | same |
| 709 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9469 / 9469 | same |
| 710 | step 3 | 3 / 3 |  | same |
| 711 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9473 / 9473 | same |
| 712 | step 3 | 3 / 3 |  | same |
| 713 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9477 / 9477 | same |
| 714 | step 3 | 3 / 3 |  | same |
| 715 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9481 / 9481 | same |
| 716 | step 3 | 3 / 3 |  | same |
| 717 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9581 / 9581 | same |
| 718 | step 3 | 3 / 3 |  | same |
| 719 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9585 / 9585 | same |
| 720 | step 3 | 3 / 3 |  | same |
| 721 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9589 / 9589 | same |
| 722 | step 3 | 3 / 3 |  | same |
| 723 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9593 / 9593 | same |
| 724 | step 3 | 3 / 3 |  | same |
| 725 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9694 / 9694 | same |
| 726 | step 3 | 3 / 3 |  | same |
| 727 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9698 / 9698 | same |
| 728 | step 3 | 3 / 3 |  | same |
| 729 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9702 / 9702 | same |
| 730 | step 3 | 3 / 3 |  | same |
| 731 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9706 / 9706 | same |
| 732 | step 3 | 3 / 3 |  | same |
| 733 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9808 / 9808 | same |
| 734 | step 3 | 3 / 3 |  | same |
| 735 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9812 / 9812 | same |
| 736 | step 3 | 3 / 3 |  | same |
| 737 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9816 / 9816 | same |
| 738 | step 3 | 3 / 3 |  | same |
| 739 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9820 / 9820 | same |
| 740 | step 3 | 3 / 3 |  | same |
| 741 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9931 / 9931 | same |
| 742 | step 3 | 3 / 3 |  | same |
| 743 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9935 / 9935 | same |
| 744 | step 3 | 3 / 3 |  | same |
| 745 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9939 / 9939 | same |
| 746 | step 3 | 3 / 3 |  | same |
| 747 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9943 / 9943 | same |
| 748 | step 3 | 3 / 3 |  | same |
| 749 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10049 / 10049 | same |
| 750 | step 3 | 3 / 3 |  | same |
| 751 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10053 / 10053 | same |
| 752 | step 3 | 3 / 3 |  | same |
| 753 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10057 / 10057 | same |
| 754 | step 3 | 3 / 3 |  | same |
| 755 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10061 / 10061 | same |
| 756 | step 3 | 3 / 3 |  | same |
| 757 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10161 / 10161 | same |
| 758 | step 3 | 3 / 3 |  | same |
| 759 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10165 / 10165 | same |
| 760 | step 3 | 3 / 3 |  | same |
| 761 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10169 / 10169 | same |
| 762 | step 3 | 3 / 3 |  | same |
| 763 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10173 / 10173 | same |
| 764 | step 3 | 3 / 3 |  | same |
| 765 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10287 / 10287 | same |
| 766 | step 3 | 3 / 3 |  | same |
| 767 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10291 / 10291 | same |
| 768 | step 3 | 3 / 3 |  | same |
| 769 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10295 / 10295 | same |
| 770 | step 3 | 3 / 3 |  | same |
| 771 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10299 / 10299 | same |
| 772 | step 3 | 3 / 3 |  | same |
| 773 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10417 / 10417 | same |
| 774 | step 3 | 3 / 3 |  | same |
| 775 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10421 / 10421 | same |
| 776 | step 3 | 3 / 3 |  | same |
| 777 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10425 / 10425 | same |
| 778 | step 3 | 3 / 3 |  | same |
| 779 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10429 / 10429 | same |
| 780 | step 3 | 3 / 3 |  | same |
| 781 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10529 / 10529 | same |
| 782 | step 3 | 3 / 3 |  | same |
| 783 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10533 / 10533 | same |
| 784 | step 3 | 3 / 3 |  | same |
| 785 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10537 / 10537 | same |
| 786 | step 3 | 3 / 3 |  | same |
| 787 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10541 / 10541 | same |
| 788 | step 3 | 3 / 3 |  | same |
| 789 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10640 / 10640 | same |
| 790 | step 3 | 3 / 3 |  | same |
| 791 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10644 / 10644 | same |
| 792 | step 3 | 3 / 3 |  | same |
| 793 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10648 / 10648 | same |
| 794 | step 3 | 3 / 3 |  | same |
| 795 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10652 / 10652 | same |
| 796 | step 3 | 3 / 3 |  | same |
| 797 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10752 / 10752 | same |
| 798 | step 3 | 3 / 3 |  | same |
| 799 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10756 / 10756 | same |
| 800 | step 3 | 3 / 3 |  | same |
| 801 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10760 / 10760 | same |
| 802 | step 3 | 3 / 3 |  | same |
| 803 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10764 / 10764 | same |
| 804 | step 3 | 3 / 3 |  | same |
| 805 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10873 / 10873 | same |
| 806 | step 3 | 3 / 3 |  | same |
| 807 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10877 / 10877 | same |
| 808 | step 3 | 3 / 3 |  | same |
| 809 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10881 / 10881 | same |
| 810 | step 3 | 3 / 3 |  | same |
| 811 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10885 / 10885 | same |
| 812 | step 3 | 3 / 3 |  | same |
| 813 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11015 / 11015 | same |
| 814 | step 3 | 3 / 3 |  | same |
| 815 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11019 / 11019 | same |
| 816 | step 3 | 3 / 3 |  | same |
| 817 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11023 / 11023 | same |
| 818 | step 3 | 3 / 3 |  | same |
| 819 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11027 / 11027 | same |
| 820 | step 3 | 3 / 3 |  | same |
| 821 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11127 / 11127 | same |
| 822 | step 3 | 3 / 3 |  | same |
| 823 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11131 / 11131 | same |
| 824 | step 3 | 3 / 3 |  | same |
| 825 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11135 / 11135 | same |
| 826 | step 3 | 3 / 3 |  | same |
| 827 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11139 / 11139 | same |
| 828 | step 3 | 3 / 3 |  | same |
| 829 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11241 / 11241 | same |
| 830 | step 3 | 3 / 3 |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11245 / 11245 | same |
| 832 | step 3 | 3 / 3 |  | same |
| 833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11249 / 11249 | same |
| 834 | step 3 | 3 / 3 |  | same |
| 835 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11253 / 11253 | same |
| 836 | step 3 | 3 / 3 |  | same |
| 837 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11356 / 11356 | same |
| 838 | step 3 | 3 / 3 |  | same |
| 839 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11360 / 11360 | same |
| 840 | step 3 | 3 / 3 |  | same |
| 841 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11364 / 11364 | same |
| 842 | step 3 | 3 / 3 |  | same |
| 843 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11368 / 11368 | same |
| 844 | step 3 | 3 / 3 |  | same |
| 845 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11466 / 11466 | same |
| 846 | step 3 | 3 / 3 |  | same |
| 847 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11470 / 11470 | same |
| 848 | step 3 | 3 / 3 |  | same |
| 849 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11474 / 11474 | same |
| 850 | step 3 | 3 / 3 |  | same |
| 851 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11478 / 11478 | same |
| 852 | step 3 | 3 / 3 |  | same |
| 853 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11586 / 11586 | same |
| 854 | step 3 | 3 / 3 |  | same |
| 855 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11590 / 11590 | same |
| 856 | step 3 | 3 / 3 |  | same |
| 857 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11594 / 11594 | same |
| 858 | step 3 | 3 / 3 |  | same |
| 859 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11598 / 11598 | same |
| 860 | step 3 | 3 / 3 |  | same |
| 861 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11718 / 11718 | same |
| 862 | step 3 | 3 / 3 |  | same |
| 863 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11722 / 11722 | same |
| 864 | step 3 | 3 / 3 |  | same |
| 865 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11726 / 11726 | same |
| 866 | step 3 | 3 / 3 |  | same |
| 867 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11730 / 11730 | same |
| 868 | step 3 | 3 / 3 |  | same |
| 869 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11830 / 11830 | same |
| 870 | step 3 | 3 / 3 |  | same |
| 871 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11834 / 11834 | same |
| 872 | step 3 | 3 / 3 |  | same |
| 873 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11838 / 11838 | same |
| 874 | step 3 | 3 / 3 |  | same |
| 875 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11842 / 11842 | same |
| 876 | step 3 | 3 / 3 |  | same |
| 877 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11952 / 11952 | same |
| 878 | step 3 | 3 / 3 |  | same |
| 879 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11956 / 11956 | same |
| 880 | step 3 | 3 / 3 |  | same |
| 881 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11960 / 11960 | same |
| 882 | step 3 | 3 / 3 |  | same |
| 883 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11964 / 11964 | same |
| 884 | step 3 | 3 / 3 |  | same |
| 885 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12067 / 12067 | same |
| 886 | step 3 | 3 / 3 |  | same |
| 887 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12071 / 12071 | same |
| 888 | step 3 | 3 / 3 |  | same |
| 889 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12075 / 12075 | same |
| 890 | step 3 | 3 / 3 |  | same |
| 891 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12079 / 12079 | same |
| 892 | step 3 | 3 / 3 |  | same |
| 893 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12177 / 12177 | same |
| 894 | step 3 | 3 / 3 |  | same |
| 895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12181 / 12181 | same |
| 896 | step 3 | 3 / 3 |  | same |
| 897 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12185 / 12185 | same |
| 898 | step 3 | 3 / 3 |  | same |
| 899 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12189 / 12189 | same |
| 900 | step 3 | 3 / 3 |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12303 / 12303 | same |
| 902 | step 3 | 3 / 3 |  | same |
| 903 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12307 / 12307 | same |
| 904 | step 3 | 3 / 3 |  | same |
| 905 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12311 / 12311 | same |
| 906 | step 3 | 3 / 3 |  | same |
| 907 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12315 / 12315 | same |
| 908 | step 3 | 3 / 3 |  | same |
| 909 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12413 / 12413 | same |
| 910 | step 3 | 3 / 3 |  | same |
| 911 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12417 / 12417 | same |
| 912 | step 3 | 3 / 3 |  | same |
| 913 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12421 / 12421 | same |
| 914 | step 3 | 3 / 3 |  | same |
| 915 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12425 / 12425 | same |
| 916 | step 3 | 3 / 3 |  | same |
| 917 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12520 / 12520 | same |
| 918 | step 3 | 3 / 3 |  | same |
| 919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12524 / 12524 | same |
| 920 | step 3 | 3 / 3 |  | same |
| 921 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12528 / 12528 | same |
| 922 | step 3 | 3 / 3 |  | same |
| 923 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12532 / 12532 | same |
| 924 | step 3 | 3 / 3 |  | same |
| 925 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12637 / 12637 | same |
| 926 | step 3 | 3 / 3 |  | same |
| 927 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12641 / 12641 | same |
| 928 | step 3 | 3 / 3 |  | same |
| 929 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12645 / 12645 | same |
| 930 | step 3 | 3 / 3 |  | same |
| 931 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12649 / 12649 | same |
| 932 | step 3 | 3 / 3 |  | same |
| 933 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12770 / 12770 | same |
| 934 | step 3 | 3 / 3 |  | same |
| 935 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12774 / 12774 | same |
| 936 | step 3 | 3 / 3 |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12778 / 12778 | same |
| 938 | step 3 | 3 / 3 |  | same |
| 939 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12782 / 12782 | same |
| 940 | step 3 | 3 / 3 |  | same |
| 941 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12892 / 12892 | same |
| 942 | step 3 | 3 / 3 |  | same |
| 943 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12896 / 12896 | same |
| 944 | step 3 | 3 / 3 |  | same |
| 945 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12900 / 12900 | same |
| 946 | step 3 | 3 / 3 |  | same |
| 947 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12904 / 12904 | same |
| 948 | step 3 | 3 / 3 |  | same |
| 949 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13006 / 13006 | same |
| 950 | step 3 | 3 / 3 |  | same |
| 951 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13010 / 13010 | same |
| 952 | step 3 | 3 / 3 |  | same |
| 953 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13014 / 13014 | same |
| 954 | step 3 | 3 / 3 |  | same |
| 955 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13018 / 13018 | same |
| 956 | step 3 | 3 / 3 |  | same |
| 957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13116 / 13116 | same |
| 958 | step 3 | 3 / 3 |  | same |
| 959 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13120 / 13120 | same |
| 960 | step 3 | 3 / 3 |  | same |
| 961 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13124 / 13124 | same |
| 962 | step 3 | 3 / 3 |  | same |
| 963 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13128 / 13128 | same |
| 964 | step 3 | 3 / 3 |  | same |
| 965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13219 / 13219 | same |
| 966 | step 3 | 3 / 3 |  | same |
| 967 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13223 / 13223 | same |
| 968 | step 3 | 3 / 3 |  | same |
| 969 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13227 / 13227 | same |
| 970 | step 3 | 3 / 3 |  | same |
| 971 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13231 / 13231 | same |
| 972 | step 3 | 3 / 3 |  | same |
| 973 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13340 / 13340 | same |
| 974 | step 3 | 3 / 3 |  | same |
| 975 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13344 / 13344 | same |
| 976 | step 3 | 3 / 3 |  | same |
| 977 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13348 / 13348 | same |
| 978 | step 3 | 3 / 3 |  | same |
| 979 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13352 / 13352 | same |
| 980 | step 3 | 3 / 3 |  | same |
| 981 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13452 / 13452 | same |
| 982 | step 3 | 3 / 3 |  | same |
| 983 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13456 / 13456 | same |
| 984 | step 3 | 3 / 3 |  | same |
| 985 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13460 / 13460 | same |
| 986 | step 3 | 3 / 3 |  | same |
| 987 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13464 / 13464 | same |
| 988 | step 3 | 3 / 3 |  | same |
| 989 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13562 / 13562 | same |
| 990 | step 3 | 3 / 3 |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13566 / 13566 | same |
| 992 | step 3 | 3 / 3 |  | same |
| 993 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13570 / 13570 | same |
| 994 | step 3 | 3 / 3 |  | same |
| 995 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13574 / 13574 | same |
| 996 | step 3 | 3 / 3 |  | same |
| 997 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13676 / 13676 | same |
| 998 | step 3 | 3 / 3 |  | same |
| 999 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13680 / 13680 | same |
| 1000 | step 3 | 3 / 3 |  | same |
| 1001 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13684 / 13684 | same |
| 1002 | step 3 | 3 / 3 |  | same |
| 1003 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13688 / 13688 | same |
| 1004 | step 3 | 3 / 3 |  | same |
| 1005 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13788 / 13788 | same |
| 1006 | step 3 | 3 / 3 |  | same |
| 1007 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13792 / 13792 | same |
| 1008 | step 3 | 3 / 3 |  | same |
| 1009 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13796 / 13796 | same |
| 1010 | step 3 | 3 / 3 |  | same |
| 1011 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13800 / 13800 | same |
| 1012 | step 3 | 3 / 3 |  | same |
| 1013 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13905 / 13905 | same |
| 1014 | step 3 | 3 / 3 |  | same |
| 1015 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13909 / 13909 | same |
| 1016 | step 3 | 3 / 3 |  | same |
| 1017 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13913 / 13913 | same |
| 1018 | step 3 | 3 / 3 |  | same |
| 1019 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13917 / 13917 | same |
| 1020 | step 3 | 3 / 3 |  | same |
| 1021 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14021 / 14021 | same |
| 1022 | step 3 | 3 / 3 |  | same |
| 1023 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14025 / 14025 | same |
| 1024 | step 3 | 3 / 3 |  | same |
| 1025 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14029 / 14029 | same |
| 1026 | step 3 | 3 / 3 |  | same |
| 1027 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14033 / 14033 | same |
| 1028 | step 3 | 3 / 3 |  | same |
| 1029 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14137 / 14137 | same |
| 1030 | step 3 | 3 / 3 |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14141 / 14141 | same |
| 1032 | step 3 | 3 / 3 |  | same |
| 1033 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14145 / 14145 | same |
| 1034 | step 3 | 3 / 3 |  | same |
| 1035 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14149 / 14149 | same |
| 1036 | step 3 | 3 / 3 |  | same |
| 1037 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14257 / 14257 | same |
| 1038 | step 3 | 3 / 3 |  | same |
| 1039 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14261 / 14261 | same |
| 1040 | step 3 | 3 / 3 |  | same |
| 1041 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14265 / 14265 | same |
| 1042 | step 3 | 3 / 3 |  | same |
| 1043 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14269 / 14269 | same |
| 1044 | step 3 | 3 / 3 |  | same |
| 1045 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14378 / 14378 | same |
| 1046 | step 3 | 3 / 3 |  | same |
| 1047 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14382 / 14382 | same |
| 1048 | step 3 | 3 / 3 |  | same |
| 1049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14386 / 14386 | same |
| 1050 | step 3 | 3 / 3 |  | same |
| 1051 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14390 / 14390 | same |
| 1052 | step 3 | 3 / 3 |  | same |
| 1053 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14515 / 14515 | same |
| 1054 | step 3 | 3 / 3 |  | same |
| 1055 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14519 / 14519 | same |
| 1056 | step 3 | 3 / 3 |  | same |
| 1057 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14523 / 14523 | same |
| 1058 | step 3 | 3 / 3 |  | same |
| 1059 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14527 / 14527 | same |
| 1060 | step 3 | 3 / 3 |  | same |
| 1061 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14634 / 14634 | same |
| 1062 | step 3 | 3 / 3 |  | same |
| 1063 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14638 / 14638 | same |
| 1064 | step 3 | 3 / 3 |  | same |
| 1065 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14642 / 14642 | same |
| 1066 | step 3 | 3 / 3 |  | same |
| 1067 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14646 / 14646 | same |
| 1068 | step 3 | 3 / 3 |  | same |
| 1069 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14754 / 14754 | same |
| 1070 | step 3 | 3 / 3 |  | same |
| 1071 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14758 / 14758 | same |
| 1072 | step 3 | 3 / 3 |  | same |
| 1073 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14762 / 14762 | same |
| 1074 | step 3 | 3 / 3 |  | same |
| 1075 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14766 / 14766 | same |
| 1076 | step 3 | 3 / 3 |  | same |
| 1077 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14882 / 14882 | same |
| 1078 | step 3 | 3 / 3 |  | same |
| 1079 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14886 / 14886 | same |
| 1080 | step 3 | 3 / 3 |  | same |
| 1081 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14890 / 14890 | same |
| 1082 | step 3 | 3 / 3 |  | same |
| 1083 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14894 / 14894 | same |
| 1084 | step 3 | 3 / 3 |  | same |
| 1085 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15000 / 15000 | same |
| 1086 | step 3 | 3 / 3 |  | same |
| 1087 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15004 / 15004 | same |
| 1088 | step 3 | 3 / 3 |  | same |
| 1089 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15008 / 15008 | same |
| 1090 | step 3 | 3 / 3 |  | same |
| 1091 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15012 / 15012 | same |
| 1092 | step 3 | 3 / 3 |  | same |
| 1093 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15113 / 15113 | same |
| 1094 | step 3 | 3 / 3 |  | same |
| 1095 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15117 / 15117 | same |
| 1096 | step 3 | 3 / 3 |  | same |
| 1097 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15121 / 15121 | same |
| 1098 | step 3 | 3 / 3 |  | same |
| 1099 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15125 / 15125 | same |
| 1100 | step 3 | 3 / 3 |  | same |
| 1101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15216 / 15216 | same |
| 1102 | step 3 | 3 / 3 |  | same |
| 1103 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15220 / 15220 | same |
| 1104 | step 3 | 3 / 3 |  | same |
| 1105 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15224 / 15224 | same |
| 1106 | step 3 | 3 / 3 |  | same |
| 1107 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15228 / 15228 | same |
| 1108 | step 3 | 3 / 3 |  | same |
| 1109 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15338 / 15338 | same |
| 1110 | step 3 | 3 / 3 |  | same |
| 1111 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15342 / 15342 | same |
| 1112 | step 3 | 3 / 3 |  | same |
| 1113 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15346 / 15346 | same |
| 1114 | step 3 | 3 / 3 |  | same |
| 1115 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15350 / 15350 | same |
| 1116 | step 3 | 3 / 3 |  | same |
| 1117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15452 / 15452 | same |
| 1118 | step 3 | 3 / 3 |  | same |
| 1119 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15456 / 15456 | same |
| 1120 | step 3 | 3 / 3 |  | same |
| 1121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15460 / 15460 | same |
| 1122 | step 3 | 3 / 3 |  | same |
| 1123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15464 / 15464 | same |
| 1124 | step 3 | 3 / 3 |  | same |
| 1125 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15567 / 15567 | same |
| 1126 | step 3 | 3 / 3 |  | same |
| 1127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15571 / 15571 | same |
| 1128 | step 3 | 3 / 3 |  | same |
| 1129 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15575 / 15575 | same |
| 1130 | step 3 | 3 / 3 |  | same |
| 1131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15579 / 15579 | same |
| 1132 | step 3 | 3 / 3 |  | same |
| 1133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15678 / 15678 | same |
| 1134 | step 3 | 3 / 3 |  | same |
| 1135 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15682 / 15682 | same |
| 1136 | step 3 | 3 / 3 |  | same |
| 1137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15686 / 15686 | same |
| 1138 | step 3 | 3 / 3 |  | same |
| 1139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15690 / 15690 | same |
| 1140 | step 3 | 3 / 3 |  | same |
| 1141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15796 / 15796 | same |
| 1142 | step 3 | 3 / 3 |  | same |
| 1143 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15800 / 15800 | same |
| 1144 | step 3 | 3 / 3 |  | same |
| 1145 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15804 / 15804 | same |
| 1146 | step 3 | 3 / 3 |  | same |
| 1147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15808 / 15808 | same |
| 1148 | step 3 | 3 / 3 |  | same |
| 1149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15914 / 15914 | same |
| 1150 | step 3 | 3 / 3 |  | same |
| 1151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15918 / 15918 | same |
| 1152 | step 3 | 3 / 3 |  | same |
| 1153 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15922 / 15922 | same |
| 1154 | step 3 | 3 / 3 |  | same |
| 1155 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15926 / 15926 | same |
| 1156 | step 3 | 3 / 3 |  | same |
| 1157 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16025 / 16025 | same |
| 1158 | step 3 | 3 / 3 |  | same |
| 1159 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16029 / 16029 | same |
| 1160 | step 3 | 3 / 3 |  | same |
| 1161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16033 / 16033 | same |
| 1162 | step 3 | 3 / 3 |  | same |
| 1163 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16037 / 16037 | same |
| 1164 | step 3 | 3 / 3 |  | same |
| 1165 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16144 / 16144 | same |
| 1166 | step 3 | 3 / 3 |  | same |
| 1167 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16148 / 16148 | same |
| 1168 | step 3 | 3 / 3 |  | same |
| 1169 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16152 / 16152 | same |
| 1170 | step 3 | 3 / 3 |  | same |
| 1171 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16156 / 16156 | same |
| 1172 | step 3 | 3 / 3 |  | same |
| 1173 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16284 / 16284 | same |
| 1174 | step 3 | 3 / 3 |  | same |
| 1175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16288 / 16288 | same |
| 1176 | step 3 | 3 / 3 |  | same |
| 1177 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16292 / 16292 | same |
| 1178 | step 3 | 3 / 3 |  | same |
| 1179 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16296 / 16296 | same |
| 1180 | step 3 | 3 / 3 |  | same |
| 1181 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16396 / 16396 | same |
| 1182 | step 3 | 3 / 3 |  | same |
| 1183 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16400 / 16400 | same |
| 1184 | step 3 | 3 / 3 |  | same |
| 1185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16404 / 16404 | same |
| 1186 | step 3 | 3 / 3 |  | same |
| 1187 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16408 / 16408 | same |
| 1188 | step 3 | 3 / 3 |  | same |
| 1189 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16518 / 16518 | same |
| 1190 | step 3 | 3 / 3 |  | same |
| 1191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16522 / 16522 | same |
| 1192 | step 3 | 3 / 3 |  | same |
| 1193 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16526 / 16526 | same |
| 1194 | step 3 | 3 / 3 |  | same |
| 1195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16530 / 16530 | same |
| 1196 | step 3 | 3 / 3 |  | same |
| 1197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16635 / 16635 | same |
| 1198 | step 3 | 3 / 3 |  | same |
| 1199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16639 / 16639 | same |
| 1200 | step 3 | 3 / 3 |  | same |
| 1201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16643 / 16643 | same |
| 1202 | step 3 | 3 / 3 |  | same |
| 1203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16647 / 16647 | same |
| 1204 | step 3 | 3 / 3 |  | same |
| 1205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16755 / 16755 | same |
| 1206 | step 3 | 3 / 3 |  | same |
| 1207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16759 / 16759 | same |
| 1208 | step 3 | 3 / 3 |  | same |
| 1209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16763 / 16763 | same |
| 1210 | step 3 | 3 / 3 |  | same |
| 1211 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16767 / 16767 | same |
| 1212 | step 3 | 3 / 3 |  | same |
| 1213 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16863 / 16863 | same |
| 1214 | step 3 | 3 / 3 |  | same |
| 1215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16867 / 16867 | same |
| 1216 | step 3 | 3 / 3 |  | same |
| 1217 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16871 / 16871 | same |
| 1218 | step 3 | 3 / 3 |  | same |
| 1219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16875 / 16875 | same |
| 1220 | step 3 | 3 / 3 |  | same |
| 1221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16978 / 16978 | same |
| 1222 | step 3 | 3 / 3 |  | same |
| 1223 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16982 / 16982 | same |
| 1224 | step 3 | 3 / 3 |  | same |
| 1225 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16986 / 16986 | same |
| 1226 | step 3 | 3 / 3 |  | same |
| 1227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16990 / 16990 | same |
| 1228 | step 3 | 3 / 3 |  | same |
| 1229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17084 / 17084 | same |
| 1230 | step 3 | 3 / 3 |  | same |
| 1231 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17088 / 17088 | same |
| 1232 | step 3 | 3 / 3 |  | same |
| 1233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17092 / 17092 | same |
| 1234 | step 3 | 3 / 3 |  | same |
| 1235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17096 / 17096 | same |
| 1236 | step 3 | 3 / 3 |  | same |
| 1237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17192 / 17192 | same |
| 1238 | step 3 | 3 / 3 |  | same |
| 1239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17196 / 17196 | same |
| 1240 | step 3 | 3 / 3 |  | same |
| 1241 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17200 / 17200 | same |
| 1242 | step 3 | 3 / 3 |  | same |
| 1243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17204 / 17204 | same |
| 1244 | step 3 | 3 / 3 |  | same |
| 1245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17312 / 17312 | same |
| 1246 | step 3 | 3 / 3 |  | same |
| 1247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17316 / 17316 | same |
| 1248 | step 3 | 3 / 3 |  | same |
| 1249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17320 / 17320 | same |
| 1250 | step 3 | 3 / 3 |  | same |
| 1251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17324 / 17324 | same |
| 1252 | step 3 | 3 / 3 |  | same |
| 1253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17432 / 17432 | same |
| 1254 | step 3 | 3 / 3 |  | same |
| 1255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17436 / 17436 | same |
| 1256 | step 3 | 3 / 3 |  | same |
| 1257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17440 / 17440 | same |
| 1258 | step 3 | 3 / 3 |  | same |
| 1259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17444 / 17444 | same |
| 1260 | step 3 | 3 / 3 |  | same |
| 1261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17545 / 17545 | same |
| 1262 | step 3 | 3 / 3 |  | same |
| 1263 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17549 / 17549 | same |
| 1264 | step 3 | 3 / 3 |  | same |
| 1265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17553 / 17553 | same |
| 1266 | step 3 | 3 / 3 |  | same |
| 1267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17557 / 17557 | same |
| 1268 | step 3 | 3 / 3 |  | same |
| 1269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17660 / 17660 | same |
| 1270 | step 3 | 3 / 3 |  | same |
| 1271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17664 / 17664 | same |
| 1272 | step 3 | 3 / 3 |  | same |
| 1273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17668 / 17668 | same |
| 1274 | step 3 | 3 / 3 |  | same |
| 1275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17672 / 17672 | same |
| 1276 | step 3 | 3 / 3 |  | same |
| 1277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17777 / 17777 | same |
| 1278 | step 3 | 3 / 3 |  | same |
| 1279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17781 / 17781 | same |
| 1280 | step 3 | 3 / 3 |  | same |
| 1281 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17785 / 17785 | same |
| 1282 | step 3 | 3 / 3 |  | same |
| 1283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17789 / 17789 | same |
| 1284 | step 3 | 3 / 3 |  | same |
| 1285 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17894 / 17894 | same |
| 1286 | step 3 | 3 / 3 |  | same |
| 1287 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17898 / 17898 | same |
| 1288 | step 3 | 3 / 3 |  | same |
| 1289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17902 / 17902 | same |
| 1290 | step 3 | 3 / 3 |  | same |
| 1291 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17906 / 17906 | same |
| 1292 | step 3 | 3 / 3 |  | same |
| 1293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18036 / 18036 | same |
| 1294 | step 3 | 3 / 3 |  | same |
| 1295 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18040 / 18040 | same |
| 1296 | step 3 | 3 / 3 |  | same |
| 1297 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18044 / 18044 | same |
| 1298 | step 3 | 3 / 3 |  | same |
| 1299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18048 / 18048 | same |
| 1300 | step 3 | 3 / 3 |  | same |
| 1301 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18148 / 18148 | same |
| 1302 | step 3 | 3 / 3 |  | same |
| 1303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18152 / 18152 | same |
| 1304 | step 3 | 3 / 3 |  | same |
| 1305 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18156 / 18156 | same |
| 1306 | step 3 | 3 / 3 |  | same |
| 1307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18160 / 18160 | same |
| 1308 | step 3 | 3 / 3 |  | same |
| 1309 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18259 / 18259 | same |
| 1310 | step 3 | 3 / 3 |  | same |
| 1311 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18263 / 18263 | same |
| 1312 | step 3 | 3 / 3 |  | same |
| 1313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18267 / 18267 | same |
| 1314 | step 3 | 3 / 3 |  | same |
| 1315 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18271 / 18271 | same |
| 1316 | step 3 | 3 / 3 |  | same |
| 1317 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18379 / 18379 | same |
| 1318 | step 3 | 3 / 3 |  | same |
| 1319 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18383 / 18383 | same |
| 1320 | step 3 | 3 / 3 |  | same |
| 1321 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18387 / 18387 | same |
| 1322 | step 3 | 3 / 3 |  | same |
| 1323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18391 / 18391 | same |
| 1324 | step 3 | 3 / 3 |  | same |
| 1325 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18485 / 18485 | same |
| 1326 | step 3 | 3 / 3 |  | same |
| 1327 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18489 / 18489 | same |
| 1328 | step 3 | 3 / 3 |  | same |
| 1329 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18493 / 18493 | same |
| 1330 | step 3 | 3 / 3 |  | same |
| 1331 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18497 / 18497 | same |
| 1332 | step 3 | 3 / 3 |  | same |
| 1333 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18604 / 18604 | same |
| 1334 | step 3 | 3 / 3 |  | same |
| 1335 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18608 / 18608 | same |
| 1336 | step 3 | 3 / 3 |  | same |
| 1337 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18612 / 18612 | same |
| 1338 | step 3 | 3 / 3 |  | same |
| 1339 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18616 / 18616 | same |
| 1340 | step 3 | 3 / 3 |  | same |
| 1341 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18723 / 18723 | same |
| 1342 | step 3 | 3 / 3 |  | same |
| 1343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18727 / 18727 | same |
| 1344 | step 3 | 3 / 3 |  | same |
| 1345 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18731 / 18731 | same |
| 1346 | step 3 | 3 / 3 |  | same |
| 1347 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18735 / 18735 | same |
| 1348 | step 3 | 3 / 3 |  | same |
| 1349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18835 / 18835 | same |
| 1350 | step 3 | 3 / 3 |  | same |
| 1351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18839 / 18839 | same |
| 1352 | step 3 | 3 / 3 |  | same |
| 1353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18843 / 18843 | same |
| 1354 | step 3 | 3 / 3 |  | same |
| 1355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18847 / 18847 | same |
| 1356 | step 3 | 3 / 3 |  | same |
| 1357 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18948 / 18948 | same |
| 1358 | step 3 | 3 / 3 |  | same |
| 1359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18952 / 18952 | same |
| 1360 | step 3 | 3 / 3 |  | same |
| 1361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18956 / 18956 | same |
| 1362 | step 3 | 3 / 3 |  | same |
| 1363 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18960 / 18960 | same |
| 1364 | step 3 | 3 / 3 |  | same |
| 1365 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19059 / 19059 | same |
| 1366 | step 3 | 3 / 3 |  | same |
| 1367 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19063 / 19063 | same |
| 1368 | step 3 | 3 / 3 |  | same |
| 1369 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19067 / 19067 | same |
| 1370 | step 3 | 3 / 3 |  | same |
| 1371 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19071 / 19071 | same |
| 1372 | step 3 | 3 / 3 |  | same |
| 1373 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19179 / 19179 | same |
| 1374 | step 3 | 3 / 3 |  | same |
| 1375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19183 / 19183 | same |
| 1376 | step 3 | 3 / 3 |  | same |
| 1377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19187 / 19187 | same |
| 1378 | step 3 | 3 / 3 |  | same |
| 1379 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19191 / 19191 | same |
| 1380 | step 3 | 3 / 3 |  | same |
| 1381 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19292 / 19292 | same |
| 1382 | step 3 | 3 / 3 |  | same |
| 1383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19296 / 19296 | same |
| 1384 | step 3 | 3 / 3 |  | same |
| 1385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19300 / 19300 | same |
| 1386 | step 3 | 3 / 3 |  | same |
| 1387 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19304 / 19304 | same |
| 1388 | step 3 | 3 / 3 |  | same |
| 1389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19404 / 19404 | same |
| 1390 | step 3 | 3 / 3 |  | same |
| 1391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19408 / 19408 | same |
| 1392 | step 3 | 3 / 3 |  | same |
| 1393 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19412 / 19412 | same |
| 1394 | step 3 | 3 / 3 |  | same |
| 1395 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19416 / 19416 | same |
| 1396 | step 3 | 3 / 3 |  | same |
| 1397 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19525 / 19525 | same |
| 1398 | step 3 | 3 / 3 |  | same |
| 1399 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19529 / 19529 | same |
| 1400 | step 3 | 3 / 3 |  | same |
| 1401 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19533 / 19533 | same |
| 1402 | step 3 | 3 / 3 |  | same |
| 1403 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19537 / 19537 | same |
| 1404 | step 3 | 3 / 3 |  | same |
| 1405 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19647 / 19647 | same |
| 1406 | step 3 | 3 / 3 |  | same |
| 1407 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19651 / 19651 | same |
| 1408 | step 3 | 3 / 3 |  | same |
| 1409 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19655 / 19655 | same |
| 1410 | step 3 | 3 / 3 |  | same |
| 1411 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19659 / 19659 | same |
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

### Step 6: `login Idler`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Idler: stock WILL ECHO after 'Give me a password for Idler: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Idler: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idler has entered the game.

<<20>>
```

</details>

#### Idler

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Idler (Y/N)? New character.
Give me a password for Idler:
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
RNG trace: 53159 draws in 14595 lines on both, the same.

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
RNG trace: 2 draws in 2 lines on both, the same.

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
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 96, port 96.
RNG trace: 91 draws in 79 lines on both, the same.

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
RNG calls stock 100, port 100.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 104, port 104.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 108, port 108.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 204, port 204.
RNG trace: 96 draws in 84 lines on both, the same.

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
RNG calls stock 208, port 208.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 212, port 212.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 216, port 216.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 304, port 304.
RNG trace: 88 draws in 77 lines on both, the same.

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
RNG calls stock 308, port 308.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 312, port 312.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 316, port 316.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 411, port 411.
RNG trace: 95 draws in 78 lines on both, the same.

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
RNG calls stock 415, port 415.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 419, port 419.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 423, port 423.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 549, port 549.
RNG trace: 126 draws in 98 lines on both, the same.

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
RNG calls stock 553, port 553.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 557, port 557.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 561, port 561.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 649, port 649.
RNG trace: 88 draws in 79 lines on both, the same.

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
RNG calls stock 653, port 653.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 657, port 657.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 661, port 661.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 753, port 753.
RNG trace: 92 draws in 83 lines on both, the same.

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
RNG calls stock 757, port 757.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 761, port 761.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 765, port 765.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 861, port 861.
RNG trace: 96 draws in 82 lines on both, the same.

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
RNG calls stock 865, port 865.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 869, port 869.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 873, port 873.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 967, port 967.
RNG trace: 94 draws in 80 lines on both, the same.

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
RNG calls stock 971, port 971.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 975, port 975.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 979, port 979.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1078, port 1078.
RNG trace: 99 draws in 85 lines on both, the same.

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
RNG calls stock 1082, port 1082.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1086, port 1086.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1090, port 1090.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1194, port 1194.
RNG trace: 104 draws in 82 lines on both, the same.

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
RNG calls stock 1198, port 1198.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1202, port 1202.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1206, port 1206.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1303, port 1303.
RNG trace: 97 draws in 86 lines on both, the same.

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
RNG calls stock 1307, port 1307.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1311, port 1311.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1315, port 1315.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1407, port 1407.
RNG trace: 92 draws in 80 lines on both, the same.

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
RNG calls stock 1411, port 1411.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1415, port 1415.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1419, port 1419.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1516, port 1516.
RNG trace: 97 draws in 82 lines on both, the same.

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
RNG calls stock 1520, port 1520.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1524, port 1524.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1528, port 1528.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1626, port 1626.
RNG trace: 98 draws in 81 lines on both, the same.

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
RNG calls stock 1630, port 1630.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1634, port 1634.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1638, port 1638.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1735, port 1735.
RNG trace: 97 draws in 82 lines on both, the same.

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
RNG calls stock 1739, port 1739.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1743, port 1743.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1747, port 1747.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1837, port 1837.
RNG trace: 90 draws in 81 lines on both, the same.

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
RNG calls stock 1841, port 1841.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1845, port 1845.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1849, port 1849.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1943, port 1943.
RNG trace: 94 draws in 82 lines on both, the same.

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
RNG calls stock 1947, port 1947.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1951, port 1951.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 1955, port 1955.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2062, port 2062.
RNG trace: 107 draws in 85 lines on both, the same.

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
RNG calls stock 2066, port 2066.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2070, port 2070.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2074, port 2074.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2211, port 2211.
RNG trace: 137 draws in 120 lines on both, the same.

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
RNG calls stock 2215, port 2215.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2219, port 2219.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2223, port 2223.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2327, port 2327.
RNG trace: 104 draws in 90 lines on both, the same.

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
RNG calls stock 2331, port 2331.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2335, port 2335.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2339, port 2339.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2442, port 2442.
RNG trace: 103 draws in 86 lines on both, the same.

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
RNG calls stock 2446, port 2446.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2450, port 2450.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2454, port 2454.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2562, port 2562.
RNG trace: 108 draws in 90 lines on both, the same.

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
RNG calls stock 2566, port 2566.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2570, port 2570.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2574, port 2574.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2690, port 2690.
RNG trace: 116 draws in 91 lines on both, the same.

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
RNG calls stock 2694, port 2694.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2698, port 2698.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2702, port 2702.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2802, port 2802.
RNG trace: 100 draws in 86 lines on both, the same.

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
RNG calls stock 2806, port 2806.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2810, port 2810.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2814, port 2814.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2913, port 2913.
RNG trace: 99 draws in 87 lines on both, the same.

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
RNG calls stock 2917, port 2917.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2921, port 2921.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 2925, port 2925.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3029, port 3029.
RNG trace: 104 draws in 85 lines on both, the same.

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
RNG calls stock 3033, port 3033.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3037, port 3037.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3041, port 3041.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3142, port 3142.
RNG trace: 101 draws in 89 lines on both, the same.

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
RNG calls stock 3146, port 3146.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3150, port 3150.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3154, port 3154.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3255, port 3255.
RNG trace: 101 draws in 90 lines on both, the same.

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
RNG calls stock 3259, port 3259.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3263, port 3263.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3267, port 3267.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3362, port 3362.
RNG trace: 95 draws in 86 lines on both, the same.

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
RNG calls stock 3366, port 3366.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3370, port 3370.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3374, port 3374.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3475, port 3475.
RNG trace: 101 draws in 89 lines on both, the same.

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
RNG calls stock 3479, port 3479.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3483, port 3483.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3487, port 3487.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3583, port 3583.
RNG trace: 96 draws in 87 lines on both, the same.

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
RNG calls stock 3587, port 3587.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3591, port 3591.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3595, port 3595.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3698, port 3698.
RNG trace: 103 draws in 90 lines on both, the same.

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
RNG calls stock 3702, port 3702.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3706, port 3706.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3710, port 3710.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3809, port 3809.
RNG trace: 99 draws in 87 lines on both, the same.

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
RNG calls stock 3813, port 3813.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3817, port 3817.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3821, port 3821.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3945, port 3945.
RNG trace: 124 draws in 101 lines on both, the same.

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
RNG calls stock 3949, port 3949.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3953, port 3953.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 3957, port 3957.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4062, port 4062.
RNG trace: 105 draws in 87 lines on both, the same.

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
RNG calls stock 4066, port 4066.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4070, port 4070.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4074, port 4074.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4183, port 4183.
RNG trace: 109 draws in 87 lines on both, the same.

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
RNG calls stock 4187, port 4187.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4191, port 4191.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4195, port 4195.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4289, port 4289.
RNG trace: 94 draws in 85 lines on both, the same.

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
RNG calls stock 4293, port 4293.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4297, port 4297.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4301, port 4301.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4397, port 4397.
RNG trace: 96 draws in 85 lines on both, the same.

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
RNG calls stock 4401, port 4401.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4405, port 4405.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4409, port 4409.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4505, port 4505.
RNG trace: 96 draws in 86 lines on both, the same.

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
RNG calls stock 4509, port 4509.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4513, port 4513.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4517, port 4517.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4617, port 4617.
RNG trace: 100 draws in 87 lines on both, the same.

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
RNG calls stock 4621, port 4621.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4625, port 4625.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4629, port 4629.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4744, port 4744.
RNG trace: 115 draws in 94 lines on both, the same.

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
RNG calls stock 4748, port 4748.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4752, port 4752.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4756, port 4756.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4855, port 4855.
RNG trace: 99 draws in 87 lines on both, the same.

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
RNG calls stock 4859, port 4859.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4863, port 4863.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4867, port 4867.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4965, port 4965.
RNG trace: 98 draws in 87 lines on both, the same.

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
RNG calls stock 4969, port 4969.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4973, port 4973.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 4977, port 4977.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5082, port 5082.
RNG trace: 105 draws in 87 lines on both, the same.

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
RNG calls stock 5086, port 5086.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5090, port 5090.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5094, port 5094.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5203, port 5203.
RNG trace: 109 draws in 91 lines on both, the same.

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
RNG calls stock 5207, port 5207.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5211, port 5211.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5215, port 5215.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5308, port 5308.
RNG trace: 93 draws in 87 lines on both, the same.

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
RNG calls stock 5312, port 5312.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5316, port 5316.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5320, port 5320.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5424, port 5424.
RNG trace: 104 draws in 87 lines on both, the same.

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
RNG calls stock 5428, port 5428.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5432, port 5432.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5436, port 5436.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5539, port 5539.
RNG trace: 103 draws in 86 lines on both, the same.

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
RNG calls stock 5543, port 5543.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5547, port 5547.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5551, port 5551.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5697, port 5697.
RNG trace: 146 draws in 119 lines on both, the same.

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
RNG calls stock 5701, port 5701.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5705, port 5705.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5709, port 5709.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5808, port 5808.
RNG trace: 99 draws in 89 lines on both, the same.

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
RNG calls stock 5812, port 5812.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5816, port 5816.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5820, port 5820.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5920, port 5920.
RNG trace: 100 draws in 88 lines on both, the same.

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
RNG calls stock 5924, port 5924.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5928, port 5928.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 5932, port 5932.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6031, port 6031.
RNG trace: 99 draws in 89 lines on both, the same.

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
RNG calls stock 6035, port 6035.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6039, port 6039.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6043, port 6043.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6139, port 6139.
RNG trace: 96 draws in 90 lines on both, the same.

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
RNG calls stock 6143, port 6143.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6147, port 6147.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6151, port 6151.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6259, port 6259.
RNG trace: 108 draws in 88 lines on both, the same.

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
RNG calls stock 6263, port 6263.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6267, port 6267.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6271, port 6271.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6374, port 6374.
RNG trace: 103 draws in 88 lines on both, the same.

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
RNG calls stock 6378, port 6378.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6382, port 6382.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6386, port 6386.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6479, port 6479.
RNG trace: 93 draws in 86 lines on both, the same.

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
RNG calls stock 6483, port 6483.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6487, port 6487.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6491, port 6491.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6594, port 6594.
RNG trace: 103 draws in 89 lines on both, the same.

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
RNG calls stock 6598, port 6598.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6602, port 6602.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6606, port 6606.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6707, port 6707.
RNG trace: 101 draws in 86 lines on both, the same.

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
RNG calls stock 6711, port 6711.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6715, port 6715.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6719, port 6719.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6825, port 6825.
RNG trace: 106 draws in 90 lines on both, the same.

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
RNG calls stock 6829, port 6829.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6833, port 6833.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6837, port 6837.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6949, port 6949.
RNG trace: 112 draws in 93 lines on both, the same.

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
RNG calls stock 6953, port 6953.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6957, port 6957.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 6961, port 6961.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7066, port 7066.
RNG trace: 105 draws in 91 lines on both, the same.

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
RNG calls stock 7070, port 7070.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7074, port 7074.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7078, port 7078.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7181, port 7181.
RNG trace: 103 draws in 90 lines on both, the same.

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
RNG calls stock 7185, port 7185.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7189, port 7189.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7193, port 7193.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7295, port 7295.
RNG trace: 102 draws in 93 lines on both, the same.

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
RNG calls stock 7299, port 7299.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7303, port 7303.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7307, port 7307.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7430, port 7430.
RNG trace: 123 draws in 105 lines on both, the same.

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
RNG calls stock 7434, port 7434.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7438, port 7438.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7442, port 7442.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7543, port 7543.
RNG trace: 101 draws in 92 lines on both, the same.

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
RNG calls stock 7547, port 7547.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7551, port 7551.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7555, port 7555.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7664, port 7664.
RNG trace: 109 draws in 92 lines on both, the same.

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
RNG calls stock 7668, port 7668.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7672, port 7672.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7676, port 7676.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7785, port 7785.
RNG trace: 109 draws in 94 lines on both, the same.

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
RNG calls stock 7789, port 7789.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7793, port 7793.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7797, port 7797.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7906, port 7906.
RNG trace: 109 draws in 87 lines on both, the same.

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
RNG calls stock 7910, port 7910.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7914, port 7914.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 7918, port 7918.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8027, port 8027.
RNG trace: 109 draws in 87 lines on both, the same.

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
RNG calls stock 8031, port 8031.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8035, port 8035.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8039, port 8039.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8140, port 8140.
RNG trace: 101 draws in 92 lines on both, the same.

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
RNG calls stock 8144, port 8144.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8148, port 8148.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8152, port 8152.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8268, port 8268.
RNG trace: 116 draws in 94 lines on both, the same.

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
RNG calls stock 8272, port 8272.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8276, port 8276.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8280, port 8280.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8394, port 8394.
RNG trace: 114 draws in 89 lines on both, the same.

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
RNG calls stock 8398, port 8398.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8402, port 8402.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8406, port 8406.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8506, port 8506.
RNG trace: 100 draws in 87 lines on both, the same.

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
RNG calls stock 8510, port 8510.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8514, port 8514.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8518, port 8518.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8621, port 8621.
RNG trace: 103 draws in 89 lines on both, the same.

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
RNG calls stock 8625, port 8625.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8629, port 8629.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8633, port 8633.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8723, port 8723.
RNG trace: 90 draws in 88 lines on both, the same.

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
RNG calls stock 8727, port 8727.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8731, port 8731.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8735, port 8735.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8839, port 8839.
RNG trace: 104 draws in 89 lines on both, the same.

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
RNG calls stock 8843, port 8843.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8847, port 8847.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8851, port 8851.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8950, port 8950.
RNG trace: 99 draws in 87 lines on both, the same.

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
RNG calls stock 8954, port 8954.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8958, port 8958.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 8962, port 8962.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9070, port 9070.
RNG trace: 108 draws in 91 lines on both, the same.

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
RNG calls stock 9074, port 9074.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9078, port 9078.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9082, port 9082.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9220, port 9220.
RNG trace: 138 draws in 109 lines on both, the same.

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
RNG calls stock 9224, port 9224.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9228, port 9228.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9232, port 9232.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9343, port 9343.
RNG trace: 111 draws in 93 lines on both, the same.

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
RNG calls stock 9347, port 9347.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9351, port 9351.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9355, port 9355.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9469, port 9469.
RNG trace: 114 draws in 96 lines on both, the same.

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
RNG calls stock 9473, port 9473.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9477, port 9477.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9481, port 9481.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9581, port 9581.
RNG trace: 100 draws in 93 lines on both, the same.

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
RNG calls stock 9585, port 9585.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9589, port 9589.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9593, port 9593.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9694, port 9694.
RNG trace: 101 draws in 92 lines on both, the same.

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
RNG calls stock 9698, port 9698.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9702, port 9702.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9706, port 9706.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9808, port 9808.
RNG trace: 102 draws in 90 lines on both, the same.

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
RNG calls stock 9812, port 9812.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9816, port 9816.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9820, port 9820.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9931, port 9931.
RNG trace: 111 draws in 91 lines on both, the same.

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
RNG calls stock 9935, port 9935.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9939, port 9939.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 9943, port 9943.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10049, port 10049.
RNG trace: 106 draws in 91 lines on both, the same.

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
RNG calls stock 10053, port 10053.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10057, port 10057.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10061, port 10061.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10161, port 10161.
RNG trace: 100 draws in 91 lines on both, the same.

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
RNG calls stock 10165, port 10165.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10169, port 10169.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10173, port 10173.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10287, port 10287.
RNG trace: 114 draws in 95 lines on both, the same.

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
RNG calls stock 10291, port 10291.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10295, port 10295.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10299, port 10299.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10417, port 10417.
RNG trace: 118 draws in 96 lines on both, the same.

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
RNG calls stock 10421, port 10421.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10425, port 10425.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10429, port 10429.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10529, port 10529.
RNG trace: 100 draws in 86 lines on both, the same.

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
RNG calls stock 10533, port 10533.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10537, port 10537.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10541, port 10541.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10640, port 10640.
RNG trace: 99 draws in 89 lines on both, the same.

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
RNG calls stock 10644, port 10644.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10648, port 10648.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10652, port 10652.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10752, port 10752.
RNG trace: 100 draws in 89 lines on both, the same.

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
RNG calls stock 10756, port 10756.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10760, port 10760.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10764, port 10764.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10873, port 10873.
RNG trace: 109 draws in 90 lines on both, the same.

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
RNG calls stock 10877, port 10877.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10881, port 10881.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 10885, port 10885.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11015, port 11015.
RNG trace: 130 draws in 111 lines on both, the same.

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
RNG calls stock 11019, port 11019.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11023, port 11023.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11027, port 11027.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11127, port 11127.
RNG trace: 100 draws in 90 lines on both, the same.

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
RNG calls stock 11131, port 11131.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11135, port 11135.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11139, port 11139.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11241, port 11241.
RNG trace: 102 draws in 88 lines on both, the same.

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
RNG calls stock 11245, port 11245.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11249, port 11249.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11253, port 11253.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11356, port 11356.
RNG trace: 103 draws in 87 lines on both, the same.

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
RNG calls stock 11360, port 11360.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11364, port 11364.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11368, port 11368.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11466, port 11466.
RNG trace: 98 draws in 90 lines on both, the same.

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
RNG calls stock 11470, port 11470.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11474, port 11474.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11478, port 11478.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11586, port 11586.
RNG trace: 108 draws in 88 lines on both, the same.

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
RNG calls stock 11590, port 11590.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11594, port 11594.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11598, port 11598.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11718, port 11718.
RNG trace: 120 draws in 89 lines on both, the same.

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
RNG calls stock 11722, port 11722.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11726, port 11726.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11730, port 11730.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11830, port 11830.
RNG trace: 100 draws in 90 lines on both, the same.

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
RNG calls stock 11834, port 11834.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11838, port 11838.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11842, port 11842.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11952, port 11952.
RNG trace: 110 draws in 94 lines on both, the same.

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
RNG calls stock 11956, port 11956.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11960, port 11960.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 11964, port 11964.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12067, port 12067.
RNG trace: 103 draws in 88 lines on both, the same.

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
RNG calls stock 12071, port 12071.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12075, port 12075.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12079, port 12079.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12177, port 12177.
RNG trace: 98 draws in 89 lines on both, the same.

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
RNG calls stock 12181, port 12181.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12185, port 12185.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12189, port 12189.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12303, port 12303.
RNG trace: 114 draws in 93 lines on both, the same.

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
RNG calls stock 12307, port 12307.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12311, port 12311.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12315, port 12315.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12413, port 12413.
RNG trace: 98 draws in 88 lines on both, the same.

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
RNG calls stock 12417, port 12417.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12421, port 12421.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12425, port 12425.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12520, port 12520.
RNG trace: 95 draws in 89 lines on both, the same.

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
RNG calls stock 12524, port 12524.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12528, port 12528.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12532, port 12532.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12637, port 12637.
RNG trace: 105 draws in 90 lines on both, the same.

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
RNG calls stock 12641, port 12641.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12645, port 12645.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12649, port 12649.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12770, port 12770.
RNG trace: 121 draws in 105 lines on both, the same.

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
RNG calls stock 12774, port 12774.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12778, port 12778.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12782, port 12782.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12892, port 12892.
RNG trace: 110 draws in 90 lines on both, the same.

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
RNG calls stock 12896, port 12896.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12900, port 12900.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 12904, port 12904.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13006, port 13006.
RNG trace: 102 draws in 92 lines on both, the same.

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
RNG calls stock 13010, port 13010.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13014, port 13014.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13018, port 13018.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13116, port 13116.
RNG trace: 98 draws in 90 lines on both, the same.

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
RNG calls stock 13120, port 13120.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13124, port 13124.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13128, port 13128.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13219, port 13219.
RNG trace: 91 draws in 87 lines on both, the same.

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
RNG calls stock 13223, port 13223.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13227, port 13227.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13231, port 13231.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13340, port 13340.
RNG trace: 109 draws in 91 lines on both, the same.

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
RNG calls stock 13344, port 13344.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13348, port 13348.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13352, port 13352.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13452, port 13452.
RNG trace: 100 draws in 90 lines on both, the same.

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
RNG calls stock 13456, port 13456.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13460, port 13460.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13464, port 13464.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13562, port 13562.
RNG trace: 98 draws in 92 lines on both, the same.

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
RNG calls stock 13566, port 13566.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13570, port 13570.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13574, port 13574.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13676, port 13676.
RNG trace: 102 draws in 91 lines on both, the same.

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
RNG calls stock 13680, port 13680.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13684, port 13684.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13688, port 13688.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13788, port 13788.
RNG trace: 100 draws in 90 lines on both, the same.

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
RNG calls stock 13792, port 13792.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13796, port 13796.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13800, port 13800.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13905, port 13905.
RNG trace: 105 draws in 92 lines on both, the same.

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
RNG calls stock 13909, port 13909.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13913, port 13913.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 13917, port 13917.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14021, port 14021.
RNG trace: 104 draws in 91 lines on both, the same.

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
RNG calls stock 14025, port 14025.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14029, port 14029.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14033, port 14033.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14137, port 14137.
RNG trace: 104 draws in 89 lines on both, the same.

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
RNG calls stock 14141, port 14141.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14145, port 14145.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14149, port 14149.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14257, port 14257.
RNG trace: 108 draws in 89 lines on both, the same.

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
RNG calls stock 14261, port 14261.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14265, port 14265.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14269, port 14269.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14378, port 14378.
RNG trace: 109 draws in 91 lines on both, the same.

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
RNG calls stock 14382, port 14382.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14386, port 14386.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14390, port 14390.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14515, port 14515.
RNG trace: 125 draws in 108 lines on both, the same.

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
RNG calls stock 14519, port 14519.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14523, port 14523.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14527, port 14527.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14634, port 14634.
RNG trace: 107 draws in 91 lines on both, the same.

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
RNG calls stock 14638, port 14638.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14642, port 14642.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14646, port 14646.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14754, port 14754.
RNG trace: 108 draws in 90 lines on both, the same.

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
RNG calls stock 14758, port 14758.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14762, port 14762.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14766, port 14766.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14882, port 14882.
RNG trace: 116 draws in 93 lines on both, the same.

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
RNG calls stock 14886, port 14886.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14890, port 14890.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 14894, port 14894.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15000, port 15000.
RNG trace: 106 draws in 90 lines on both, the same.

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
RNG calls stock 15004, port 15004.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15008, port 15008.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15012, port 15012.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15113, port 15113.
RNG trace: 101 draws in 87 lines on both, the same.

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
RNG calls stock 15117, port 15117.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15121, port 15121.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15125, port 15125.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15216, port 15216.
RNG trace: 91 draws in 86 lines on both, the same.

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
RNG calls stock 15220, port 15220.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15224, port 15224.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15228, port 15228.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15338, port 15338.
RNG trace: 110 draws in 87 lines on both, the same.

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
RNG calls stock 15342, port 15342.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15346, port 15346.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15350, port 15350.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15452, port 15452.
RNG trace: 102 draws in 90 lines on both, the same.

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
RNG calls stock 15456, port 15456.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15460, port 15460.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15464, port 15464.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15567, port 15567.
RNG trace: 103 draws in 89 lines on both, the same.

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
RNG calls stock 15571, port 15571.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15575, port 15575.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15579, port 15579.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15678, port 15678.
RNG trace: 99 draws in 90 lines on both, the same.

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
RNG calls stock 15682, port 15682.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15686, port 15686.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15690, port 15690.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15796, port 15796.
RNG trace: 106 draws in 90 lines on both, the same.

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
RNG calls stock 15800, port 15800.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15804, port 15804.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15808, port 15808.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15914, port 15914.
RNG trace: 106 draws in 86 lines on both, the same.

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
RNG calls stock 15918, port 15918.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15922, port 15922.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 15926, port 15926.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16025, port 16025.
RNG trace: 99 draws in 88 lines on both, the same.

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
RNG calls stock 16029, port 16029.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16033, port 16033.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16037, port 16037.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16144, port 16144.
RNG trace: 107 draws in 89 lines on both, the same.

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
RNG calls stock 16148, port 16148.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16152, port 16152.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16156, port 16156.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16284, port 16284.
RNG trace: 128 draws in 109 lines on both, the same.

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
RNG calls stock 16288, port 16288.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16292, port 16292.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16296, port 16296.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16396, port 16396.
RNG trace: 100 draws in 91 lines on both, the same.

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
RNG calls stock 16400, port 16400.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16404, port 16404.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16408, port 16408.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16518, port 16518.
RNG trace: 110 draws in 92 lines on both, the same.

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
RNG calls stock 16522, port 16522.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16526, port 16526.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16530, port 16530.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16635, port 16635.
RNG trace: 105 draws in 89 lines on both, the same.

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
RNG calls stock 16639, port 16639.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16643, port 16643.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16647, port 16647.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16755, port 16755.
RNG trace: 108 draws in 95 lines on both, the same.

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
RNG calls stock 16759, port 16759.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16763, port 16763.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16767, port 16767.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16863, port 16863.
RNG trace: 96 draws in 88 lines on both, the same.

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
RNG calls stock 16867, port 16867.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16871, port 16871.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16875, port 16875.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16978, port 16978.
RNG trace: 103 draws in 93 lines on both, the same.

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
RNG calls stock 16982, port 16982.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16986, port 16986.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 16990, port 16990.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17084, port 17084.
RNG trace: 94 draws in 84 lines on both, the same.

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
RNG calls stock 17088, port 17088.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17092, port 17092.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17096, port 17096.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17192, port 17192.
RNG trace: 96 draws in 90 lines on both, the same.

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
RNG calls stock 17196, port 17196.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17200, port 17200.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17204, port 17204.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17312, port 17312.
RNG trace: 108 draws in 90 lines on both, the same.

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
RNG calls stock 17316, port 17316.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17320, port 17320.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17324, port 17324.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17432, port 17432.
RNG trace: 108 draws in 89 lines on both, the same.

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
RNG calls stock 17436, port 17436.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17440, port 17440.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17444, port 17444.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17545, port 17545.
RNG trace: 101 draws in 91 lines on both, the same.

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
RNG calls stock 17549, port 17549.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17553, port 17553.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17557, port 17557.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17660, port 17660.
RNG trace: 103 draws in 86 lines on both, the same.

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
RNG calls stock 17664, port 17664.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17668, port 17668.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17672, port 17672.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17777, port 17777.
RNG trace: 105 draws in 92 lines on both, the same.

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
RNG calls stock 17781, port 17781.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17785, port 17785.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17789, port 17789.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17894, port 17894.
RNG trace: 105 draws in 87 lines on both, the same.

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
RNG calls stock 17898, port 17898.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17902, port 17902.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 17906, port 17906.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18036, port 18036.
RNG trace: 130 draws in 108 lines on both, the same.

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
RNG calls stock 18040, port 18040.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18044, port 18044.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18048, port 18048.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18148, port 18148.
RNG trace: 100 draws in 87 lines on both, the same.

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
RNG calls stock 18152, port 18152.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18156, port 18156.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18160, port 18160.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18259, port 18259.
RNG trace: 99 draws in 92 lines on both, the same.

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
RNG calls stock 18263, port 18263.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18267, port 18267.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18271, port 18271.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18379, port 18379.
RNG trace: 108 draws in 91 lines on both, the same.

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
RNG calls stock 18383, port 18383.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18387, port 18387.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18391, port 18391.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18485, port 18485.
RNG trace: 94 draws in 84 lines on both, the same.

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
RNG calls stock 18489, port 18489.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18493, port 18493.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18497, port 18497.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18604, port 18604.
RNG trace: 107 draws in 84 lines on both, the same.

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
RNG calls stock 18608, port 18608.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18612, port 18612.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18616, port 18616.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18723, port 18723.
RNG trace: 107 draws in 92 lines on both, the same.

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
RNG calls stock 18727, port 18727.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18731, port 18731.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18735, port 18735.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18835, port 18835.
RNG trace: 100 draws in 91 lines on both, the same.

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
RNG calls stock 18839, port 18839.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18843, port 18843.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18847, port 18847.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18948, port 18948.
RNG trace: 101 draws in 89 lines on both, the same.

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
RNG calls stock 18952, port 18952.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18956, port 18956.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 18960, port 18960.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19059, port 19059.
RNG trace: 99 draws in 88 lines on both, the same.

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
RNG calls stock 19063, port 19063.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19067, port 19067.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19071, port 19071.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19179, port 19179.
RNG trace: 108 draws in 91 lines on both, the same.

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
RNG calls stock 19183, port 19183.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19187, port 19187.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19191, port 19191.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19292, port 19292.
RNG trace: 101 draws in 90 lines on both, the same.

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
RNG calls stock 19296, port 19296.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19300, port 19300.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19304, port 19304.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19404, port 19404.
RNG trace: 100 draws in 88 lines on both, the same.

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
RNG calls stock 19408, port 19408.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19412, port 19412.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19416, port 19416.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19525, port 19525.
RNG trace: 109 draws in 90 lines on both, the same.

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
RNG calls stock 19529, port 19529.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19533, port 19533.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19537, port 19537.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19647, port 19647.
RNG trace: 110 draws in 93 lines on both, the same.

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
RNG calls stock 19651, port 19651.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19655, port 19655.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG calls stock 19659, port 19659.
RNG trace: 4 draws in 4 lines on both, the same.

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
RNG trace: 119 draws in 97 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 121 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 97 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 99 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 97 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 108 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 97 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 93 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 115 draws in 93 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 99 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 97 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 89 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 87 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 87 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 90 draws in 81 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 118 draws in 94 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 101 draws in 89 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 104 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 93 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 93 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 105 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 117 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 99 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 99 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 119 draws in 95 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 113 draws in 91 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 105 draws in 80 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 91 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 92 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 95 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 103 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 90 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 92 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 113 draws in 95 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 104 draws in 87 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 92 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 87 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 97 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 104 draws in 84 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 91 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 87 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 98 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 94 draws in 86 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 103 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 100 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 115 draws in 94 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 101 draws in 85 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 83 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 102 draws in 88 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 96 draws in 82 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 105 draws in 89 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 0 draws in 0 lines on both, the same.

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
RNG trace: 5 draws in 5 lines on both, the same.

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
RNG trace: 445 draws in 398 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
