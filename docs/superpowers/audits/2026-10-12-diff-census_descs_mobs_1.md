# Differential run: `census_descs_mobs_1`

| | |
|---|---|
| Scenario | `census_descs_mobs_1` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 686e7ab |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1554, 1631 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 303 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 9000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: load mob 1200 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: look Heimdall | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: purge Heimdall | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 15 | Harnessimp: rngseed 9001 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: load mob 600 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: load mob 601 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: load mob 602 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: load mob 603 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: load mob 604 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load mob 605 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load mob 606 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load mob 607 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: load mob 608 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: load mob 609 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: load mob 610 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load mob 611 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: load mob 612 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: load mob 613 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: load mob 614 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load mob 615 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load mob 616 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load mob 617 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load mob 618 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: load mob 619 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: load mob 620 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: load mob 621 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: load mob 622 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: load mob 623 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: load mob 624 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: load mob 625 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: load mob 626 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: load mob 627 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: load mob 628 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: load mob 629 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: load mob 630 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: load mob 631 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: load mob 632 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: load mob 633 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: load mob 634 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1030 / 1030 | same |
| 122 | Harnessimp: rngseed 9002 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: load mob 1100 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: load mob 1101 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: load mob 1102 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: load mob 1103 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: load mob 1104 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: load mob 1105 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: load mob 1106 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: load mob 1107 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: load mob 1108 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: load mob 1109 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: load mob 1110 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: load mob 1111 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load mob 1112 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: load mob 1113 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: load mob 1114 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: load mob 1115 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: load mob 1116 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: load mob 1117 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: load mob 1118 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: load mob 1119 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: load mob 1120 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: load mob 1121 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: load mob 1122 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: load mob 1123 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: load mob 1124 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: load mob 1125 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: load mob 1126 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: load mob 1127 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: load mob 1128 | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: load mob 1130 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: load mob 1131 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: load mob 1132 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 760 / 760 | same |
| 220 | Harnessimp: rngseed 9003 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: load mob 3000 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: look wizard | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: purge wizard | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: load mob 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: look baker | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: purge baker | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: load mob 3002 | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: look grocer | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: purge grocer | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: load mob 3003 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: look weaponsmith | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: purge weaponsmith | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: load mob 3004 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: look armourer | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: purge armourer | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: load mob 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: purge thief | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: load mob 3006 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: look captain | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: purge captain | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: load mob 3007 | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: look sailor | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: purge sailor | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: load mob 3008 | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: look boy | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: purge boy | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: load mob 3009 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: look jeweller | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: purge jeweller | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: load mob 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: look leather | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: purge leather | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: load mob 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: look Hassan | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: purge Hassan | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: load mob 3012 | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: look healer | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: purge healer | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: load mob 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: load mob 3021 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: look guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: load mob 3022 | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: look guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: load mob 3023 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: look guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: purge guildmaster | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: load mob 3024 | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: look sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: purge sorcerer | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: load mob 3025 | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: look templar | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: purge templar | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: load mob 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: look assassin | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: purge assassin | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: load mob 3027 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: look knight | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: purge knight | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: load mob 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: look bartender | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: purge bartender | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: load mob 3041 | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: look waiter | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: purge waiter | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: load mob 3042 | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: look waiter | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: purge waiter | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: load mob 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: look waiter | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: purge waiter | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: load mob 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: look waiter | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: purge waiter | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: load mob 3045 | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: look waiter | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: purge waiter | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: load mob 3046 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: look filthy | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: purge filthy | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: load mob 3060 | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: load mob 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look janitor | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: purge janitor | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: load mob 3062 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: purge fido | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: load mob 3063 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: look vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: purge vagabond | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: load mob 3064 | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: look drunk | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: purge drunk | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: look beggar | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: purge beggar | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: load mob 3066 | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: look cat | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: purge cat | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: load mob 3067 | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: load mob 3068 | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: load mob 3069 | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: load mob 3070 | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: look shopkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: purge shopkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: load mob 3071 | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: load mob 3072 | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: load mob 3090 | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: look kitten | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: purge kitten | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: load mob 3091 | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: look puppy | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: purge puppy | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: load mob 3092 | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: look beagle | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: purge beagle | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: load mob 3093 | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: look rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: purge rottweiler | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: load mob 3094 | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: purge wolf | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: load mob 3095 | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: look eagle | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: purge eagle | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: load mob 3096 | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: purge lion | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: load mob 3097 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: look tiger | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: purge tiger | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: load mob 3100 | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: look maid | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: purge maid | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: load mob 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: look sexton | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: purge sexton | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: load mob 3121 | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: look swan | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: purge swan | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: load mob 3122 | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: look duckling | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: purge duckling | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: load mob 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: look sparrow | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: purge sparrow | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: load mob 3124 | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: look duck | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: purge duck | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: load mob 3140 | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: look captain | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: purge captain | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: load mob 3141 | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: purge cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: load mob 3142 | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: look secretary | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: purge secretary | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: load mob 3143 | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: look mayor | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: purge mayor | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: load mob 3144 | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: look crier | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: purge crier | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: load mob 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: look esme | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: purge esme | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: load mob 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: look Melancholy | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: purge Melancholy | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: load mob 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: look lister | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: purge lister | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: load mob 3162 | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: look otho | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: purge otho | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: load mob 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: purge thief | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 739 / 739 | same |
| 417 | Harnessimp: rngseed 9004 | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: load mob 300 | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: load mob 301 | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: load mob 303 | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: load mob 304 | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: load mob 305 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: load mob 306 | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: load mob 308 | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: load mob 309 | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: load mob 350 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 192 / 192 | same |
| 446 | Harnessimp: rngseed 9005 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: load mob 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: load mob 6002 | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: load mob 6003 | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: load mob 6004 | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: load mob 6005 | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: load mob 6100 | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: load mob 6101 | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: load mob 6102 | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: load mob 6103 | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: load mob 6112 | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: load mob 6115 | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: load mob 6116 | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 258 / 258 | same |
| 484 | Harnessimp: rngseed 9006 | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: load mob 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: load mob 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 492 | Harnessimp: rngseed 9007 | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: load mob 6301 | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: load mob 6302 | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: load mob 6303 | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: load mob 6304 | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: load mob 6305 | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: load mob 6306 | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: load mob 6307 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: load mob 6308 | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: load mob 6309 | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: load mob 6310 | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: load mob 6311 | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: load mob 6312 | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: load mob 6313 | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: load mob 6314 | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: load mob 6315 | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: load mob 6316 | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: load mob 6317 | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: load mob 6318 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: load mob 6319 | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 445 / 445 | same |
| 551 | Harnessimp: rngseed 9008 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: load mob 7700 | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: load mob 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: load mob 7702 | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: load mob 7703 | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: load mob 7704 | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: load mob 7705 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: load mob 7706 | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: load mob 7707 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: load mob 7708 | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: load mob 7709 | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: load mob 7710 | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: load mob 7711 | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: load mob 7712 | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: load mob 7713 | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: load mob 7714 | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: load mob 7715 | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: load mob 7716 | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: load mob 7717 | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: load mob 7718 | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: load mob 7719 | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 723 / 723 | same |
| 613 | Harnessimp: rngseed 9009 | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: load mob 9201 | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: look mountain | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: purge mountain | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: load mob 9202 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: look cyclops | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: purge cyclops | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: load mob 9203 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: load mob 9204 | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: load mob 9205 | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: load mob 9206 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: load mob 9207 | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: load mob 9208 | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: load mob 9209 | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: load mob 9210 | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: load mob 9211 | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: load mob 9212 | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: load mob 9214 | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: load mob 9215 | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: load mob 9216 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: load mob 9217 | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: load mob 9218 | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: load mob 9219 | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: load mob 9220 | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: load mob 9221 | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: load mob 9222 | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: load mob 9223 | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: load mob 9224 | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: load mob 9225 | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: load mob 9226 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: load mob 9227 | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: load mob 9228 | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: load mob 9229 | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: load mob 9230 | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: load mob 9231 | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: load mob 9232 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: load mob 9233 | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: load mob 9234 | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: load mob 9235 | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: load mob 9236 | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: load mob 9237 | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: load mob 9238 | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1055 / 1055 | same |
| 726 | Harnessimp: rngseed 9010 | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: load mob 2001 | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: load mob 2002 | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: load mob 2003 | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: load mob 2004 | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: load mob 2005 | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: load mob 2006 | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: load mob 2007 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: load mob 2008 | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: load mob 2009 | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: load mob 2010 | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: load mob 2011 | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: load mob 2012 | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: load mob 2013 | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: load mob 2014 | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: load mob 2015 | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: load mob 2016 | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: load mob 2017 | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 390 / 390 | same |
| 779 | Harnessimp: rngseed 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: load mob 3400 | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: load mob 3401 | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: load mob 3402 | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: load mob 3403 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: load mob 3404 | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: load mob 3405 | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: load mob 3406 | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: load mob 3407 | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: load mob 3408 | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: load mob 3409 | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: load mob 3410 | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: load mob 3411 | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: load mob 3412 | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: load mob 3413 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: load mob 3414 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: load mob 3415 | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: load mob 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 391 / 391 | same |
| 832 | Harnessimp: rngseed 9012 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: load mob 6600 | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: look youth | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: purge youth | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: load mob 6601 | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: look teddy | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: purge teddy | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: load mob 6602 | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: look doll | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: purge doll | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: load mob 6603 | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: look soldier | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: purge soldier | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: load mob 6604 | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: look bear | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: purge bear | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: load mob 6605 | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: look doll | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: purge doll | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: load mob 6606 | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: look nanny | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: purge nanny | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: load mob 6607 | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: purge guard | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: load mob 6608 | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: look brat | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: purge brat | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 87 / 87 | same |
| 861 | Harnessimp: rngseed 9013 | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: load mob 2200 | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: load mob 2201 | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: load mob 2202 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: load mob 2203 | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: load mob 2204 | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: load mob 2205 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: load mob 2206 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: load mob 2207 | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: load mob 2220 | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: load mob 2221 | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: load mob 2222 | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: load mob 2223 | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: load mob 2225 | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: load mob 2226 | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: load mob 2227 | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: load mob 2240 | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: load mob 2241 | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: load mob 2242 | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: load mob 2243 | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 866 / 866 | same |
| 920 | Harnessimp: rngseed 9014 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: load mob 8600 | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13 / 13 | same |
| 925 | Harnessimp: rngseed 9015 | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: load mob 5100 | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: load mob 5101 | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: load mob 5102 | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: load mob 5103 | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: load mob 5104 | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: load mob 5105 | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: load mob 5106 | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: load mob 5107 | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: load mob 5108 | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: load mob 5109 | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: load mob 5110 | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: load mob 5111 | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 459 / 459 | same |
| 963 | Harnessimp: rngseed 9016 | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: load mob 5200 | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: load mob 5201 | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: load mob 5202 | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: load mob 5203 | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: load mob 5204 | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: load mob 5205 | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: load mob 5206 | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: load mob 5207 | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: load mob 5208 | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 196 / 196 | same |
| 992 | Harnessimp: rngseed 9017 | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: load mob 6500 | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: load mob 6501 | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: load mob 6502 | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: load mob 6503 | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: load mob 6504 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: load mob 6505 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: load mob 6506 | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: load mob 6507 | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: load mob 6508 | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: load mob 6509 | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: load mob 6510 | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: load mob 6511 | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: load mob 6512 | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: load mob 6513 | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: load mob 6514 | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: load mob 6515 | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: load mob 6516 | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: load mob 6517 | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 534 / 534 | same |
| 1048 | Harnessimp: rngseed 9018 | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: load mob 9101 | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: load mob 9102 | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: load mob 9103 | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: load mob 9104 | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: load mob 9105 | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: load mob 9106 | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: load mob 9107 | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 268 / 268 | same |
| 1071 | Harnessimp: rngseed 9019 | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: load mob 5000 | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: load mob 5001 | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: load mob 5002 | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: load mob 5003 | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: load mob 5004 | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: load mob 5005 | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: load mob 5006 | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: load mob 5007 | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: load mob 5008 | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: load mob 5009 | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: load mob 5010 | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: load mob 5011 | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: load mob 5012 | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: load mob 5013 | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: load mob 5014 | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: load mob 5015 | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: load mob 5017 | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 381 / 381 | same |
| 1124 | Harnessimp: rngseed 9020 | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: load mob 9301 | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: load mob 9302 | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: load mob 9303 | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: load mob 9304 | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: load mob 9305 | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: load mob 9306 | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: load mob 9307 | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: load mob 9308 | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: load mob 9309 | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: load mob 9310 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: load mob 9311 | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: load mob 9312 | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: load mob 9313 | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: load mob 9314 | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: load mob 9315 | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: load mob 9316 | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: load mob 9317 | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: load mob 9318 | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: load mob 9319 | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: load mob 9320 | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: load mob 9321 | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: load mob 9322 | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: load mob 9323 | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: load mob 9324 | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: load mob 9325 | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: load mob 9326 | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: load mob 9327 | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: load mob 9328 | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: load mob 9329 | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: load mob 9330 | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: load mob 9331 | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: load mob 9332 | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1359 / 1359 | same |
| 1222 | Harnessimp: rngseed 9021 | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: load mob 1500 | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: load mob 1501 | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: load mob 1502 | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: load mob 1503 | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: load mob 1504 | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: load mob 1505 | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: load mob 1507 | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: load mob 1508 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: load mob 1509 | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: load mob 1510 | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: load mob 1511 | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: load mob 1512 | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: load mob 1513 | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: load mob 1514 | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: load mob 1515 | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: load mob 1516 | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: load mob 1517 | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: load mob 1518 | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: load mob 1519 | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: load mob 1520 | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: load mob 1521 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: load mob 1522 | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: load mob 1523 | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: load mob 1524 | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: load mob 1526 | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 482 / 482 | same |
| 1299 | Harnessimp: rngseed 9022 | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: load mob 3600 | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: load mob 3601 | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: load mob 3602 | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: load mob 3603 | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: load mob 3604 | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: load mob 3605 | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 81 / 81 | same |
| 1319 | Harnessimp: rngseed 9023 | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: load mob 8900 | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: load mob 8901 | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: load mob 8902 | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: load mob 8903 | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: load mob 8904 | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: load mob 8905 | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: load mob 8906 | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: load mob 8907 | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: load mob 8908 | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: load mob 8909 | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: load mob 8910 | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 308 / 308 | same |
| 1354 | Harnessimp: rngseed 9025 | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: load mob 1300 | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: load mob 1301 | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: load mob 1302 | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: load mob 1303 | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: load mob 1304 | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: load mob 1305 | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: load mob 1306 | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: load mob 1307 | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: load mob 1308 | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: load mob 1309 | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: load mob 1310 | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: load mob 1311 | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: load mob 1312 | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Harnessimp: load mob 1313 | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Harnessimp: load mob 1314 | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: load mob 1315 | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: load mob 1316 | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: load mob 1317 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: load mob 1318 | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: load mob 1319 | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: load mob 1320 | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: load mob 1321 | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: load mob 1322 | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1424 | Harnessimp: load mob 1323 | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: load mob 1324 | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: load mob 1325 | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: load mob 1326 | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Harnessimp: load mob 1327 | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: load mob 1328 | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: load mob 1329 | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Harnessimp: load mob 1330 | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Harnessimp: load mob 1331 | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: load mob 1332 | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1454 | Harnessimp: load mob 1333 | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: load mob 1334 | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Harnessimp: load mob 1335 | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: load mob 1336 | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: load mob 1337 | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: load mob 1338 | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: load mob 1339 | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Harnessimp: load mob 1340 | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: load mob 1341 | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: load mob 1342 | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: load mob 1343 | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: load mob 1344 | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Harnessimp: load mob 1345 | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Harnessimp: load mob 1346 | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: load mob 1347 | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: load mob 1348 | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Harnessimp: load mob 1349 | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: load mob 1350 | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: load mob 1351 | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: load mob 1352 | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Harnessimp: load mob 1353 | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1516 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Harnessimp: load mob 1354 | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1519 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1520 | Harnessimp: load mob 1355 | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Harnessimp: load mob 1356 | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Harnessimp: load mob 1357 | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1529 | Harnessimp: load mob 1358 | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1531 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Harnessimp: load mob 1359 | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1535 | Harnessimp: load mob 1360 | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Harnessimp: load mob 1361 | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Harnessimp: load mob 1362 | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Harnessimp: load mob 1363 | 1 (prompt) / 1 (prompt) |  | same |
| 1545 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Harnessimp: load mob 1364 | 1 (prompt) / 1 (prompt) |  | same |
| 1548 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1550 | Harnessimp: load mob 1365 | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2744 / 2744 | same |
| 1554 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 303.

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

### Step 8: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 9: `Harnessimp: goto 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Void [Room 1]
  You are floating in nothing.

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 9000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: load mob 1200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 12: `Harnessimp: look Heimdall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Standing over 7 feet tall and muscled as only a god can be, Heimdall keeps
his unsleeping gaze over the Rainbow bridge.  His trusty Gjallor-horn never
leaves his side, and shall remain unwinded until the dread ship Naglfar sails
towards Valhalla on the dawn of Ragnarok.
Heimdall is in excellent condition.

<<20>>
```

</details>

### Step 13: `Harnessimp: purge Heimdall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 14: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 15: `Harnessimp: rngseed 9001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Harnessimp: load mob 600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 17: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This guard is surely a trained and skilled fighter.  He is fully armed and
armored, and he uses his equipment with a practiced precision.  Luckily for
you, this guard will only use his deadly skills for the good of the citizens of
Ofcol.
The Ofcol cityguard is in excellent condition.

<<20>>
```

</details>

### Step 18: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Harnessimp: load mob 601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 20: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Diana is a beautiful, powerfully built woman.  She wears platinum armor for
three reasons.  The first is to show she is strong enough to withstand the
weight.  The second is to show her rank of office.  The third is that platinum
is the hardest metal she can find.  She is willing to defend Ofcol to her
death.
Marshall Diana is in excellent condition.

<<20>>
```

</details>

### Step 21: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Harnessimp: load mob 602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 23: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Derrick is a very big man.  He has acquired this station, not by brains or
charm, but by brute strength.  He had fought in three orc wars and is a
descendent of a surviving cityguard of old Thalos.  He believes that everything
has to be hard won to be kept, and that laxity is for the weak.
Captain Derrick is in excellent condition.

<<20>>
```

</details>

### Step 24: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Harnessimp: load mob 603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 26: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Jacklyn is pale and wiry, but then, so are most other witches.  The fact that
Jacklyn is a mage and a warrior makes her the perfect captain of the citadel
guards.  Jacklyn is very beautiful, but whether it is due to her pale softness
or her magic, no one has ever found out.  She isn't very strong physically, but
she need not be.
Captain Jacklyn is in excellent condition.

<<20>>
```

</details>

### Step 27: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: load mob 604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 29: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Jim is big and brawny, just like what you'd expect of a blacksmith.  He is
smiling a very big smile, as he looks at your coins.  You wonder if he likes
the metals or the value of the coins.
Jim the Blacksmith is in excellent condition.

<<20>>
```

</details>

### Step 30: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 31: `Harnessimp: load mob 605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 32: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sam is a middle-aged workman.  He looks tired, but never too tired to get that
last sale from you.  He grins at you slightly.
Sam is in excellent condition.

<<20>>
```

</details>

### Step 33: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 34: `Harnessimp: load mob 606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 35: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Madam Tracy is a bit old, but not to the point of senility.  Besides, she knows
the hard ways of this world and is ready for it.  She spends her time at the
shop, trading little things (for a wee bit of profit).
Madam Tracy is in excellent condition.

<<20>>
```

</details>

### Step 36: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: load mob 607`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 38: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Marty is a big man.  He used to hunt the animals he sells, but now he lets his
son, Jim, raise and slaughter the animals for him.  Marty still knows how to
kill, though.
Marty is in excellent condition.

<<20>>
```

</details>

### Step 39: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 40: `Harnessimp: load mob 608`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 41: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Elizabeth is a very happy woman.  She can't believe the nice weather here in
Ofcol, and the great vegetables this land produces is unbelievable to her too.
Farmer Elizabeth smiles at you nicely, but you bet she is doing that just to
get a good price off of you!
Farmer Elizabeth is in excellent condition.

<<20>>
```

</details>

### Step 42: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 43: `Harnessimp: load mob 609`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 44: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Granny Jenkins is a feeble woman, but she knows her brew.  She might be very
old, but she is still in charge of the still.  She cackles lightly at herself
every time she tastes her whiskey, which is quite often!
Granny Jenkins cackles again.
Granny Jenkins is in excellent condition.

<<20>>
```

</details>

### Step 45: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: load mob 610`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 47: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Jack is the son of Marty, and you can see the family resemblance (especially in
their shared affinity for slaughtering animals.)  Jack leers at you as you
enter.  "Came by to watch, eh?", he asks.
Jack is in excellent condition.

<<20>>
```

</details>

### Step 48: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Harnessimp: load mob 611`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 50: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Farmer Sara is all covered with bits of straw and grime, but underneath all
that, she doesn't look that bad.  She smiles at you demurely, and goes back to
her work.
Farmer Sara is in excellent condition.

<<20>>
```

</details>

### Step 51: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 52: `Harnessimp: load mob 612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 53: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hen has yellow feathers and small wings.  It looks like a chicken, if
you've ever seen one.
A hen is in excellent condition.

<<20>>
```

</details>

### Step 54: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 55: `Harnessimp: load mob 613`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 56: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cow is here happily grazing.  It moos at you and goes back to grazing.
The cow is in excellent condition.

<<20>>
```

</details>

### Step 57: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 58: `Harnessimp: load mob 614`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 59: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cow is just standing here.  She moos at you and otherwise ignores you.
The cow is in excellent condition.

<<20>>
```

</details>

### Step 60: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 61: `Harnessimp: load mob 615`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 62: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The horse whinnies at you, then runs around you a few times, then just goes
back to grazing.
The young horse is in excellent condition.

<<20>>
```

</details>

### Step 63: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 64: `Harnessimp: load mob 616`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 65: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The pig looks dirty.  It snorts and sniffs at you, then goes back to its slop.
The pig is in excellent condition.

<<20>>
```

</details>

### Step 66: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: load mob 617`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The citizen smiles at you.  He is having a great day, and he wishes the same
for you.  He looks at you strangely, though, wondering why you are so armed and
armored.
The citizen is in excellent condition.

<<20>>
```

</details>

### Step 69: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 70: `Harnessimp: load mob 618`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 71: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The citizen smiles at you.  She is having a great day, and she wishes the same
for you.  She looks at you strangely, though, wondering why you are so armed
and armored.
The citizen is in excellent condition.

<<20>>
```

</details>

### Step 72: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 73: `Harnessimp: load mob 619`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 74: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The little boy looks up at you and says, 'Hi.  Can I have a piece of candy?'
He then smiles and runs away, remembering his game.
The boy is in excellent condition.

<<20>>
```

</details>

### Step 75: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 76: `Harnessimp: load mob 620`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 77: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The little girl looks up at you and says, 'Hi.  Can I have a pretty little
coin?'  She then smiles and runs away, remembering her game.
The girl is in excellent condition.

<<20>>
```

</details>

### Step 78: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 79: `Harnessimp: load mob 621`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 80: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The maid startles at your presence.  'You are ruining my floors!  Wait till
Master and Mistress come back.  You will get me in trouble!  Shoo!', she says.
She hits you with her broom.
The maid is in excellent condition.

<<20>>
```

</details>

### Step 81: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 82: `Harnessimp: load mob 622`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 83: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Nyles is a hefty guy, who looks like he's waiting for the next bar fight to
join in.  He keeps an eye on you and his glasses, making sure you don't steal
any.
Nyles the Bartender is in excellent condition.

<<20>>
```

</details>

### Step 84: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 85: `Harnessimp: load mob 623`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 86: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This guard is surely a trained and skilled fighter.  He is fully armed and
armored, and he uses his equipment with a practiced precision.  Luckily for
you, this guard will only use his deadly skills for the good of the citizens of
Ofcol.
The Ofcol cityguard is in excellent condition.

<<20>>
```

</details>

### Step 87: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 88: `Harnessimp: load mob 624`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 89: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
After years of traveling around the world, this bard has decided to stay in the
peaceful city of Ofcol, and to sing of its unmatched glories.  He smiles at
you, hinting toward a tip from you in ever a subtle way.
A bard is in excellent condition.

<<20>>
```

</details>

### Step 90: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 91: `Harnessimp: load mob 625`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 92: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The servant smiles good-naturedly at you, then goes on his duties.
A servant is in excellent condition.

<<20>>
```

</details>

### Step 93: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 94: `Harnessimp: load mob 626`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 95: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This young man smiles at you, but is too busy to chat.
A squire is in excellent condition.

<<20>>
```

</details>

### Step 96: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: load mob 627`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 98: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The page smiles for you, asking if he can do you a favor too.
A page is in excellent condition.

<<20>>
```

</details>

### Step 99: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 100: `Harnessimp: load mob 628`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 101: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Priestess of Ofcol is an old woman, perfectly at peace with herself and
with the world.  She devotes all her time to help teach you the ways of her
god, Bahamut.  The dragon symbol around her neck looks almost alive.
The Priestess of Ofcol is in excellent condition.

<<20>>
```

</details>

### Step 102: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 103: `Harnessimp: load mob 629`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 104: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He smiles at you, with the enthusiasm of a little kid.  "What're you doing just
STANDING here, young man?  Go help that other squire there!", he yells.  He
turns to you and with a consipatory tone, whispers, "Kids!"
Chaplain Jerrold is in excellent condition.

<<20>>
```

</details>

### Step 105: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Harnessimp: load mob 630`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 107: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This person looks almost like a dragon itself.  His golden scales gleam with
power.  He smiles at you with a vicious grin.  You're happy that he doesn't
look upset at your presence.
A Dragonlord is in excellent condition.

<<20>>
```

</details>

### Step 108: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 109: `Harnessimp: load mob 631`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 110: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This dragon's head is taller than you.  He is annoyed at your disturbance, but
realizing that you're no danger to him, he ignores you.  He waves to one of
his attendants to escort you away.
The Ancient Gold Dragon is in excellent condition.

<<20>>
```

</details>

### Step 111: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 112: `Harnessimp: load mob 632`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 113: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This elder servant to the Gold Dragon is very loyal to him, willing to risk
his life for his liege.
An attendant of the dragon is in excellent condition.

<<20>>
```

</details>

### Step 114: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 115: `Harnessimp: load mob 633`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 116: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This person looks like a dragon itself.  His golden scales gleam with power.
He smiles at you, showing very sharp teeth.
A Dragonknight is in excellent condition.

<<20>>
```

</details>

### Step 117: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 118: `Harnessimp: load mob 634`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 119: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This guard is surely a trained and skilled fighter.  He is fully armed and
armored, and he uses his equipment with a practiced precision.  Luckily for
you, this guard will only use his deadly skills for the good of the citizens of
Ofcol.
The Ofcol cityguard is in excellent condition.

<<20>>
```

</details>

### Step 120: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 121: `Harnessimp: rngstat`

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

### Step 122: `Harnessimp: rngseed 9002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 123: `Harnessimp: load mob 1100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 124: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Elven Wizard looks at you in a solemn sort of way.  His gaze seems to
penetrate through your innermost being.  He is wearing a silvery cloak
and holding a multi-colored staff.  Although he appears to be older
than the oldest man, he seems to have an inner strength which most mortals
cannot overcome.
The Elven Wizard is in excellent condition.

<<20>>
```

</details>

### Step 125: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 126: `Harnessimp: load mob 1101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 127: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Ring Keeper is a rather big but short halfling.  His short stature and
bulbous nose belie his true nature.  An elven sword that glows with a blue
light hangs from his belt, and on his finger you see the One Ring.  Although
usually a halfling of peace, he will fight you to the death if you attempt
to take away that which belongs to him.
The Keeper of the Ring is in excellent condition.

<<20>>
```

</details>

### Step 128: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 129: `Harnessimp: load mob 1102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 130: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Farmer Gamgee is a short, stout halfling of thirty years.  His skin has
been tanned from working the fields night and day.  He's quite a jolly
chap, always ready to befriend an injured bunny rabbit.
Farmer Gamgee is in excellent condition.

<<20>>
```

</details>

### Step 131: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 132: `Harnessimp: load mob 1103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The toddler is dressed in nothing but his birthday suit.  He crawls about
for he hasn't learned to walk yet.  He peers up at you and asks "da da?"
A toddler is in excellent condition.

<<20>>
```

</details>

### Step 134: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 135: `Harnessimp: load mob 1104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 136: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The nursemaid looks rather tired and worn out.  Taking care of so many
toddlers for too long has evidently taken its toll.  She looks to you and
in her eyes you can see her longing for a better life.
A nursemaid is in excellent condition.

<<20>>
```

</details>

### Step 137: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Harnessimp: load mob 1105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 139: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cow looks like it hasn't been milked in quite some time.  Although she
is past her prime, you see that she still has a lot of years left, and that
if provoked, her rear kick can be quite deadly.
A cow is in excellent condition.

<<20>>
```

</details>

### Step 140: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 141: `Harnessimp: load mob 1106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 142: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The pig appears quite happy to be a pig.  He is oblivious to your presence
and cares only for the care-free life that he leads.  It is enormously fat
and consequently cannot move around very quickly.
A pig is in excellent condition.

<<20>>
```

</details>

### Step 143: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 144: `Harnessimp: load mob 1107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 145: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The chicken is bright and healthy.  She has no weapons but her beak.
A chicken is in excellent condition.

<<20>>
```

</details>

### Step 146: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 147: `Harnessimp: load mob 1108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 148: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The bull is in top condition.  He looks like quite a fighter, nothing to be
reckoned with.  With his horns and his hooves he can attack just about
anything.
A bull is in excellent condition.

<<20>>
```

</details>

### Step 149: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 150: `Harnessimp: load mob 1109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 151: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The horse looks at you and turns away.  You can tell that it is afraid of you.
A horse is in excellent condition.

<<20>>
```

</details>

### Step 152: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 153: `Harnessimp: load mob 1110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 154: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The shiriff is over waist high, quite tall for a halfling.  His eyes are
ever roaming, looking for signs of trouble from riff-raff like you.  In
his belt is a thin dagger, and on his body he wears a suit of leather armor.
This is one halfling you don't want to mess with.
A shiriff is in excellent condition.

<<20>>
```

</details>

### Step 155: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 156: `Harnessimp: load mob 1111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 157: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The shiriff is over waist high, quite tall for a halfling.  His eyes are
ever roaming, looking for signs of trouble from riff raff like you.  In
his belt is a thin dagger, and on his body he wears a suit of leather armor.
This is one halfling you don't want to mess with.
A shiriff is in excellent condition.

<<20>>
```

</details>

### Step 158: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 159: `Harnessimp: load mob 1112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 160: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A personable yet serious halfling, the Thain looks at you and yells a
deep 'Hullo'.  He walks about comfortably, secure in the knowledge that
as long as he's in office, the Shire will always remain a safe haven for
Shire folk.
The Thain is in excellent condition.

<<20>>
```

</details>

### Step 161: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 162: `Harnessimp: load mob 1113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 163: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Innkeeper is a jolly old halfling who spends his days eavesdropping on
local gossip.  In his younger days, he was quite a seasoned traveller.
The Innkeeper is in excellent condition.

<<20>>
```

</details>

### Step 164: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `Harnessimp: load mob 1114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 166: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Miller is an impatient young halfling, always trying to command more
respect from his workers than he can get.  He looks like the type of person
who deserves a spanking but never got one.
The Miller is in excellent condition.

<<20>>
```

</details>

### Step 167: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 168: `Harnessimp: load mob 1115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 169: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The mill worker is in fine shape from the hard labor that he does at the
mill.  He doesn't notice your presence, but he looks like he could break you
in two without thinking about it.
The mill worker is in excellent condition.

<<20>>
```

</details>

### Step 170: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 171: `Harnessimp: load mob 1116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 172: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tall elven warrior is light and fair-skinned.  The expression that he wears
on his countenance is solemn and tragic.  He cares not for this world any
longer and wearies of it.
The elven warrior is in excellent condition.

<<20>>
```

</details>

### Step 173: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 174: `Harnessimp: load mob 1117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 175: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grim and cold, the dwarven prince is quite strong and bulky, even for the
dwarves of his land.  His glowing eyes peer out of his bushy face and stare
beyond your gaze.
The dwarven prince is in excellent condition.

<<20>>
```

</details>

### Step 176: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Harnessimp: load mob 1118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 178: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The shopkeeper will fight like a madman to protect his store from riff-raff
like you.
The shopkeeper is in excellent condition.

<<20>>
```

</details>

### Step 179: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 180: `Harnessimp: load mob 1119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 181: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The grocer is a large, jovial halfling who knows how to enjoy his pipeweed.
However, he also knows that it's worth protecting and so will do everything
in his power to prevent riff-raff like you from stealing it.
The grocer is in excellent condition.

<<20>>
```

</details>

### Step 182: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 183: `Harnessimp: load mob 1120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 184: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The blacksmith is a lean and mean fighting machine.  His knowledge of weapons
and armour would certainly help him in any fight against riff-raff like you.
The blacksmith is in excellent condition.

<<20>>
```

</details>

### Step 185: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 186: `Harnessimp: load mob 1121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 187: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The battle master is a wizened fighter, with many scars to prove his worth.
The battle master is in excellent condition.

<<20>>
```

</details>

### Step 188: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 189: `Harnessimp: load mob 1122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 190: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The halfling youth is not yet quite in the prime of his youth.  He's knee
high and you get the sudden urge to step on him.
A halfling youth is in excellent condition.

<<20>>
```

</details>

### Step 191: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 192: `Harnessimp: load mob 1123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 193: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The seasoned adventurer has seen his share of glory days.  Although he is
past his prime, he still looks like he could put up more than his share of
a good fight.
A seasoned adventurer is in excellent condition.

<<20>>
```

</details>

### Step 194: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 195: `Harnessimp: load mob 1124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 196: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The gossip is all talk and no action.  You're transfixed by her ability to
talk so much so quickly.
A local gossip is in excellent condition.

<<20>>
```

</details>

### Step 197: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 198: `Harnessimp: load mob 1125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 199: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She is the most beautiful creature you've seen in quite some time.  As you
stare at her, thoughts of all else vanish.  You get the sudden urge to grovel
at her feet, hoping she'll take you in like a lost puppy.  You wouldn't dare
harm a hair on her precious little head.
A halfling beauty is in excellent condition.

<<20>>
```

</details>

### Step 200: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 201: `Harnessimp: load mob 1126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 202: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The trainee smiles smugly, aware of your interest in him.  He's a little
fresh, but his enthusiasm and desire to please more than make up for what
he lacks in skill.
A trainee is in excellent condition.

<<20>>
```

</details>

### Step 203: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 204: `Harnessimp: load mob 1127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 205: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The urbanite seems very much at home in his surroundings.  His clothes are
all of the latest fashions and his manners impeccable.  He offers you some
coins if you'd be so good as to order a drink for him.
A chic urbanite is in excellent condition.

<<20>>
```

</details>

### Step 206: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 207: `Harnessimp: load mob 1128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 208: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The country bumpkin snores noisily.
A country bumpkin is in excellent condition.

<<20>>
```

</details>

### Step 209: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 210: `Harnessimp: load mob 1130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 211: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Innkeeper is a jolly old halfling who spends his days eavesdropping on
local gossip.  In his younger days, he was quite a seasoned traveller.
The Innkeeper is in excellent condition.

<<20>>
```

</details>

### Step 212: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 213: `Harnessimp: load mob 1131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 214: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is a very professional looking type.
The receptionist is in excellent condition.

<<20>>
```

</details>

### Step 215: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 216: `Harnessimp: load mob 1132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 217: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The shiriff is over waist high, quite tall for a halfling.
He looks at you, smiles and asks you if you have seen a halfling youth
somewhere outside the shire.
A shiriff is in excellent condition.

<<20>>
```

</details>

### Step 218: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 219: `Harnessimp: rngstat`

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

### Step 220: `Harnessimp: rngseed 9003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Harnessimp: load mob 3000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 222: `Harnessimp: look wizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wizard looks old and senile, and yet he looks like a very powerful
wizard. He is equipped with fine clothing, and is wearing many fine
rings and bracelets.
The wizard is in excellent condition.

<<20>>
```

</details>

### Step 223: `Harnessimp: purge wizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 224: `Harnessimp: load mob 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 225: `Harnessimp: look baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A fat, nice looking baker. But you can see that he has many scars on his
body.
The baker is in excellent condition.

<<20>>
```

</details>

### Step 226: `Harnessimp: purge baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 227: `Harnessimp: load mob 3002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 228: `Harnessimp: look grocer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A tall grocer, who moves two 200 pounds bag of flour around on his shoulders.
The grocer is in excellent condition.

<<20>>
```

</details>

### Step 229: `Harnessimp: purge grocer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 230: `Harnessimp: load mob 3003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 231: `Harnessimp: look weaponsmith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A young weaponsmith, who still has lots to learn.
The weaponsmith is in excellent condition.

<<20>>
```

</details>

### Step 232: `Harnessimp: purge weaponsmith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 233: `Harnessimp: load mob 3004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 234: `Harnessimp: look armourer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
An old but very strong armourer, he has made more armours in his
lifetime than you have ever seen.
The armourer is in excellent condition.

<<20>>
```

</details>

### Step 235: `Harnessimp: purge armourer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 236: `Harnessimp: load mob 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Well COUNT your money!
The thief is in excellent condition.

<<20>>
```

</details>

### Step 238: `Harnessimp: purge thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 239: `Harnessimp: load mob 3006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Harnessimp: look captain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This captain has killed more sharks than you have eaten peas.
The captain is in excellent condition.

<<20>>
```

</details>

### Step 241: `Harnessimp: purge captain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Harnessimp: load mob 3007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 243: `Harnessimp: look sailor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like a strong, fit sailor.
The sailor is in excellent condition.

<<20>>
```

</details>

### Step 244: `Harnessimp: purge sailor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 245: `Harnessimp: load mob 3008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 246: `Harnessimp: look boy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is young and close-cropped and looks quite happy.
The pet shop boy is in excellent condition.

<<20>>
```

</details>

### Step 247: `Harnessimp: purge boy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Harnessimp: load mob 3009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 249: `Harnessimp: look jeweller`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is fat and has a content although watchful look on his face.
The jeweller is in excellent condition.

<<20>>
```

</details>

### Step 250: `Harnessimp: purge jeweller`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 251: `Harnessimp: load mob 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 252: `Harnessimp: look leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She looks as an honest, hard-working artisan who only just earns enough to
keep herself going.
The leather worker is in excellent condition.

<<20>>
```

</details>

### Step 253: `Harnessimp: purge leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 254: `Harnessimp: load mob 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 255: `Harnessimp: look Hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Big. Very big.
Stupid. Very stupid.

Hassan, the guardian of  the Temple of Mota, towers over you.  He's over 12
feet tall, every inch of it muscle. It would be a Bad Thing to commit a crime
in his presence.
Hassan is in excellent condition.

<<20>>
```

</details>

### Step 256: `Harnessimp: purge Hassan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 257: `Harnessimp: load mob 3012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 258: `Harnessimp: look healer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Although retired from adventuring, the healer still lends a hand.
Type 'heal' to see a listing of spells.
The healer is in excellent condition.

<<20>>
```

</details>

### Step 259: `Harnessimp: purge healer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 260: `Harnessimp: load mob 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 261: `Harnessimp: look guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Even though your guildmaster looks old and tired, you can clearly see the
vast amount of knowledge she possesses. She is wearing fine magic clothing,
and you notice that she is surrounded by a blue shimmering aura.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 262: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 263: `Harnessimp: load mob 3021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 264: `Harnessimp: look guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You are in no doubt that this guildmaster is truly close to your god; he has
a peaceful, loving look. You notice that he is surrounded by a white aura.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 265: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 266: `Harnessimp: load mob 3022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 267: `Harnessimp: look guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You realize that whenever your guildmaster moves, you fail to notice it:
the way of the true thief.  She is dressed in poor clothing, having
the appearance of a beggar.
humanThe guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 268: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 269: `Harnessimp: load mob 3023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 270: `Harnessimp: look guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is your master. A short, strong dwarf with bulging muscles.  Several scars
across his body prove that he was using arms before you were born.  He
has a calm look on his face.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 271: `Harnessimp: purge guildmaster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 272: `Harnessimp: load mob 3024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 273: `Harnessimp: look sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is an experienced mage who has specialized in the field of Combat Magic.
He is here to guard the Mage's Guild and his superior knowledge of offensive
as well as defensive spells make him a deadly opponent.
The sorcerer is in excellent condition.

<<20>>
```

</details>

### Step 274: `Harnessimp: purge sorcerer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 275: `Harnessimp: load mob 3025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 276: `Harnessimp: look templar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He is a specially trained warrior belonging to the military order of the Faith.
His duty is to protect the faithful from persecution and infidel attacks and
his religious devotion combined with his superior skill makes him a deadly
opponent.
The knight templar is in excellent condition.

<<20>>
```

</details>

### Step 277: `Harnessimp: purge templar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 278: `Harnessimp: load mob 3026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 279: `Harnessimp: look assassin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a thief who has specialized in killing others as effectively as possible,
using all sorts of weapons.  His superior knowledge of how and where to use
them combined with his extraordinary stealth makes him a deadly opponent.
The assassin is in excellent condition.

<<20>>
```

</details>

### Step 280: `Harnessimp: purge assassin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 281: `Harnessimp: load mob 3027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 282: `Harnessimp: look knight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He is an expert warrior who has attained knighthood through countless
chivalrous deeds.  His duty is to protect the Guild of Swordsmen and his
extreme skill combined with his experience in warfare makes him a deadly
opponent.
The knight is in excellent condition.

<<20>>
```

</details>

### Step 283: `Harnessimp: purge knight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 284: `Harnessimp: load mob 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 285: `Harnessimp: look bartender`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A tired looking Bartender who hates trouble in his bar.
The bartender is in excellent condition.

<<20>>
```

</details>

### Step 286: `Harnessimp: purge bartender`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 287: `Harnessimp: load mob 3041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 288: `Harnessimp: look waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A tired looking waiter.
The waiter is in excellent condition.

<<20>>
```

</details>

### Step 289: `Harnessimp: purge waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 290: `Harnessimp: load mob 3042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 291: `Harnessimp: look waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The waiter is in excellent condition.

<<20>>
```

</details>

### Step 292: `Harnessimp: purge waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 293: `Harnessimp: load mob 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 294: `Harnessimp: look waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The waiter is in excellent condition.

<<20>>
```

</details>

### Step 295: `Harnessimp: purge waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 296: `Harnessimp: load mob 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 297: `Harnessimp: look waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The waiter is in excellent condition.

<<20>>
```

</details>

### Step 298: `Harnessimp: purge waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 299: `Harnessimp: load mob 3045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 300: `Harnessimp: look waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The waiter is in excellent condition.

<<20>>
```

</details>

### Step 301: `Harnessimp: purge waiter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 302: `Harnessimp: load mob 3046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 303: `Harnessimp: look filthy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Filthy looks real, ehm, dirty. He likes to keep his costumers happy,
but do not mess with him or else he'll get upset.
Filthy is in excellent condition.

<<20>>
```

</details>

### Step 304: `Harnessimp: purge filthy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 305: `Harnessimp: load mob 3060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 306: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 307: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 308: `Harnessimp: load mob 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 309: `Harnessimp: look janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
The janitor is in excellent condition.

<<20>>
```

</details>

### Step 310: `Harnessimp: purge janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 311: `Harnessimp: load mob 3062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 312: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fido is a small dog that has a foul smell and pieces of rotted meat hanging
around its teeth.
The beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 313: `Harnessimp: purge fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 314: `Harnessimp: load mob 3063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 315: `Harnessimp: look vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks pretty mean.
The vagabond is in excellent condition.

<<20>>
```

</details>

### Step 316: `Harnessimp: purge vagabond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 317: `Harnessimp: load mob 3064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 318: `Harnessimp: look drunk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A drunk who seems to be too happy, and to carry too much money.
The drunk is in excellent condition.

<<20>>
```

</details>

### Step 319: `Harnessimp: purge drunk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 320: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 321: `Harnessimp: look beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar looks like she is fed up with life.
The beggar is in excellent condition.

<<20>>
```

</details>

### Step 322: `Harnessimp: purge beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 323: `Harnessimp: load mob 3066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 324: `Harnessimp: look cat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The alley cat is half starved and more than a little feral.
An alley cat is in excellent condition.

<<20>>
```

</details>

### Step 325: `Harnessimp: purge cat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 326: `Harnessimp: load mob 3067`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 327: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 328: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 329: `Harnessimp: load mob 3068`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 330: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 331: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 332: `Harnessimp: load mob 3069`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 333: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 334: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 335: `Harnessimp: load mob 3070`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 336: `Harnessimp: look shopkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks very dangerous.  I wouldn't try to rob him.
The ancient potion-brewer is in excellent condition.

<<20>>
```

</details>

### Step 337: `Harnessimp: purge shopkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 338: `Harnessimp: load mob 3071`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 339: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 340: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 341: `Harnessimp: load mob 3072`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 342: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 343: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 344: `Harnessimp: load mob 3090`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 345: `Harnessimp: look kitten`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The kitten looks like a cute, little, fierce fighter.
The kitten is in excellent condition.

<<20>>
```

</details>

### Step 346: `Harnessimp: purge kitten`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 347: `Harnessimp: load mob 3091`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 348: `Harnessimp: look puppy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The puppy looks like a cute, little, fierce fighter.
The puppy is in excellent condition.

<<20>>
```

</details>

### Step 349: `Harnessimp: purge puppy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 350: `Harnessimp: load mob 3092`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 351: `Harnessimp: look beagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beagle looks like a fierce fighter.
The beagle is in excellent condition.

<<20>>
```

</details>

### Step 352: `Harnessimp: purge beagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 353: `Harnessimp: load mob 3093`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 354: `Harnessimp: look rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rottweiler looks like a strong, fierce fighter.
The rottweiler is in excellent condition.

<<20>>
```

</details>

### Step 355: `Harnessimp: purge rottweiler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 356: `Harnessimp: load mob 3094`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 357: `Harnessimp: look wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf looks like a strong, fearless fighter.
The wolf is in excellent condition.

<<20>>
```

</details>

### Step 358: `Harnessimp: purge wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 359: `Harnessimp: load mob 3095`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 360: `Harnessimp: look eagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The eagle looks like a strong fierce fighter.
The eagle is in excellent condition.

<<20>>
```

</details>

### Step 361: `Harnessimp: purge eagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 362: `Harnessimp: load mob 3096`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 363: `Harnessimp: look lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The great lion looks very fierce.
The lion is in excellent condition.

<<20>>
```

</details>

### Step 364: `Harnessimp: purge lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 365: `Harnessimp: load mob 3097`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 366: `Harnessimp: look tiger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The large, striped tiger looks like a savage fighter.
The tiger is in excellent condition.

<<20>>
```

</details>

### Step 367: `Harnessimp: purge tiger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 368: `Harnessimp: load mob 3100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 369: `Harnessimp: look maid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She is very beautiful with golden hair, and deep blue eyes. A good reason
for coming here more often.
The maid is in excellent condition.

<<20>>
```

</details>

### Step 370: `Harnessimp: purge maid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 371: `Harnessimp: load mob 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 372: `Harnessimp: look sexton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sexton looks like he is relaxing after another grave-digging job.
The sexton is in excellent condition.

<<20>>
```

</details>

### Step 373: `Harnessimp: purge sexton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 374: `Harnessimp: load mob 3121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 375: `Harnessimp: look swan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The white swan is very elegant.
The swan is in excellent condition.

<<20>>
```

</details>

### Step 376: `Harnessimp: purge swan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 377: `Harnessimp: load mob 3122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 378: `Harnessimp: look duckling`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The duckling is adorable, it looks most of all like a tiny furball.
The duckling is in excellent condition.

<<20>>
```

</details>

### Step 379: `Harnessimp: purge duckling`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 380: `Harnessimp: load mob 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 381: `Harnessimp: look sparrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sparrow looks like it is enjoying life.
The sparrow is in excellent condition.

<<20>>
```

</details>

### Step 382: `Harnessimp: purge sparrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 383: `Harnessimp: load mob 3124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 384: `Harnessimp: look duck`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The duck is quite fat.  It looks like it is enjoying life.
The duck is in excellent condition.

<<20>>
```

</details>

### Step 385: `Harnessimp: purge duck`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 386: `Harnessimp: load mob 3140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 387: `Harnessimp: look captain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, angry captain.
The captain is in excellent condition.

<<20>>
```

</details>

### Step 388: `Harnessimp: purge captain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 389: `Harnessimp: load mob 3141`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 390: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, angry guard.
The cityguard is in excellent condition.

<<20>>
```

</details>

### Step 391: `Harnessimp: purge cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 392: `Harnessimp: load mob 3142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 393: `Harnessimp: look secretary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She looks very busy.
The Secretary says 'Sorry, but the Mayor is extremely busy today'.
The Secretary says 'Please sit down and have a seat in the meantime'.
The secretary is in excellent condition.

<<20>>
```

</details>

### Step 394: `Harnessimp: purge secretary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 395: `Harnessimp: load mob 3143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 396: `Harnessimp: look mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is a stocky, middle-aged man with thin, grey hair.
The mayor is in excellent condition.

<<20>>
```

</details>

### Step 397: `Harnessimp: purge mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 398: `Harnessimp: load mob 3144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 399: `Harnessimp: look crier`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is very good at his job - completely dissolved in tears.
The town crier is in excellent condition.

<<20>>
```

</details>

### Step 400: `Harnessimp: purge crier`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 401: `Harnessimp: load mob 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 402: `Harnessimp: look esme`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Esme brushes a lock of dark hair away from her wire-rimmed glasess and
smiles warmly at you.
Esme is in excellent condition.

<<20>>
```

</details>

### Step 403: `Harnessimp: purge esme`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 404: `Harnessimp: load mob 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 405: `Harnessimp: look Melancholy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ragged brown hair frames a ghostly, pale face.  Puffy eyelids surround two
sky blue, haunting eyes.  An old, brown robe is wrapped around her frail
frame.  She looks up from her pile of papers and maps and looks inquiringly
at you, smiling faintly.
Melancholy is in excellent condition.

<<20>>
```

</details>

### Step 406: `Harnessimp: purge Melancholy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 407: `Harnessimp: load mob 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 408: `Harnessimp: look lister`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is Melancholy's pet tree snake, Lister.  Something seems odd about his
jaw, almost as if he were smiling at you.  He's quite friendly, but don't
get him drunk.
Lister is in excellent condition.

<<20>>
```

</details>

### Step 409: `Harnessimp: purge lister`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 410: `Harnessimp: load mob 3162`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 411: `Harnessimp: look otho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Otho is grotesquely fat man dressed in rich clothes.  Apparently the money
changing business pays quite well in this busy city, or possibly the rumors
of his fencing services are true...
Otho the Changer is in excellent condition.

<<20>>
```

</details>

### Step 412: `Harnessimp: purge otho`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 413: `Harnessimp: load mob 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 414: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Well COUNT your money!
The thief is in excellent condition.

<<20>>
```

</details>

### Step 415: `Harnessimp: purge thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 416: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 739, port 739.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 417: `Harnessimp: rngseed 9004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 418: `Harnessimp: load mob 300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 419: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Aruncus is a tall, skinny druid with a face marked by nature.
He seems to be in peace with himself and his surroundings.
Aruncus the Druid is in excellent condition.

<<20>>
```

</details>

### Step 420: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 421: `Harnessimp: load mob 301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 422: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sorbus bares the marks of a long, hard life in solitude.
He is dressed in simple clothing and looks like he has little
or nothing to say.
Sorbus the Hermit is in excellent condition.

<<20>>
```

</details>

### Step 423: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 424: `Harnessimp: load mob 303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 425: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He seems like a nice person with no interest in harming you or others.
He wears normal, light clothing and has an anonymous face.
The citizen is in excellent condition.

<<20>>
```

</details>

### Step 426: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 427: `Harnessimp: load mob 304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 428: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She seems like a nice person with no interest in harming you or others.
She wears a minimum of clothing and has big ... eyes.
The citizen is in excellent condition.

<<20>>
```

</details>

### Step 429: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 430: `Harnessimp: load mob 305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 431: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Shudde-M'ell is about 15 ft long and is surrounded by an evil stench,
The worm is the protector of the treasure of G'harne and has been so
for as long anyone can remember.
Shudde-M'ell is in excellent condition.

<<20>>
```

</details>

### Step 432: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 433: `Harnessimp: load mob 306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 434: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Luxan is dressed in a strange jacket.
He looks like a mean trader from the outskirts of Midgaard.
His life is seems to be totally occupied with trading.
He looks very fit and capable of protecting his goods.
Luxan is in excellent condition.

<<20>>
```

</details>

### Step 435: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 436: `Harnessimp: load mob 308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 437: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Innkeeper looks skilled in brewing different beers and mixing the
wierdest drinks known. He also looks very big.
The Innkeeper is in excellent condition.

<<20>>
```

</details>

### Step 438: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 439: `Harnessimp: load mob 309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 440: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a small, furry creature with long ears and big feet.
The cute rabbit is in excellent condition.

<<20>>
```

</details>

### Step 441: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 442: `Harnessimp: load mob 350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 443: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ravan's pet dragon is about 3 ft. tall with small pointy teeth.
The small wings are eagerly trying to lift her from the ground,
but so far they haven't succeeded.
The pet dragon is in excellent condition.

<<20>>
```

</details>

### Step 444: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 445: `Harnessimp: rngstat`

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

### Step 446: `Harnessimp: rngseed 9005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 447: `Harnessimp: load mob 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 448: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is six feet tall and looks quite strong, muscles bulging under his heavy,
chequered shirt.  His features are worn with hard work and his expression is
one of a peaceful man leading a simple life.
John the Lumberjack is in excellent condition.

<<20>>
```

</details>

### Step 449: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 450: `Harnessimp: load mob 6002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 451: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The bear is a big, brown, furry animal with very large claws and very sharp
teeth.  It doesn't resemble those cute little thingies from toy shops at all.
The brown bear is in excellent condition.

<<20>>
```

</details>

### Step 452: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 453: `Harnessimp: load mob 6003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 454: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This small, furry creature with long ears and big feet has been attacked by
the dreaded rabbit rabies, a horrible disease that turns helpless and innocent
rabbits into ferocious and bloodthirsty monsters.
The ferocious rabbit is in excellent condition.

<<20>>
```

</details>

### Step 455: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 456: `Harnessimp: load mob 6004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 457: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She is a graceful creature on long, slender legs, and with large, brown eyes
looking back at you with an air of watchful interest.
The fallow deer is in excellent condition.

<<20>>
```

</details>

### Step 458: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 459: `Harnessimp: load mob 6005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 460: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large fox with beautiful, red-brown fur and a long, thick brush.
The brown fox is in excellent condition.

<<20>>
```

</details>

### Step 461: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 462: `Harnessimp: load mob 6100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 463: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is an exceptionally large wolf with thick, black fur.  Saliva is dripping
quickly from its long, white fangs.  It looks quite dangerous and very angry.
The vicious warg is in excellent condition.

<<20>>
```

</details>

### Step 464: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 465: `Harnessimp: load mob 6101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 466: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is an exceptionally large wolf with thick, black fur.  Saliva is dripping
quickly from its long, white fangs.  It looks quite dangerous and very angry.
The ferocious warg is in excellent condition.

<<20>>
```

</details>

### Step 467: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 468: `Harnessimp: load mob 6102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 469: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The large, grey wolf eyes you with interest while licking its lips.
The large, grey wolf is in excellent condition.

<<20>>
```

</details>

### Step 470: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 471: `Harnessimp: load mob 6103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 472: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The large, black wolf eyes you with interest while licking its lips.
The large, black wolf is in excellent condition.

<<20>>
```

</details>

### Step 473: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 474: `Harnessimp: load mob 6112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 475: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This enormous winged serpent has dark green scales covering most of its
colossal body.  Numerous holes in its heavy wings tell of many fights as does
the nicks in the horns on its head.  It smells as disgusting as only dragons
do.
The huge, green dragon is in excellent condition.

<<20>>
```

</details>

### Step 476: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 477: `Harnessimp: load mob 6115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 478: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This little fellow is only three foot tall with wild matted brown hair and long
tangled brown beard.  He wears ragged brown and green clothing and looks as if
he is having great fun.
Shargugh is in excellent condition.

<<20>>
```

</details>

### Step 479: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 480: `Harnessimp: load mob 6116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 481: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The druid looks quite old.  You would think him venerable, but you know
he would be a tough foe.
The elder druid is in excellent condition.

<<20>>
```

</details>

### Step 482: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 483: `Harnessimp: rngstat`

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

### Step 484: `Harnessimp: rngseed 9006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 485: `Harnessimp: load mob 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 486: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's a cute little multi-colored dragon...about 2 foot long.
It gracefully dances around your head.
A fairy dragon is in excellent condition.

<<20>>
```

</details>

### Step 487: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 488: `Harnessimp: load mob 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 489: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Golden maned and black all over.  It's quite a beautiful creature if not
for the fact it is hungry and is attacking you!
A griffin is in excellent condition.

<<20>>
```

</details>

### Step 490: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 491: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24, port 24.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 492: `Harnessimp: rngseed 9007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 493: `Harnessimp: load mob 6301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 494: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks freshly hatched and sprightly.  His young fangs are just
growing in as of late.
The young spider is in excellent condition.

<<20>>
```

</details>

### Step 495: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 496: `Harnessimp: load mob 6302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 497: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Old, scaly, but still with a lot of bite in him left.
Yevaud is in excellent condition.

<<20>>
```

</details>

### Step 498: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 499: `Harnessimp: load mob 6303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 500: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Wolf Spider is hairy, very hairy.
The Wolf Spider is in excellent condition.

<<20>>
```

</details>

### Step 501: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 502: `Harnessimp: load mob 6304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 503: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You notice an evil look in his eyes.
The orc is in excellent condition.

<<20>>
```

</details>

### Step 504: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 505: `Harnessimp: load mob 6305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 506: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You notice a glazed look in her eyes.
The Queen Wasp is in excellent condition.

<<20>>
```

</details>

### Step 507: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 508: `Harnessimp: load mob 6306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 509: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
An ordinary drone spider.
The drone spider is in excellent condition.

<<20>>
```

</details>

### Step 510: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 511: `Harnessimp: load mob 6307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 512: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She winks in and out.
The ethereal spider is in excellent condition.

<<20>>
```

</details>

### Step 513: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 514: `Harnessimp: load mob 6308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 515: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The slave does not mind you, but will fight like a warrior if attacked.
The slave of Arachnos is in excellent condition.

<<20>>
```

</details>

### Step 516: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 517: `Harnessimp: load mob 6309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 518: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Demoniac in nature, but more mischievous.  He twiddles his thumbs
and creates a magical treasure!
The quasit is in excellent condition.

<<20>>
```

</details>

### Step 519: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 520: `Harnessimp: load mob 6310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 521: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Bird Spider has very powerful jaws.
The Bird Spider is in excellent condition.

<<20>>
```

</details>

### Step 522: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 523: `Harnessimp: load mob 6311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 524: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A dishevelled veteran warrior in disguise is what he is, but he
means well.
The Hermit is in excellent condition.

<<20>>
```

</details>

### Step 525: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 526: `Harnessimp: load mob 6312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 527: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He delves deeper into you as you stare at him.
The Donjonkeeper is in excellent condition.

<<20>>
```

</details>

### Step 528: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 529: `Harnessimp: load mob 6313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 530: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like a lazy bum who sleeps half the time.
The guardian is in excellent condition.

<<20>>
```

</details>

### Step 531: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 532: `Harnessimp: load mob 6314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 533: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She is a very attractive spider with an ornate gown.  She tempts you
into being one of her many slaves.  She does not possess the venomous
fangs of normal spiders, but then, as you realize, she does not need
them.
Arachnos is in excellent condition.

<<20>>
```

</details>

### Step 534: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 535: `Harnessimp: load mob 6315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 536: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She is the last bastion of good in this realm.  Her mission is to
someday free the slaves of the Empress.
The Ki-Rin is in excellent condition.

<<20>>
```

</details>

### Step 537: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 538: `Harnessimp: load mob 6316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 539: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Rather small, you almost feel sad in killing it.
The young dragon wormkin is in excellent condition.

<<20>>
```

</details>

### Step 540: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 541: `Harnessimp: load mob 6317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 542: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A medium-sized dragon--seems it hasn't killed anything yet by itself.
The medium dragon wormkin is in excellent condition.

<<20>>
```

</details>

### Step 543: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 544: `Harnessimp: load mob 6318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 545: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This disgusting creature is at the size of a human crawling on all four.  It
has eight hairy legs that gives it a tremendous speed on almost any surface and
sharp poisonous fangs to paralyze or kill its prey.
The huge, poisonous spider is in excellent condition.

<<20>>
```

</details>

### Step 546: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 547: `Harnessimp: load mob 6319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 548: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This disgusting creature is at the size of a small elephant.  It has eight
huge, hairy legs that would give it a tremendous speed on almost any surface
if it wasn't so immensely fat.  Its large, bulbous eyes stare back at you.
The Queen Spider is in excellent condition.

<<20>>
```

</details>

### Step 549: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 550: `Harnessimp: rngstat`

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

### Step 551: `Harnessimp: rngseed 9008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 552: `Harnessimp: load mob 7700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 553: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a slate grey vaguely humanoid shape, devoid of any true features.
It stands before you with arms folded, seemingly uninterested in you.
The Astral Guardian is in excellent condition.

<<20>>
```

</details>

### Step 554: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 555: `Harnessimp: load mob 7701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 556: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The nightmare is a wholly evil being, sent out by the rulers of the lower
planes to torment mortals.  It vaguely resembles a horse, with a hide blacker
than the darkest night, and hooves that burn with unholy fires.
A pitch-black nightmare is in excellent condition.

<<20>>
```

</details>

### Step 557: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 558: `Harnessimp: load mob 7702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 559: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a shadowy creature with long talons and an evil grin, whose sole
purpose is to hunt down and slay mortals in order to obtain souls for her foul
master to torment.
An evil night hag is in excellent condition.

<<20>>
```

</details>

### Step 560: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 561: `Harnessimp: load mob 7703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 562: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see only a wavy distortion in the air.  You reach out to touch it, and
feel nothing, not even the slightest of motions.
An invisible stalker is in excellent condition.

<<20>>
```

</details>

### Step 563: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 564: `Harnessimp: load mob 7704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 565: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

<<20>>
```

</details>

### Step 566: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 567: `Harnessimp: load mob 7705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 568: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands almost as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.
A githyanki hunter is in excellent condition.

<<20>>
```

</details>

### Step 569: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 570: `Harnessimp: load mob 7706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 571: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki warrior is in excellent condition.

<<20>>
```

</details>

### Step 572: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 573: `Harnessimp: load mob 7707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 574: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki guardian is in excellent condition.

<<20>>
```

</details>

### Step 575: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 576: `Harnessimp: load mob 7708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 577: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands a full foot taller
than a normal man.  His features are obscured by a suit of ornately designed
splinted armor -- you only hear the hissing of his breath and the scraping
of his sword against its scabbard as it is unsheathed.
A githyanki knight is in excellent condition.

<<20>>
```

</details>

### Step 578: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 579: `Harnessimp: load mob 7709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 580: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands a full foot taller
than a normal man.  His features are obscured by a suit of ornately designed
splinted armor -- you only hear the hissing of his breath and the scraping
of his sword against its scabbard as it is unsheathed.
A githyanki protector is in excellent condition.

<<20>>
```

</details>

### Step 581: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 582: `Harnessimp: load mob 7710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 583: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands nearly as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow and
sunken.  The gish are well-versed in the arcane arts, unlike the normal gith
people.  You notice this from the blast of lightning headed towards you.
An evil gish is in excellent condition.

<<20>>
```

</details>

### Step 584: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 585: `Harnessimp: load mob 7711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 586: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands nearly as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow and
sunken.  The gish are well-versed in the arcane arts, unlike the normal gith
people.  You notice this from the blast of lightning headed towards you.
An evil gish is in excellent condition.

<<20>>
```

</details>

### Step 587: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 588: `Harnessimp: load mob 7712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 589: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned creature, clad all in black and bearing a silvery-
colored sword.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.  As you turn to flee, you feel the impact of a fireball against
your back.
A warlock of the Gith is in excellent condition.

<<20>>
```

</details>

### Step 590: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 591: `Harnessimp: load mob 7713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 592: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The lich-queen of the githyanki was once human, but no longer.  Her skin has
completely shrunken around her skull, held together solely by the force of
unholy magic and the powers of this plane of existence.  The cold glare of her
hollow eyes sends you into paroxysms of fright.
The lich-queen is in excellent condition.

<<20>>
```

</details>

### Step 593: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 594: `Harnessimp: load mob 7714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 595: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Lord Gith is the dead savior of the githyanki people, the warrior who led them
to freedom from their former enslavers, the mind flayers.  He has been dead
for centuries and stands before you now due to an unholy alliance with powers
beyond mortal ken.

He gestures towards you.  You feel your heart tremble and your throat begin
to tighten.  You are about to die.
Lord Gith is in excellent condition.

<<20>>
```

</details>

### Step 596: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 597: `Harnessimp: load mob 7715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 598: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The ghost makes no sound.  It is a shadowy shell of its former self, cursed
now to roam forever without rest.  The mind of this creature has been twisted
and destroyed in this torment, and it now envys and intends to destroy all the
true living beings it encounters, including you.
An insubstantial ghost is in excellent condition.

<<20>>
```

</details>

### Step 599: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 600: `Harnessimp: load mob 7716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 601: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a conniving humanoid, a descendant of a race of humans once enslaved
by the mindflayers and related to the githyanki.  Unfortunately, the two races
are bitter enemies, and this one happened to get caught.  He intends to escape.
An imprisoned githzerai is in excellent condition.

<<20>>
```

</details>

### Step 602: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 603: `Harnessimp: load mob 7717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 604: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a formerly tall humanoid creature, with four tentacles hanging from the
middle of its head.  It is hunched over, bent and scarred from torture inflicted
by the githyanki.  It cringes as you approach.
A tortured mindflayer prisoner is in excellent condition.

<<20>>
```

</details>

### Step 605: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 606: `Harnessimp: load mob 7718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 607: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The mighty scaled beast has been magically bound and subdued by the residents
of the keep.  Nevertheless, he is still an impressive sight, some twenty feet
in length with an even more massive wingspan.  He watches you, smoke drifting
from his open mouth.
The enslaved red dragon is in excellent condition.

<<20>>
```

</details>

### Step 608: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 609: `Harnessimp: load mob 7719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 610: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The fire feeds on your skin like a living being, licking out at your hair.
A massive blast of fire is in excellent condition.

<<20>>
```

</details>

### Step 611: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 612: `Harnessimp: rngstat`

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

### Step 613: `Harnessimp: rngseed 9009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 614: `Harnessimp: load mob 9201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 615: `Harnessimp: look mountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He wants to see what's on the other side of the mountain too.
The mountain climber is in excellent condition.

<<20>>
```

</details>

### Step 616: `Harnessimp: purge mountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 617: `Harnessimp: load mob 9202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 618: `Harnessimp: look cyclops`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like he's about to have dinner (maybe it's you?).
The cyclops is in excellent condition.

<<20>>
```

</details>

### Step 619: `Harnessimp: purge cyclops`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 620: `Harnessimp: load mob 9203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 621: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Rather small for an elemental form, looks like a reject.
A tiny elemental is in excellent condition.

<<20>>
```

</details>

### Step 622: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 623: `Harnessimp: load mob 9204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 624: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You can't tell which kind of elemental it is, maybe it's a bit o' all of them?
The elemental guardian is in excellent condition.

<<20>>
```

</details>

### Step 625: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 626: `Harnessimp: load mob 9205`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 627: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small elemental, a resident of the canyon.
A small elemental is in excellent condition.

<<20>>
```

</details>

### Step 628: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 629: `Harnessimp: load mob 9206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 630: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A medium elemental, a resident of the canyon.
A medium elemental is in excellent condition.

<<20>>
```

</details>

### Step 631: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 632: `Harnessimp: load mob 9207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 633: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A large elemental, a resident of the canyon.A large elemental is in excellent condition.

<<20>>
```

</details>

### Step 634: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 635: `Harnessimp: load mob 9208`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 636: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He looks as old as the earth itself.  He seems to know all the
secrets and knowledge of the Earth.  You can't really tell where
he begins and the rock wall ends.
The Earth Ruler is in excellent condition.

<<20>>
```

</details>

### Step 637: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 638: `Harnessimp: load mob 9209`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 639: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look at him he seems to blend in with the fire in his throne.
The Fire Ruler is in excellent condition.

<<20>>
```

</details>

### Step 640: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 641: `Harnessimp: load mob 9210`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 642: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you peer at him you seem to be looking at the sky itself.
The Air Ruler is in excellent condition.

<<20>>
```

</details>

### Step 643: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 644: `Harnessimp: load mob 9211`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 645: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you examine him there is a blinding flash of light and a deafening boom!
You rub your eyes and look and the ruler is there grinning at you.
The Lightning Ruler is in excellent condition.

<<20>>
```

</details>

### Step 646: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 647: `Harnessimp: load mob 9212`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 648: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you look at him he changes to mist, which swirls around you.  Just
as you get scared, it reforms in elemental form.
The Water Ruler is in excellent condition.

<<20>>
```

</details>

### Step 649: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 650: `Harnessimp: load mob 9214`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 651: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It trickles along the ground and gets your feet wet.
A puddle is in excellent condition.

<<20>>
```

</details>

### Step 652: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 653: `Harnessimp: load mob 9215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 654: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It smolders along the grass aimlessly.
A flame is in excellent condition.

<<20>>
```

</details>

### Step 655: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 656: `Harnessimp: load mob 9216`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 657: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks a little blue.
A small snowflake is in excellent condition.

<<20>>
```

</details>

### Step 658: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 659: `Harnessimp: load mob 9217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 660: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It seems to be a small living pebble!
A small rock is in excellent condition.

<<20>>
```

</details>

### Step 661: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 662: `Harnessimp: load mob 9218`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 663: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Zipping from place to place at the speed of light is tough work.
A small spark is in excellent condition.

<<20>>
```

</details>

### Step 664: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 665: `Harnessimp: load mob 9219`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 666: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical blob of acid is a cross between lightning and water.
A small blob of acid is in excellent condition.

<<20>>
```

</details>

### Step 667: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 668: `Harnessimp: load mob 9220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 669: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical lava beast is a cross between fire and earth.
A lava beast is in excellent condition.

<<20>>
```

</details>

### Step 670: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 671: `Harnessimp: load mob 9221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 672: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical mud monster is a cross between water and earth.
A mud monster is in excellent condition.

<<20>>
```

</details>

### Step 673: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 674: `Harnessimp: load mob 9222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 675: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical mist is a cross between water and air.
An elemental mist is in excellent condition.

<<20>>
```

</details>

### Step 676: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 677: `Harnessimp: load mob 9223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 678: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical manifestation of energy.
A particle is in excellent condition.

<<20>>
```

</details>

### Step 679: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 680: `Harnessimp: load mob 9224`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 681: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical dust cloud is a cross between air and earth.
A dust cloud is in excellent condition.

<<20>>
```

</details>

### Step 682: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 683: `Harnessimp: load mob 9225`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 684: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The magical eddie current is a manifestation of an air elemental.
An eddie is in excellent condition.

<<20>>
```

</details>

### Step 685: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 686: `Harnessimp: load mob 9226`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 687: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you look you see what seems to be a face and almost a
humanoid figure somehow trapped in the fire.
The Blue Flame is in excellent condition.

<<20>>
```

</details>

### Step 688: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 689: `Harnessimp: load mob 9227`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 690: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A humanoid figure seems to be trapped in the field of the Magneto.
The Magneto is in excellent condition.

<<20>>
```

</details>

### Step 691: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 692: `Harnessimp: load mob 9228`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 693: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A humanoid figure encased in ice but still apparently alive.
The Ice Bandit is in excellent condition.

<<20>>
```

</details>

### Step 694: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 695: `Harnessimp: load mob 9229`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 696: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A humanoid figure trapped in stone seems alive.
The Rock Monster is in excellent condition.

<<20>>
```

</details>

### Step 697: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 698: `Harnessimp: load mob 9230`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 699: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A humanoid figure is trapped in the rushing wind.
The Hurricane is in excellent condition.

<<20>>
```

</details>

### Step 700: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 701: `Harnessimp: load mob 9231`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 702: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The elemental magician has come here in search of the fabled
Stone of Surrender which can be used to render opponents senseless.
An elemental magician is in excellent condition.

<<20>>
```

</details>

### Step 703: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 704: `Harnessimp: load mob 9232`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 705: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Rainbow Cult has received special powers for their service to
the elemental forces.
A rainbow warrior is in excellent condition.

<<20>>
```

</details>

### Step 706: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 707: `Harnessimp: load mob 9233`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 708: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He seeks their aid for a powerful new spell of deception.

<wielded>            The Sword of Illusions
An illusionist is in excellent condition.

<<20>>
```

</details>

### Step 709: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 710: `Harnessimp: load mob 9234`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 711: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Rare herbs are rumored to grow only in the canyon.
An alchemist is in excellent condition.

<<20>>
```

</details>

### Step 712: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 713: `Harnessimp: load mob 9235`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 714: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's only a baby by dragon standards.
A baby rainbow dragon is in excellent condition.

<<20>>
```

</details>

### Step 715: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 716: `Harnessimp: load mob 9236`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 717: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The little bugger steals stuff and is generally obnoxious.
A little imp is in excellent condition.

<<20>>
```

</details>

### Step 718: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 719: `Harnessimp: load mob 9237`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 720: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
HUGE, need i say more?
A HUGE elemental is in excellent condition.

<<20>>
```

</details>

### Step 721: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 722: `Harnessimp: load mob 9238`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 723: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
I WOULD NOT suggest you attack me ...!
The elixir vendor is in excellent condition.

<<20>>
```

</details>

### Step 724: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 725: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1055, port 1055.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 726: `Harnessimp: rngseed 9010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 727: `Harnessimp: load mob 2001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 728: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Your typical smelly, blind flying mammal.
A bat is in excellent condition.

<<20>>
```

</details>

### Step 729: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 730: `Harnessimp: load mob 2002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 731: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He has lost his family and everything of his former life.
A templar page is in excellent condition.

<<20>>
```

</details>

### Step 732: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 733: `Harnessimp: load mob 2003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 734: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He recently discovered these catacombs and wants to see where they lead.
He just hopes he doesn't get killed in the process.  He carries only
essential exploration gear; if there IS anything down here, he
probably won't last long.
A spelunker is in excellent condition.

<<20>>
```

</details>

### Step 735: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 736: `Harnessimp: load mob 2004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 737: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Working for an evil necromancer isn't the greatest thing in the world.
They seem like little more than zombie servants themselves.
A graverobber is in excellent condition.

<<20>>
```

</details>

### Step 738: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 739: `Harnessimp: load mob 2005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 740: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
In fact it IS alive in a magical sort of sense.
Some mist is in excellent condition.

<<20>>
```

</details>

### Step 741: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 742: `Harnessimp: load mob 2006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 743: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
It is in excellent condition.

<<20>>
```

</details>

### Step 744: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 745: `Harnessimp: load mob 2007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 746: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Even though he has died in the physical sense of the word, the battle
continues for him in his charmed state.
A skeleton is in excellent condition.

<<20>>
```

</details>

### Step 747: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 748: `Harnessimp: load mob 2008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 749: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
As you peer closely he peers back at you

A templar peers closely at you.
A templar tells you, "You are an evil force trying to spread your ways!".
A templar tells you, "You must die for your sin!".
A templar is in excellent condition.

<<20>>
```

</details>

### Step 750: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 751: `Harnessimp: load mob 2009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 752: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Hard to tell much about the mysterious form even upon further inspection.
A mysterious wraith is in excellent condition.

<<20>>
```

</details>

### Step 753: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 754: `Harnessimp: load mob 2010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 755: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A templar officer tells you "Better move along evil one!"
The templar officer is in excellent condition.

<<20>>
```

</details>

### Step 756: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 757: `Harnessimp: load mob 2011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 758: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He seems to lack real interest in what he is doing.
Zombie is in excellent condition.

<<20>>
```

</details>

### Step 759: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 760: `Harnessimp: load mob 2012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 761: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Looks vaguely you-shaped.
The shadow is in excellent condition.

<<20>>
```

</details>

### Step 762: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 763: `Harnessimp: load mob 2013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 764: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A rather LARGE "bat" ...
The vampire is in excellent condition.

<<20>>
```

</details>

### Step 765: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 766: `Harnessimp: load mob 2014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 767: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Though he seems absorbed in his work, you'd bet he'd take the time out
to kill you to get a fresh corpse!
The evil necromancer is in excellent condition.

<<20>>
```

</details>

### Step 768: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 769: `Harnessimp: load mob 2015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 770: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A slight, tolerant smile comes briefly across his face.  In the blink
of an eye he seems stern again.
The grand templar is in excellent condition.

<<20>>
```

</details>

### Step 771: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 772: `Harnessimp: load mob 2016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 773: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The spray of colored light bouncing off his scales is almost blinding.
The prism dragon is in excellent condition.

<<20>>
```

</details>

### Step 774: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 775: `Harnessimp: load mob 2017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 776: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing more than the sense of darkness and evil.
The DarkenBeast is in excellent condition.

<<20>>
```

</details>

### Step 777: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 778: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 390, port 390.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 779: `Harnessimp: rngseed 9011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 780: `Harnessimp: load mob 3400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 781: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brown bones with tufts of clothing still hanging from them.  This
skeleton looks very mindless but still dangerous ...
The bony skeleton is in excellent condition.

<<20>>
```

</details>

### Step 782: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 783: `Harnessimp: load mob 3401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 784: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
His body is totally white and slowly rotting away.  Each Zombie looks
quite different from the next because they were, of course, once alive and
human.
The undead zombie is in excellent condition.

<<20>>
```

</details>

### Step 785: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 786: `Harnessimp: load mob 3402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 787: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ghoul no longer resembles the adventurer he once was.  Nonetheless
he looks like he hasn't forgot his fighting skills.
The ghoul is in excellent condition.

<<20>>
```

</details>

### Step 788: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 789: `Harnessimp: load mob 3403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 790: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wraith no longer has a material form.  He is wearing a tattered
black robe which hides all but the darkness of his face and the glimmer
in his eyes.
The wraith is in excellent condition.

<<20>>
```

</details>

### Step 791: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 792: `Harnessimp: load mob 3404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 793: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The guardian vampire looks quite EVIL.  Just by looking at him the hair on your
arms raises. He looks mighty tough to be just a minor minion.
The guardian vampire is in excellent condition.

<<20>>
```

</details>

### Step 794: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 795: `Harnessimp: load mob 3405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 796: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obviously a goodly man, you feel closer to God just by gazing upon this man.
Dressed in white, fine white hair, and a soft slightly wrinkled face ...
this man has a sacred beauty.  You see a halo around his head.
The priest is in excellent condition.

<<20>>
```

</details>

### Step 797: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 798: `Harnessimp: load mob 3406`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 799: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mi-Go, the Fungi from Yuggoth ... it is a pinkish being about five feet long;
with a crustaceous body bearing a vast pair of membranous wings and several
sets of articulate limbs, body a sort of convoluted ellipsoid, covered with
multitudes of very small antennae, where a head would ordinarily be.  These
beings sometimes walk on all their legs and sometimes on the hind pair only.
The Mi-Go is in excellent condition.

<<20>>
```

</details>

### Step 800: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 801: `Harnessimp: load mob 3407`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 802: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
... shocking and uncouth black thing with smooth, oily, skin, unpleasant horns
that curve inward toward each other, bat wings whose beating make no sound,
ugly prehensile paws, and a barbed tail that lashes disquietingly.  And worst
of all, it makes absolutely no sound or speech and smiles not at all because
it has no face, only a suggestive blackness where a face ought to be ...
The nightgaunt is in excellent condition.

<<20>>
```

</details>

### Step 803: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 804: `Harnessimp: load mob 3408`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 805: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Serving Nyarlathotep and Roch'tar, these beings are hunting for victims.
They resemble enormous ropy black serpents or worms possessing bat-like or
umbrella-like wings.  Their forms continually shift and change, twitching
and writhing, so it is hard to look at them.  They speak in great harsh
voices.  A hunting horror is HUGE, normally around 40 feet long.
The hunting horror is in excellent condition.

<<20>>
```

</details>

### Step 806: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 807: `Harnessimp: load mob 3409`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 808: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Just some unpleasant looking vine-like growths ...
Some cave weeds is in excellent condition.

<<20>>
```

</details>

### Step 809: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 810: `Harnessimp: load mob 3410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 811: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
What an ugly fiend! He is about 6'6'' and has mostly greenish skin with
bright red hair. Half his face is burnt off and he has a perpetual smile.
He is called up from his service in hell in order to aid the Undying One.
Snapper Joe is in excellent condition.

<<20>>
```

</details>

### Step 812: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 813: `Harnessimp: load mob 3411`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 814: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A large hairy monstrous beast, the only LIVE thing you have seen down here.
It stands approximately 8 feet tall and hunches over to fit in this
small room.  It has a pair of tremendous claws that it uses to rip and tear.
It has dog-like face except ... different.  Bright glowing eyes and a grimace
lead you to believe that he knew that you were coming.
The X-ist flesh eater is in excellent condition.

<<20>>
```

</details>

### Step 815: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 816: `Harnessimp: load mob 3412`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 817: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Floating above the ground here and looking a bit dead, he whispers
softly into the air:

    The forces of evil have unlocked my spirit as
    well as one other.  Free me from this misery,
    anyone that can hear. The peace of the grave
    calls me but I am blocked from its quiet.
The spirit of King Crotus is in excellent condition.

<<20>>
```

</details>

### Step 818: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 819: `Harnessimp: load mob 3413`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 820: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large brownish slug.  Got any salt?  Didn't think so ...
The rock slug is in excellent condition.

<<20>>
```

</details>

### Step 821: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 822: `Harnessimp: load mob 3414`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 823: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Quite insane, the mad etcher has been here for two decades.  His hair is
white; he babbles nonsense to himself; a layer of dust covers his out-of-date
clothing; and he seems to be working on the same portion of the wall near
the base ... oh and he seems quite blind.

He leers insanely at you and says 'heh heh what can I do for you children?
Please don't mind my wife, she is always like that ... hello dear can you
make some tea for our company?  Oh good!  Now sit right down will you?
Would you like hot or cold tea?  Yes the weather is ...'

And on he babbles ...
The mad etcher is in excellent condition.

<<20>>
```

</details>

### Step 824: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 825: `Harnessimp: load mob 3415`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 826: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You can barely make her out ... though it almost makes you vomit.
She is missing half her head.  The remaining half is smashed in horribly like
she took a nasty fall.  Her one damaged eye hangs on its own.  She smiles
insanely at you thru a broken jaw and missing teeth.  One hand of hers is
resting on the shoulder of the etcher ... her husband.
The spectral etcher's wife is in excellent condition.

<<20>>
```

</details>

### Step 827: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 828: `Harnessimp: load mob 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 829: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
YUK! It's ugly, disgusting ... it smells ... it also moves a bit!
The half-decomposed body is in excellent condition.

<<20>>
```

</details>

### Step 830: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 831: `Harnessimp: rngstat`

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

### Step 832: `Harnessimp: rngseed 9012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 833: `Harnessimp: load mob 6600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 834: `Harnessimp: look youth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is a young but not totally harmless creature.
The dwarven youth is in excellent condition.

<<20>>
```

</details>

### Step 835: `Harnessimp: purge youth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 836: `Harnessimp: load mob 6601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 837: `Harnessimp: look teddy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is a tiny little bear with a heart on his chest.
A teddy bear is in excellent condition.

<<20>>
```

</details>

### Step 838: `Harnessimp: purge teddy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 839: `Harnessimp: load mob 6602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 840: `Harnessimp: look doll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small little cute rag doll.
A raggedy anne doll is in excellent condition.

<<20>>
```

</details>

### Step 841: `Harnessimp: purge doll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 842: `Harnessimp: load mob 6603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 843: `Harnessimp: look soldier`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The toy is looking for target practice.
A toy soldier is in excellent condition.

<<20>>
```

</details>

### Step 844: `Harnessimp: purge soldier`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 845: `Harnessimp: load mob 6604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 846: `Harnessimp: look bear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is obviously a reject from the factory.
He snarls and growls at you.
The ugly bear is in excellent condition.

<<20>>
```

</details>

### Step 847: `Harnessimp: purge bear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 848: `Harnessimp: load mob 6605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 849: `Harnessimp: look doll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This doll has been hugged and played with until there is almost nothing left.
An old doll is in excellent condition.

<<20>>
```

</details>

### Step 850: `Harnessimp: purge doll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 851: `Harnessimp: load mob 6606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 852: `Harnessimp: look nanny`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see an old dwarven lady who has been hunched over with age.  However, it
appears that there is still some fight left in her.
The nanny is in excellent condition.

<<20>>
```

</details>

### Step 853: `Harnessimp: purge nanny`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 854: `Harnessimp: load mob 6607`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 855: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a big mean bully who is tired of being lost in this maze.
You suddenly think that you had better flee.
The armed guard is in excellent condition.

<<20>>
```

</details>

### Step 856: `Harnessimp: purge guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 857: `Harnessimp: load mob 6608`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 858: `Harnessimp: look brat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a little tyke who has always gotten what he wanted.  You have the
biggest urge to put him out of his misery.
The spoiled brat is in excellent condition.

<<20>>
```

</details>

### Step 859: `Harnessimp: purge brat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 860: `Harnessimp: rngstat`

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

### Step 861: `Harnessimp: rngseed 9013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 862: `Harnessimp: load mob 2200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 863: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This small dragon hisses at you as you enter the room.  Although it is only a
few feet long, its sharp teeth make you think twice about petting it.
The dragon hatchling is in excellent condition.

<<20>>
```

</details>

### Step 864: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 865: `Harnessimp: load mob 2201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 866: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This horrible creature is a bizarre cross between a man and a dragon.  He
has black scales and a seven foot wingspan.  He scowls at you and hefts his
spear as you enter the room.
The Draconian is in excellent condition.

<<20>>
```

</details>

### Step 867: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 868: `Harnessimp: load mob 2202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 869: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He doesn't look happy to see you.
The dragon master is in excellent condition.

<<20>>
```

</details>

### Step 870: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 871: `Harnessimp: load mob 2203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 872: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A powerful looking mage is standing in this room studying his spells.  You are
surprised at the fact that he is human, and realize that he must be very
powerful to have been accepted by the creatures which live here.
A powerful mage is in excellent condition.

<<20>>
```

</details>

### Step 873: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 874: `Harnessimp: load mob 2204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 875: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Draconian stands here, dressed in simple robes.  Around his neck you
notice a golden medallion in the shape of a five headed dragon.
The holy Draconian is in excellent condition.

<<20>>
```

</details>

### Step 876: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 877: `Harnessimp: load mob 2205`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 878: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The king of the draconians sits here on a golden throne.  He looks as
though he could crush your head with a single blow.  Yet you sense that he
is controlled by a greater power.
The Draconian King is in excellent condition.

<<20>>
```

</details>

### Step 879: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 880: `Harnessimp: load mob 2206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 881: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is a concubine of the king.  She is lounging here, wearing nothing at
all.  You find yourself strangely repulsed as she draws a knife and
prepares to defend herself.
A concubine is in excellent condition.

<<20>>
```

</details>

### Step 882: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 883: `Harnessimp: load mob 2207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 884: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This creature has devoted its life to defending the king.  Your intrusion has
not pleased it.
A bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 885: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 886: `Harnessimp: load mob 2220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 887: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see before you the master of this Tower, Tiamat.  She frowns at you as she
prepares to make you pay for your insolence ... with your lives!
Tiamat is in excellent condition.

<<20>>
```

</details>

### Step 888: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 889: `Harnessimp: load mob 2221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 890: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge red dragon dominates the chamber.  As you turn to flee, he grins at
you and invites you to stay ... forever!
The Great Red Dragon is in excellent condition.

<<20>>
```

</details>

### Step 891: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 892: `Harnessimp: load mob 2222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 893: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge black wyrm laughs at your puny weapons.  You realize that he is not
going to roll over and die for you.
The Great Black Dragon is in excellent condition.

<<20>>
```

</details>

### Step 894: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 895: `Harnessimp: load mob 2223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 896: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This dragon towers over you.  Recalling your previous experiences with white
dragons, you are not afraid.  She smiles at you and says 'I think you will find
me a greater challenge than my offspring.'
The Great White Dragon is in excellent condition.

<<20>>
```

</details>

### Step 897: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 898: `Harnessimp: load mob 2225`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 899: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This huge beast appears to be the most directly related to the draconians.
She looks at you with sorrow in her eyes and says 'You have slaughtered my
children.  Prepare to die.'
The Ancient Green Dragon is in excellent condition.

<<20>>
```

</details>

### Step 900: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 901: `Harnessimp: load mob 2226`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 902: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A hydra is here, guarding the entrance to a sealed vault.  You have the feeling
it isn't happy to see you.
A large hydra is in excellent condition.

<<20>>
```

</details>

### Step 903: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 904: `Harnessimp: load mob 2227`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 905: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks like he's under a lot of stress.  He would probably like it if you
left him alone.
A human slave is in excellent condition.

<<20>>
```

</details>

### Step 906: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 907: `Harnessimp: load mob 2240`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 908: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This used to be one of the warriors of this tribe.  He was denied his final
rest, however, and now guards this corridor tirelessly as a zombie.
A Draconian zombie is in excellent condition.

<<20>>
```

</details>

### Step 909: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 910: `Harnessimp: load mob 2241`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 911: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This small dragon looks like he's up to no good.
The phase dragon is in excellent condition.

<<20>>
```

</details>

### Step 912: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 913: `Harnessimp: load mob 2242`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 914: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This dragon man looks VERY foolish, dressed in a green and blue striped
suit.  As you enter the room, he points at you and laughs.
The draconian fool is in excellent condition.

<<20>>
```

</details>

### Step 915: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 916: `Harnessimp: load mob 2243`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 917: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This draconian looks VERY busy as she orders her slaves around.  You think
it might be a good idea to leave her alone.
The Draconian Queen is in excellent condition.

<<20>>
```

</details>

### Step 918: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 919: `Harnessimp: rngstat`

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

### Step 920: `Harnessimp: rngseed 9014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 921: `Harnessimp: load mob 8600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 922: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Her job is to set the level for this equipment.
The keeper is in excellent condition.

<<20>>
```

</details>

### Step 923: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 924: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13, port 13.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 925: `Harnessimp: rngseed 9015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 926: `Harnessimp: load mob 5100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 927: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The defenseless goblin begs for mercy.
The goblin slave is in excellent condition.

<<20>>
```

</details>

### Step 928: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 929: `Harnessimp: load mob 5101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 930: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
I doubt he is the type to give directions.
The drow commoner is in excellent condition.

<<20>>
```

</details>

### Step 931: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 932: `Harnessimp: load mob 5102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 933: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks pissed off!
The drow warrior noble is in excellent condition.

<<20>>
```

</details>

### Step 934: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 935: `Harnessimp: load mob 5103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 936: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mage prepares to cast a spell ... at you!!
The drow mage noble is in excellent condition.

<<20>>
```

</details>

### Step 937: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 938: `Harnessimp: load mob 5104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 939: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
I wouldn't want go get on her bad side!
The drow priestess is in excellent condition.

<<20>>
```

</details>

### Step 940: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 941: `Harnessimp: load mob 5105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 942: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The drow master is ALWAYS ready for a fight.
The drow master is in excellent condition.

<<20>>
```

</details>

### Step 943: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 944: `Harnessimp: load mob 5106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 945: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He definitely knows his way around in combat.
The weapons master is in excellent condition.

<<20>>
```

</details>

### Step 946: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 947: `Harnessimp: load mob 5107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 948: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She looks really pissed off!
The matron mother is in excellent condition.

<<20>>
```

</details>

### Step 949: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 950: `Harnessimp: load mob 5108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 951: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She looks like she is about to rip your head off and eat it.
The matron mother is in excellent condition.

<<20>>
```

</details>

### Step 952: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 953: `Harnessimp: load mob 5109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 954: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The yochlol is not in a good mood.
The yochlol is in excellent condition.

<<20>>
```

</details>

### Step 955: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 956: `Harnessimp: load mob 5110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 957: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The drow guard blends so well with his environment, you barely see his form.
The drow guard is in excellent condition.

<<20>>
```

</details>

### Step 958: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 959: `Harnessimp: load mob 5111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 960: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The drow scout blends so well with her environment, you barely see her form.
The drow scout is in excellent condition.

<<20>>
```

</details>

### Step 961: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 962: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 459, port 459.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 963: `Harnessimp: rngseed 9016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 964: `Harnessimp: load mob 5200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 965: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It has a large central eye that projects an anti-magic ray and ten
eyestalks atop the round body which can do anything from charm you
to disintegrate you.  Beholders are not known for their personality.
The mighty beholder is in excellent condition.

<<20>>
```

</details>

### Step 966: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 967: `Harnessimp: load mob 5201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 968: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

<<20>>
```

</details>

### Step 969: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 970: `Harnessimp: load mob 5202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 971: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A strong, wooden chest bound with iron straps and a heavy pad-lock on the
front.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 972: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 973: `Harnessimp: load mob 5203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 974: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 975: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 976: `Harnessimp: load mob 5204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 977: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 978: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 979: `Harnessimp: load mob 5205`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 980: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 981: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 982: `Harnessimp: load mob 5206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 983: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 984: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 985: `Harnessimp: load mob 5207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 986: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A cute little lizard, that is, if you like reptiles!
The horned lizard is in excellent condition.

<<20>>
```

</details>

### Step 987: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 988: `Harnessimp: load mob 5208`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 989: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature. He stands here still guarding the city.
The stone golem is in excellent condition.

<<20>>
```

</details>

### Step 990: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 991: `Harnessimp: rngstat`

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

### Step 992: `Harnessimp: rngseed 9017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 993: `Harnessimp: load mob 6500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 994: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The guard looks very tough and mean.
The dwarven guard is in excellent condition.

<<20>>
```

</details>

### Step 995: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 996: `Harnessimp: load mob 6501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 997: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is very dirty, and looks extremely over-worked.
The dwarven worker is in excellent condition.

<<20>>
```

</details>

### Step 998: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 999: `Harnessimp: load mob 6502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1000: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A black, almost transparent wraith.
The wraith is in excellent condition.

<<20>>
```

</details>

### Step 1001: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1002: `Harnessimp: load mob 6503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1003: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The storekeeper is very rotund, but looks like a sharp guy.
The storekeeper is in excellent condition.

<<20>>
```

</details>

### Step 1004: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1005: `Harnessimp: load mob 6504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1006: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Granite Head is covered with flour and grains.
The baker is in excellent condition.

<<20>>
```

</details>

### Step 1007: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1008: `Harnessimp: load mob 6505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1009: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This scaly creature looks like it is well adapted to it's underground
habitat.  He looks very powerful.
The giant lizard is in excellent condition.

<<20>>
```

</details>

### Step 1010: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1011: `Harnessimp: load mob 6506`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1012: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The giant is about 8 feet tall, with arms of steel, and looks very strong.
The giant is in excellent condition.

<<20>>
```

</details>

### Step 1013: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1014: `Harnessimp: load mob 6507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1015: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mineworker is very tired, and very dirty, and he has bulging muscles.
The dwarven miner is in excellent condition.

<<20>>
```

</details>

### Step 1016: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1017: `Harnessimp: load mob 6508`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1018: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mine leader is very big and very strong.
The dwarven mine leader is in excellent condition.

<<20>>
```

</details>

### Step 1019: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1020: `Harnessimp: load mob 6509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1021: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is a very skilled surgeon, with hands of steel.
The dwarven doctor is in excellent condition.

<<20>>
```

</details>

### Step 1022: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1023: `Harnessimp: load mob 6510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1024: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The dwarven peon is in excellent condition.

<<20>>
```

</details>

### Step 1025: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1026: `Harnessimp: load mob 6511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1027: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The dwarf is in excellent condition.

<<20>>
```

</details>

### Step 1028: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1029: `Harnessimp: load mob 6512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1030: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The unwanted son is in excellent condition.

<<20>>
```

</details>

### Step 1031: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1032: `Harnessimp: load mob 6513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1033: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
The unwanted daughter is in excellent condition.

<<20>>
```

</details>

### Step 1034: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1035: `Harnessimp: load mob 6514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1036: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The barracks guard is in excellent condition.

<<20>>
```

</details>

### Step 1037: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1038: `Harnessimp: load mob 6515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1039: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The man in waiting is in excellent condition.

<<20>>
```

</details>

### Step 1040: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1041: `Harnessimp: load mob 6516`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1042: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks VERY tough.
The mazekeeper is in excellent condition.

<<20>>
```

</details>

### Step 1043: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1044: `Harnessimp: load mob 6517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1045: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The giant snake is in excellent condition.

<<20>>
```

</details>

### Step 1046: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1047: `Harnessimp: rngstat`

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

### Step 1048: `Harnessimp: rngseed 9018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1049: `Harnessimp: load mob 9101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1050: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The harpy looks at you with blood in her eyes.  Her entire body is
caked in filth and grime and she stinks to high heaven.  Her razor-
sharp talons flex as she considers you for her dinner.
The screaming, filthy harpy is in excellent condition.

<<20>>
```

</details>

### Step 1051: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1052: `Harnessimp: load mob 9102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1053: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The harpy leader looks at you and grins menacingly.  She stretches
her wings and you see insects crawling around them.  Her hair is
matted and greasy and you are sickened by the stench that pervades
her presence.
The screaming harpy leader is in excellent condition.

<<20>>
```

</details>

### Step 1054: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1055: `Harnessimp: load mob 9103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1056: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The air elemental is hard to see.  You know that it is there
because objects behind it seem to waver and are slightly blurred.
The ghostly air elemental is in excellent condition.

<<20>>
```

</details>

### Step 1057: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1058: `Harnessimp: load mob 9104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1059: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The efreeti towers menacingly over you.  It is dressed in the
finest ghostly silks and a headdress with an elaborate brooch.
The mysterious efreeti is in excellent condition.

<<20>>
```

</details>

### Step 1060: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1061: `Harnessimp: load mob 9105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1062: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This bird has a wingspan that stretches several spear-lengths.  It
moves surprisingly fast for something of its size.The gigantic roc is in excellent condition.

<<20>>
```

</details>

### Step 1063: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1064: `Harnessimp: load mob 9106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1065: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This bird has a wingspan that stretches several spear-lengths.  It
moves surprisingly fast for something of its size.
The gigantic roc is in excellent condition.

<<20>>
```

</details>

### Step 1066: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1067: `Harnessimp: load mob 9107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1068: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The witch has jet black hair and sickly green skin.  She is covered
with warts and boils.  Her nails are long and sharp and look like
they would be quite painful.  Her eyes pierce your very soul.
The ugly, wicked witch is in excellent condition.

<<20>>
```

</details>

### Step 1069: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1070: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 268, port 268.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1071: `Harnessimp: rngseed 9019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1072: `Harnessimp: load mob 5000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1073: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
some rest.
The dervish is in excellent condition.

<<20>>
```

</details>

### Step 1074: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1075: `Harnessimp: load mob 5001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1076: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
LOTS of rest.
The dervish is in excellent condition.

<<20>>
```

</details>

### Step 1077: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1078: `Harnessimp: load mob 5002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1079: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This relatively harmless snake has bright alternating bands of red, yellow
and black.
The coral snake is in excellent condition.

<<20>>
```

</details>

### Step 1080: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1081: `Harnessimp: load mob 5003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1082: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The little tail is mighty dangerous for such a small creature.
The small scorpion is in excellent condition.

<<20>>
```

</details>

### Step 1083: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1084: `Harnessimp: load mob 5004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1085: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's big, mean, and purple. Watch out!
The giant, purple sand worm is in excellent condition.

<<20>>
```

</details>

### Step 1086: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1087: `Harnessimp: load mob 5005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1088: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
The brass dragon is in excellent condition.

<<20>>
```

</details>

### Step 1089: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1090: `Harnessimp: load mob 5006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1091: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is clad in silk robes lined with gold thread. At his side
is a large, engraved cutlass. He has an especially haughty air
about him.
The nomad leader is in excellent condition.

<<20>>
```

</details>

### Step 1092: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1093: `Harnessimp: load mob 5007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1094: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the nomad leader's second in command. His clothes are richly
woven of silk and gold thread. A nasty cutlass hangs at his side.
The nomad commander is in excellent condition.

<<20>>
```

</details>

### Step 1095: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1096: `Harnessimp: load mob 5008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1097: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The nomad warrior is in excellent condition.

<<20>>
```

</details>

### Step 1098: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1099: `Harnessimp: load mob 5009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1100: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
The slave is in excellent condition.

<<20>>
```

</details>

### Step 1101: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1102: `Harnessimp: load mob 5010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1103: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dracolich is now only bone with pieces of flesh hanging from it.
Obviously it no longer fears death.
The dracolich is in excellent condition.

<<20>>
```

</details>

### Step 1104: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1105: `Harnessimp: load mob 5011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1106: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This half-spider, half-drow creature is a formidable opponent.
The drider is in excellent condition.

<<20>>
```

</details>

### Step 1107: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1108: `Harnessimp: load mob 5012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1109: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The duergar could crush your head as easily as it does those rocks.
The dark dwarf is in excellent condition.

<<20>>
```

</details>

### Step 1110: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1111: `Harnessimp: load mob 5013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1112: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The myconoid looks something like a giant mushroom (and probably
has the same effect).
The myconoid is in excellent condition.

<<20>>
```

</details>

### Step 1113: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1114: `Harnessimp: load mob 5014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1115: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The shaman shoots spores into the air.
The myconoid shaman is in excellent condition.

<<20>>
```

</details>

### Step 1116: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1117: `Harnessimp: load mob 5015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1118: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The dustdigger is in excellent condition.

<<20>>
```

</details>

### Step 1119: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1120: `Harnessimp: load mob 5017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1121: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Don't mess with this animal.
The rabid camel is in excellent condition.

<<20>>
```

</details>

### Step 1122: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1123: `Harnessimp: rngstat`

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

### Step 1124: `Harnessimp: rngseed 9020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1125: `Harnessimp: load mob 9301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1126: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You will become him if you are not careful.
A poor mudder is in excellent condition.

<<20>>
```

</details>

### Step 1127: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1128: `Harnessimp: load mob 9302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1129: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You can't tell what the star looks like, she is too bright!
A beautiful star is in excellent condition.

<<20>>
```

</details>

### Step 1130: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1131: `Harnessimp: load mob 9303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1132: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It hasn't got a definite shape, it is just a cloud of mist.
A young nebula is in excellent condition.

<<20>>
```

</details>

### Step 1133: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1134: `Harnessimp: load mob 9304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1135: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see the offspring of Halley's comet, here just to wipe everything out.
A speedy comet is in excellent condition.

<<20>>
```

</details>

### Step 1136: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1137: `Harnessimp: load mob 9305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1138: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You notice the giant is not as tough as his name sounds ...
Still he can be very powerful.
A red supergiant is in excellent condition.

<<20>>
```

</details>

### Step 1139: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1140: `Harnessimp: load mob 9306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1141: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Like the red giant, he is also appointed to stand guard for the galaxy.
But somehow he manages to escape.  Though tiny, it can take a lot of hits!
A white dwarf is in excellent condition.

<<20>>
```

</details>

### Step 1142: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1143: `Harnessimp: load mob 9307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1144: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You can only make out its shape from the darkness.  He was cursed to stay in
here and his face may never be seen by anyone again.
A horsehead nebula is in excellent condition.

<<20>>
```

</details>

### Step 1145: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1146: `Harnessimp: load mob 9308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1147: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She was once a princess of beauty.  However, her beauty has led to a Goddess's
jealousy and she has to suffer here endlessly until Perseus comes.
Poor Andromeda is in excellent condition.

<<20>>
```

</details>

### Step 1148: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1149: `Harnessimp: load mob 9309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1150: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He has been put to do the Ten Labours -- ten impossible tasks, by Hera, the
queen goddess, who disliked him.  But he finished them all and at the end was
granted immortality. He is a very brave and strong fighter.
The mighty Hercules is in excellent condition.

<<20>>
```

</details>

### Step 1151: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1152: `Harnessimp: load mob 9310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1153: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is the legendary horse with wings on its back.
The wild Pegasus is in excellent condition.

<<20>>
```

</details>

### Step 1154: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1155: `Harnessimp: load mob 9311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1156: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He is the legendary hunter who almost defeated Taurus the bull, but got
killed by Scorpio.  The gods put them both up as constellations but one
appears on one side of the sky and the other the other side so they will
never meet.
Orion the hunter is in excellent condition.

<<20>>
```

</details>

### Step 1157: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1158: `Harnessimp: load mob 9312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1159: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These are the seven sisters of the Myths, and as for why they are here, no
one knows; even the Gods themselves have forgotten.
The Pleiades is in excellent condition.

<<20>>
```

</details>

### Step 1160: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1161: `Harnessimp: load mob 9313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1162: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This evil-looking head is even larger than a giant.  He is the last guardian
before entering the inner galaxy.  His neck is flexing in a random fashion so
hitting the head is certainly not easy.
The Head of Draco is in excellent condition.

<<20>>
```

</details>

### Step 1163: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1164: `Harnessimp: load mob 9314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1165: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a tiny creature which looks like a dragon except that its body
resembles a snake.  Gosh, is this a draco, you wonder, is this the thing
we are on now?
A baby draco is in excellent condition.

<<20>>
```

</details>

### Step 1166: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1167: `Harnessimp: load mob 9315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1168: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a white goat here, the first guardian of the Zodiac,
also the ruler of Spring. He looks as if he is expecting you.
Aries is in excellent condition.

<<20>>
```

</details>

### Step 1169: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1170: `Harnessimp: load mob 9316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1171: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a wild-looking bull with a bad temper.  He is well-built and looks like
he can fight well ... indeed he has fought with Orion before and survived.
Taurus is in excellent condition.

<<20>>
```

</details>

### Step 1172: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1173: `Harnessimp: load mob 9317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1174: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As soon as you see him you know that he is the most perfect man you have seen.
You can't find any imperfections on him.
Gemini is in excellent condition.

<<20>>
```

</details>

### Step 1175: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1176: `Harnessimp: load mob 9318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1177: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As soon as you see him you see the most imperfect man you have ever seen.
How can there be such a contrast?  You wonder ...
Gemini is in excellent condition.

<<20>>
```

</details>

### Step 1178: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1179: `Harnessimp: load mob 9319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1180: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a gigantic crab (YES, it is bigger than you!) with a crushed shell.
Legend is that he was crushed by Hercules when he was sent by Hera to kill him.
So Hera made Cancer a constellation for his work.
Cancer is in excellent condition.

<<20>>
```

</details>

### Step 1181: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1182: `Harnessimp: load mob 9320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1183: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
His metallic skin means that he could be the one which was killed by Hercules
during his first Labour.  His skin is so weapon-proof that Hercules had to use
his bare hands to tear the lion into two from its mouth!
Leo is in excellent condition.

<<20>>
```

</details>

### Step 1184: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1185: `Harnessimp: load mob 9321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1186: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
From what you have seen, you now realize that legends are legends, and Virgo
may not be the maid of chastity and purity at all!  But still she looks
gorgeous and is waiting for your first move, whatever it is ...
Virgo is in excellent condition.

<<20>>
```

</details>

### Step 1187: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1188: `Harnessimp: load mob 9322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1189: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He is a wise old man and can see people's thoughts through their eyes....
Now all he can see from you is greed and bloodshed.
Libra is in excellent condition.

<<20>>
```

</details>

### Step 1190: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1191: `Harnessimp: load mob 9323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1192: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ever since he killed Orion in the myths, he has been punished by having
Sagittarius' arrow aimed at his heart forever.
Scorpio is in excellent condition.

<<20>>
```

</details>

### Step 1193: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1194: `Harnessimp: load mob 9324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1195: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is a centaur and a well trained archer. No one can escape his arrows.
Sagittarius is in excellent condition.

<<20>>
```

</details>

### Step 1196: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1197: `Harnessimp: load mob 9325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1198: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a mean-looking ram here.  He used to be a fierce fighter in the ancient
war but now the gods have decided to put him here, to live out the rest of his
days in peace.
Capricorn is in excellent condition.

<<20>>
```

</details>

### Step 1199: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1200: `Harnessimp: load mob 9326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1201: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The pretty Water Bearer is smiling at you, you think you'd better give her a
hand with holding the vessel.
Aquarius is in excellent condition.

<<20>>
```

</details>

### Step 1202: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1203: `Harnessimp: load mob 9327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1204: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She has been forced to serve her husband, who had been cursed to turn into a
fish and she deserves your pity.
Pisces the mermaid is in excellent condition.

<<20>>
```

</details>

### Step 1205: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1206: `Harnessimp: load mob 9328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1207: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He was once a very handsome man but now has turned into an ugly big fish.
So he becomes jealous of any living thing which is more handsome than him.
Pisces the fish is in excellent condition.

<<20>>
```

</details>

### Step 1208: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1209: `Harnessimp: load mob 9329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1210: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Huge Bear which resides in the northern skies is here.
You think you'd better turn back.  At least you have got a chance of survival.
Ursa Major the bear is in excellent condition.

<<20>>
```

</details>

### Step 1211: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1212: `Harnessimp: load mob 9330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1213: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She is the Queen of Dignity; facing her you feel all your dignity has gone.
Cassiopeia the Queen is in excellent condition.

<<20>>
```

</details>

### Step 1214: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1215: `Harnessimp: load mob 9331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1216: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He is the King of Might as well as of the Universe. You suddenly feel very
weak and useless in front of him.
Cepheus the King is in excellent condition.

<<20>>
```

</details>

### Step 1217: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1218: `Harnessimp: load mob 9332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1219: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He is the Master of the Universe, (NOT He-Man!), the most powerful!
Even the King and the Queen obey him.  As you look at him you notice he is
actually a STAR, with dazzling bright light ... maybe you shouldn't have come
here at all?
Polaris, the polar star is in excellent condition.

<<20>>
```

</details>

### Step 1220: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1221: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1359, port 1359.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1222: `Harnessimp: rngseed 9021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1223: `Harnessimp: load mob 1500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1224: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The little tyke looks so innocent playing with his boomerang that you
just want to pick him up and hug him.
A gnome child is in excellent condition.

<<20>>
```

</details>

### Step 1225: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1226: `Harnessimp: load mob 1501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1227: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The woman is short and gnarled, but acts like a woman several times her beauty.
She's starting to look pretty attractive to you ...
A gnome woman is in excellent condition.

<<20>>
```

</details>

### Step 1228: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1229: `Harnessimp: load mob 1502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1230: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a prime example of a gnome.  He looks short and weak, but at the
same time an intelligent creature who could outsmart you.
A gnome man is in excellent condition.

<<20>>
```

</details>

### Step 1231: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1232: `Harnessimp: load mob 1503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1233: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a gnome who is lost deep into some invention that he is about
to make.  His hair is white, but he looks fairly strong.
A gnome scientist is in excellent condition.

<<20>>
```

</details>

### Step 1234: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1235: `Harnessimp: load mob 1504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1236: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a well trained gnome.  He might not have a lot of strength but
he makes up for it with his weapons skill.
A gnome guard is in excellent condition.

<<20>>
```

</details>

### Step 1237: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1238: `Harnessimp: load mob 1505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1239: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Chief looks like he could whap you hard.  He looks not only powerful
but wise and resourceful.  You better not mess with him.
The chief gnome is in excellent condition.

<<20>>
```

</details>

### Step 1240: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1241: `Harnessimp: load mob 1507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1242: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The small troll is a short and stocky beast with a human-like face
but with the eyes and fangs of a wild beast.
A small troll is in excellent condition.

<<20>>
```

</details>

### Step 1243: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1244: `Harnessimp: load mob 1508`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1245: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Mouse is a cute little creature.
A field mouse is in excellent condition.

<<20>>
```

</details>

### Step 1246: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1247: `Harnessimp: load mob 1509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1248: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rat is a little evil creature that deserves death.
A rat is in excellent condition.

<<20>>
```

</details>

### Step 1249: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1250: `Harnessimp: load mob 1510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1251: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You have the urge to kill this vile creature.
A large rat is in excellent condition.

<<20>>
```

</details>

### Step 1252: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1253: `Harnessimp: load mob 1511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1254: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This rat has grown up to be the size of an average dog.
A giant rat is in excellent condition.

<<20>>
```

</details>

### Step 1255: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1256: `Harnessimp: load mob 1512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1257: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see before you a huge mass of living flesh.  You cringe in fear as
he lifts his powerful arm to bludgeon you.
The troll is in excellent condition.

<<20>>
```

</details>

### Step 1258: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1259: `Harnessimp: load mob 1513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1260: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The bat is a grotesque little creature with large wings and fangs.
A black bat is in excellent condition.

<<20>>
```

</details>

### Step 1261: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1262: `Harnessimp: load mob 1514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1263: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a creature which has passed away long ago.  His body has been
pulled out of its resting place by some evil force.
The zombie gnome is in excellent condition.

<<20>>
```

</details>

### Step 1264: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1265: `Harnessimp: load mob 1515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1266: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a huge flame which resembles the shape of a bat.  The creature
hangs from the ceiling and bites at you.
The fire bat is in excellent condition.

<<20>>
```

</details>

### Step 1267: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1268: `Harnessimp: load mob 1516`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1269: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is an extra large, extra ugly goblin like creature.  He grins evilly
as he attempts to brain you.
The hobgoblin guard is in excellent condition.

<<20>>
```

</details>

### Step 1270: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1271: `Harnessimp: load mob 1517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1272: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is just a low life hobgoblin, who couldn't make it to the ranks
of the elite guards.  He looks pissed.
The hobgoblin soldier is in excellent condition.

<<20>>
```

</details>

### Step 1273: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1274: `Harnessimp: load mob 1518`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1275: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is one of the elite hobgoblin guards.  He stands tall for his short
stature.  He grins a toothy grin as he prepares to attack.
The hobgoblin bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 1276: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1277: `Harnessimp: load mob 1519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1278: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The king is a silly looking hobgoblin whose muscles bulge out of his robes,
destroying the sophisticated effect he was trying to create.
The king of the hobgoblins is in excellent condition.

<<20>>
```

</details>

### Step 1279: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1280: `Harnessimp: load mob 1520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1281: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The miner is totally covered in dust.
A hobgoblin miner is in excellent condition.

<<20>>
```

</details>

### Step 1282: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1283: `Harnessimp: load mob 1521`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1284: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hobgoblin treasurer is an old goblin with glasses.  It appears that he
can only see a couple feet in front of him.
The treasurer is in excellent condition.

<<20>>
```

</details>

### Step 1285: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1286: `Harnessimp: load mob 1522`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1287: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The prisoner is just barely alive.
A gnome prisoner is in excellent condition.

<<20>>
```

</details>

### Step 1288: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1289: `Harnessimp: load mob 1523`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1290: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The prisoner is just barely alive.
A human prisoner is in excellent condition.

<<20>>
```

</details>

### Step 1291: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1292: `Harnessimp: load mob 1524`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1293: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hermit crab is about 5 feet high and looks mad that you had the nerve
to wake it up.
A hermit is in excellent condition.

<<20>>
```

</details>

### Step 1294: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1295: `Harnessimp: load mob 1526`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1296: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cook is a dirty and fat hobgoblin.  He burps as he stirs up something
in a pot.
The cook is in excellent condition.

<<20>>
```

</details>

### Step 1297: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1298: `Harnessimp: rngstat`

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

### Step 1299: `Harnessimp: rngseed 9022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1300: `Harnessimp: load mob 3600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1301: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a tall but bulky man in his late fifties.  His features are worn with
decades of hard work and his somewhat crouched expression is one of deep
sorrow and depression.  He is haunted by a memory of a lost paradise.
Henry the Gardener is in excellent condition.

<<20>>
```

</details>

### Step 1302: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1303: `Harnessimp: load mob 3601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1304: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maggots crawl all over its decaying body.
The rotting zombie is in excellent condition.

<<20>>
```

</details>

### Step 1305: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1306: `Harnessimp: load mob 3602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1307: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a walking corpse with long fangs and long, sharp nails that most of
resemble claws.  Its eyes are a dark yellow colour and glare hungrily at you.
The ghastly ghoul is in excellent condition.

<<20>>
```

</details>

### Step 1308: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1309: `Harnessimp: load mob 3603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1310: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dusty bones are almost brown.  It must have been buried for a very long
time.
A dusty skeleton is in excellent condition.

<<20>>
```

</details>

### Step 1311: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1312: `Harnessimp: load mob 3604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1313: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dusty bones are almost brown.  It must have been buried for a very long
time.
A dusty skeleton is in excellent condition.

<<20>>
```

</details>

### Step 1314: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1315: `Harnessimp: load mob 3605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1316: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maggots crawl all over its decaying body.
The rotting zombie is in excellent condition.

<<20>>
```

</details>

### Step 1317: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 81, port 81.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1319: `Harnessimp: rngseed 9023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1320: `Harnessimp: load mob 8900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1321: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a very old man, dressed in an old robe; but from the glint in his
clear blue eyes you can see that He is aware of the world, and wise to its
traps and pitfalls.
The Hierophant is in excellent condition.

<<20>>
```

</details>

### Step 1322: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1323: `Harnessimp: load mob 8901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1324: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is a very old woman, dressed in an old gown; but from the glint in her
clear blue eyes you can see that She is aware of the world, and wise to its
traps and pitfalls.
The Hierophant is in excellent condition.

<<20>>
```

</details>

### Step 1325: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1326: `Harnessimp: load mob 8902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1327: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks ageless, as do all druids.  His grey beard contrasts strongly with
his lack of wrinkles.
An elder druid is in excellent condition.

<<20>>
```

</details>

### Step 1328: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1329: `Harnessimp: load mob 8903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1330: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She looks ageless, as do all druids.  She smiles a beautiful smile at you.
An elder druidess is in excellent condition.

<<20>>
```

</details>

### Step 1331: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1332: `Harnessimp: load mob 8904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1333: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This peaceful creature looks at you with big dark eyes.  Her nose twitches as
she sniffs at you, but she goes back to chewing some grass.
A doe is in excellent condition.

<<20>>
```

</details>

### Step 1334: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1335: `Harnessimp: load mob 8905`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1336: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The deer looks angered at your intrusion.  He butts his head against you,
albeit ineffectively.
A deer is in excellent condition.

<<20>>
```

</details>

### Step 1337: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1338: `Harnessimp: load mob 8906`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1339: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He eyes you with contained anger.  You'd better leave him alone!
A stag is in excellent condition.

<<20>>
```

</details>

### Step 1340: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1341: `Harnessimp: load mob 8907`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1342: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This bunny looks so adorable, you wished you had one just like this!
A small bunny is in excellent condition.

<<20>>
```

</details>

### Step 1343: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1344: `Harnessimp: load mob 8908`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1345: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Upon careful inspection, you are sure it is NOT a cobra!
A harmless snake is in excellent condition.

<<20>>
```

</details>

### Step 1346: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1347: `Harnessimp: load mob 8909`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1348: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He doesn't like you bothering him, but is too polite to ask you to leave.
A druid is in excellent condition.

<<20>>
```

</details>

### Step 1349: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1350: `Harnessimp: load mob 8910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1351: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She wonders why you are staring at her, and how you got in here.
A druidess is in excellent condition.

<<20>>
```

</details>

### Step 1352: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1353: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 308, port 308.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1354: `Harnessimp: rngseed 9025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1355: `Harnessimp: load mob 1300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1356: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It seems to be made of nothing more than darkness ...
A shadow guardian is in excellent condition.

<<20>>
```

</details>

### Step 1357: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1358: `Harnessimp: load mob 1301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1359: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks haggard and sickly; no doubt he's been lost here for quite some time.
A lost adventurer is in excellent condition.

<<20>>
```

</details>

### Step 1360: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1361: `Harnessimp: load mob 1302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1362: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Edgar says 'pardon me, can you tell me where to buy cups?'

You see before you, one of Midgaard's finest fighting elite, the mighty
bunny slayer himself, Edgar the Horrible!
Edgar is in excellent condition.

<<20>>
```

</details>

### Step 1363: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1364: `Harnessimp: load mob 1303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1365: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks quite strong.
The golem is in excellent condition.

<<20>>
```

</details>

### Step 1366: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1367: `Harnessimp: load mob 1304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1368: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He seems to be contemplating life, love and the mysteries of the universe.
Then again, he may just have a headache.
A mage is in excellent condition.

<<20>>
```

</details>

### Step 1369: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1370: `Harnessimp: load mob 1305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1371: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks rather harmless, but then again so does a sleeping dragon.
Strick the bartender is in excellent condition.

<<20>>
```

</details>

### Step 1372: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1373: `Harnessimp: load mob 1306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1374: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Tatorious winks at you mischievously.
Tatorious is in excellent condition.

<<20>>
```

</details>

### Step 1375: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1376: `Harnessimp: load mob 1307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1377: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
Ezmerelda is in excellent condition.

<<20>>
```

</details>

### Step 1378: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1379: `Harnessimp: load mob 1308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1380: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The cook's assistant is in excellent condition.

<<20>>
```

</details>

### Step 1381: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1382: `Harnessimp: load mob 1309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1383: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Though his clothes are all in rags, you can see that at one time they must
have been fine garments. A metal muzzle has been fitted over the poor
wretch's mouth, whether to keep him from screaming, or to silence his spell
casting you cannot tell.

He looks quite mad, no doubt he's been mistreated horribly.
The prisoner is in excellent condition.

<<20>>
```

</details>

### Step 1384: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1385: `Harnessimp: load mob 1310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1386: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks rather dirty.
The Jailor is in excellent condition.

<<20>>
```

</details>

### Step 1387: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1388: `Harnessimp: load mob 1311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1389: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The broom screams 'Take that you lout!'
A broom is in excellent condition.

<<20>>
```

</details>

### Step 1390: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1391: `Harnessimp: load mob 1312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1392: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The hands twitch with anticipation of strangling someone.
A pair of disembodied hands is in excellent condition.

<<20>>
```

</details>

### Step 1393: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1394: `Harnessimp: load mob 1313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1395: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The eyes smolder with hatred.
A pair of disembodied eyes is in excellent condition.

<<20>>
```

</details>

### Step 1396: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1397: `Harnessimp: load mob 1314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1398: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks quite sleepy.
The mage is in excellent condition.

<<20>>
```

</details>

### Step 1399: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1400: `Harnessimp: load mob 1315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1401: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She looks quite intent on her studies.
A young apprentice magic user is in excellent condition.

<<20>>
```

</details>

### Step 1402: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1403: `Harnessimp: load mob 1316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1404: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks to be oblivious to all but the spell he is memorizing.
A young apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1405: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1406: `Harnessimp: load mob 1317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1407: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He seems to be dreaming.
A young apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1408: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1409: `Harnessimp: load mob 1318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1410: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like a mischievous youth.
A young apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1411: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1412: `Harnessimp: load mob 1319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1413: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The little ball of fur looks very unhappy.  Singed fur and a few minor burns
mark its mottled coat.
A small kitten is in excellent condition.

<<20>>
```

</details>

### Step 1414: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1415: `Harnessimp: load mob 1320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1416: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The student yawns.
A student is in excellent condition.

<<20>>
```

</details>

### Step 1417: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1418: `Harnessimp: load mob 1321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1419: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks quite angry at your interruption.
An instructor of magic is in excellent condition.

<<20>>
```

</details>

### Step 1420: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1421: `Harnessimp: load mob 1322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1422: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He blinks in and out of existence, trying to master the spell.
A student of spells is in excellent condition.

<<20>>
```

</details>

### Step 1423: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1424: `Harnessimp: load mob 1323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1425: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A spell teacher is in excellent condition.

<<20>>
```

</details>

### Step 1426: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1427: `Harnessimp: load mob 1324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1428: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She looks to have collapsed from sheer boredom.
A student of spells is in excellent condition.

<<20>>
```

</details>

### Step 1429: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1430: `Harnessimp: load mob 1325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1431: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A wizard is in excellent condition.

<<20>>
```

</details>

### Step 1432: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1433: `Harnessimp: load mob 1326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1434: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A young mage is in excellent condition.

<<20>>
```

</details>

### Step 1435: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1436: `Harnessimp: load mob 1327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1437: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She looks quite rugged. In fact, she more resembles a warrior than a magic
user.
The battle mistress is in excellent condition.

<<20>>
```

</details>

### Step 1438: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1439: `Harnessimp: load mob 1328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1440: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A spell teacher is in excellent condition.

<<20>>
```

</details>

### Step 1441: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1442: `Harnessimp: load mob 1329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1443: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
An aged wizard is in excellent condition.

<<20>>
```

</details>

### Step 1444: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1445: `Harnessimp: load mob 1330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1446: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A scribe is in excellent condition.

<<20>>
```

</details>

### Step 1447: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1448: `Harnessimp: load mob 1331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1449: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
She's quite cute.  Too bad her only interest seems to be the words of
lore she is translating.
A scribe is in excellent condition.

<<20>>
```

</details>

### Step 1450: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1451: `Harnessimp: load mob 1332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1452: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He seems to be so old, his skin has become nothing but a giant wrinkle.
The master scribe screams 'How dare you interrupt my important work???'
The master scribe is in excellent condition.

<<20>>
```

</details>

### Step 1453: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1454: `Harnessimp: load mob 1333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1455: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The scribe's assistant is in excellent condition.

<<20>>
```

</details>

### Step 1456: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1457: `Harnessimp: load mob 1334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1458: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The Enchanter is in excellent condition.

<<20>>
```

</details>

### Step 1459: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1460: `Harnessimp: load mob 1335`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1461: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks quite sharp.
A dancing sword is in excellent condition.

<<20>>
```

</details>

### Step 1462: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1463: `Harnessimp: load mob 1336`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1464: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He looks like he's been quaffing too many potions. His eyes dart around
wildly, and he starts to drool.

The Mad Alchemist throws back his head and cackles with insane glee!
The Mad Alchemist is in excellent condition.

<<20>>
```

</details>

### Step 1465: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1466: `Harnessimp: load mob 1337`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1467: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The master summoner is in excellent condition.

<<20>>
```

</details>

### Step 1468: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1469: `Harnessimp: load mob 1338`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1470: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The master charmer sizes you up, always looking for a new pet.
The master charmer is in excellent condition.

<<20>>
```

</details>

### Step 1471: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1472: `Harnessimp: load mob 1339`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1473: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks flammable.
A wooden golem is in excellent condition.

<<20>>
```

</details>

### Step 1474: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1475: `Harnessimp: load mob 1340`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1476: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The master spell binder snarls at you and attacks.
The master spell binder is in excellent condition.

<<20>>
```

</details>

### Step 1477: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1478: `Harnessimp: load mob 1341`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1479: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The golem maker is in excellent condition.

<<20>>
```

</details>

### Step 1480: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1481: `Harnessimp: load mob 1342`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1482: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks like a statue, until you see it shamble towards you.
A granite golem is in excellent condition.

<<20>>
```

</details>

### Step 1483: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1484: `Harnessimp: load mob 1343`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1485: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks rather dim witted.
A bronze golem is in excellent condition.

<<20>>
```

</details>

### Step 1486: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1487: `Harnessimp: load mob 1344`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1488: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It looks to be made of a potpourri of different body parts; some don't even
resemble anything human.
A flesh golem is in excellent condition.

<<20>>
```

</details>

### Step 1489: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1490: `Harnessimp: load mob 1345`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1491: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks like a bunch of old rags, quite surprising it can actually walk.
A cloth golem is in excellent condition.

<<20>>
```

</details>

### Step 1492: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1493: `Harnessimp: load mob 1346`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1494: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It seems to be forged of dark metal.  It looks strong and durable,
but somewhat un-intelligent.
An adamantite golem is in excellent condition.

<<20>>
```

</details>

### Step 1495: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1496: `Harnessimp: load mob 1347`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1497: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
A clay golem is in excellent condition.

<<20>>
```

</details>

### Step 1498: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1499: `Harnessimp: load mob 1348`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1500: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The image of an ugly dragon flickers slightly, and where the dragon was
now stands a small harmless looking old man.
The master of illusions is in excellent condition.

<<20>>
```

</details>

### Step 1501: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1502: `Harnessimp: load mob 1349`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1503: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Attired all in black, the Necromancer is tall and gangly, but still quite
an imposing figure.  A dark cowl shrouds most of his face, but two blazing
embers which serve as eyes can be seen through the shadow.
The Necromancer shrieks some obscenities and orders his minions to attack.
The Necromancer is in excellent condition.

<<20>>
```

</details>

### Step 1504: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1505: `Harnessimp: load mob 1350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1506: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It feels no pain, and hacks at you ruthlessly.
An animated skeleton is in excellent condition.

<<20>>
```

</details>

### Step 1507: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1508: `Harnessimp: load mob 1351`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1509: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
An undead giant is in excellent condition.

<<20>>
```

</details>

### Step 1510: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1511: `Harnessimp: load mob 1352`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1512: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She has no face at all, just blank skin, rather disturbing.  From about where
her mouth should be, comes a disgusting giggling sound that makes your skin
crawl with revulsion.
An ugly witch is in excellent condition.

<<20>>
```

</details>

### Step 1513: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1514: `Harnessimp: load mob 1353`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1515: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like a rather peaceful old man.
The Librarian is in excellent condition.

<<20>>
```

</details>

### Step 1516: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1517: `Harnessimp: load mob 1354`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1518: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A powerful wizard in his own right, the apprentice of the master of balance
has given up his station in the mage guild hierarchy in order to serve the
great master in hopes of gleaning secrets one could never hope to uncover
alone.
The master's apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1519: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1520: `Harnessimp: load mob 1355`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1521: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The grey cat cocks an ear towards you, sensing your scrutiny, then purrs
contentedly.  It looks rather harmless, until you notice its very large claws.
A grey cat is in excellent condition.

<<20>>
```

</details>

### Step 1522: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1523: `Harnessimp: load mob 1356`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1524: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks quite peaceful.
The master of Neutrality is in excellent condition.

<<20>>
```

</details>

### Step 1525: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1526: `Harnessimp: load mob 1357`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1527: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She bears a wicked looking scar down the side of her face, though once she
must have been beautiful, now the scar combined with what seems to be a
permanent scowl make her looks quite fearsome.
A black robed apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1528: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1529: `Harnessimp: load mob 1358`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1530: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It looks both mean and dangerous.  Petting seems to be completely out of
the question.
A black cat is in excellent condition.

<<20>>
```

</details>

### Step 1531: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1532: `Harnessimp: load mob 1359`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1533: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The master glares at you.
The master of the black robes is in excellent condition.

<<20>>
```

</details>

### Step 1534: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1535: `Harnessimp: load mob 1360`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1536: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks like a fanatic.
The apprentice screams 'Thou art unworthy of this honor!'
A white robed apprentice is in excellent condition.

<<20>>
```

</details>

### Step 1537: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1538: `Harnessimp: load mob 1361`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1539: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It seems to be nothing more than a large ball of fluff with claws.
A white cat is in excellent condition.

<<20>>
```

</details>

### Step 1540: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1541: `Harnessimp: load mob 1362`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1542: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks like a self-righteous bastard.
The master of goodness is in excellent condition.

<<20>>
```

</details>

### Step 1543: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1544: `Harnessimp: load mob 1363`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1545: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It looks incredibly large for a cat, no doubt a giant of its species.
A beautiful jewel encrusted collar about its neck is its only adornment.
A calico cat is in excellent condition.

<<20>>
```

</details>

### Step 1546: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1547: `Harnessimp: load mob 1364`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1548: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She looks quite comfortable on her emerald throne. Amazingly young and
pretty for one of such stature in the guild, no doubt she has kept her
youthful appearance through the use of strong magics.
The Grand Master pets her familiar and smiles at you in confidence.
The Grand Mistress is in excellent condition.

<<20>>
```

</details>

### Step 1549: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1550: `Harnessimp: load mob 1365`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1551: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
A wizard is in excellent condition.

<<20>>
```

</details>

### Step 1552: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1553: `Harnessimp: rngstat`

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

### Step 1554: `final drain`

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

### Triage notes

- **No DRIFT START.** 26 rngcheck steps, and stock and port agree in every one.
- **Coverage (fix round 1, M1).** 498 mob indexes from 25 areas, reseeded per area, in room 1: load mob, `look <mob>` (its description, its condition and its equipment), purge.
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** Port and runner at 686e7ab (the round-5 runner, 8860fb0). The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches.
- 1554 steps, 1631 passes on each server.
