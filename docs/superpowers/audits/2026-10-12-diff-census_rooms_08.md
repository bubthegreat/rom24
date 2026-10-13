# Differential run: `census_rooms_08`

| | |
|---|---|
| Scenario | `census_rooms_08` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git bd43239 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1344, 1421 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 108 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: rngseed 9035 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: goto 9500 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: goto 9501 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: look receptionist | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: stat mob receptionist | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: goto 9502 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: look bartender | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: stat mob bartender | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: look john | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: stat mob john | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: goto 9503 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: look panhandler | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: stat mob panhandler | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: goto 9504 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: look panhandler | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: stat mob panhandler | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: goto 9505 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: look caramon | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: stat mob caramon | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: goto 9506 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: look raistlin | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: stat mob raistlin | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: goto 9507 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: goto 9508 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: goto 9509 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: goto 9510 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: look beggar | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: stat mob beggar | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: goto 9511 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: look dirt | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: stat mob dirt | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look dervish | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: stat mob dervish | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: goto 9512 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: goto 9513 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: goto 9514 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: goto 9515 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: look curley | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: stat mob curley | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: look gord | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: stat mob gord | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: goto 9516 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: goto 9517 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: goto 9518 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: goto 9519 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: goto 9520 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: goto 9521 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: goto 9522 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: goto 9523 | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: goto 9524 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: goto 9525 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: look construction | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: stat mob construction | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: look foreman | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: stat mob foreman | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: goto 9526 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: goto 9527 | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: look tourist | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: stat mob tourist | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: goto 9528 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: look tourist | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: stat mob tourist | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: goto 9529 | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: goto 9530 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: goto 9531 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: goto 9532 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: look cassandra | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: stat mob cassandra | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: goto 9533 | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: look dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: stat mob dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: goto 9534 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: look dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: stat mob dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: goto 9535 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: look dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: stat mob dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: goto 9536 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: goto 9537 | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: goto 9538 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: goto 9539 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: goto 9540 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: goto 9541 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: goto 9542 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: goto 9543 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: look dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: stat mob dockworker | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: goto 9544 | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: goto 9545 | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: goto 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: goto 9547 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: goto 9548 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: goto 9549 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: goto 9550 | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: goto 9551 | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: goto 9552 | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: look royal | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: stat mob royal | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: goto 9553 | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: goto 9554 | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: goto 9555 | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look old | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: stat mob old | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: goto 9556 | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: goto 9557 | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: goto 9558 | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: goto 9559 | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: goto 9560 | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: goto 9561 | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: goto 9562 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: goto 9563 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: goto 9564 | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: goto 9565 | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: goto 9566 | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: look mustafah | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: stat mob mustafah | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: look kareem | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: stat mob kareem | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: look fatima | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: stat mob fatima | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: look aziz | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: stat mob aziz | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: goto 9567 | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: goto 9568 | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: look kid | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: stat mob kid | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: goto 9569 | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: goto 9570 | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: goto 9571 | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: goto 9572 | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: goto 9573 | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: goto 9574 | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: goto 9575 | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: goto 9576 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: goto 9577 | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: goto 9578 | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: goto 9579 | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: goto 9580 | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: goto 9581 | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: goto 9582 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: goto 9583 | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: goto 9584 | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: goto 9585 | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: goto 9586 | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: goto 9587 | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: goto 9588 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: goto 9589 | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: goto 9590 | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: goto 9591 | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: goto 9592 | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: goto 9593 | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: goto 9594 | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: goto 9595 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: goto 9596 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: goto 9597 | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: goto 9598 | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: goto 9599 | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: look shelbye | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: stat mob shelbye | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: goto 9600 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: goto 9601 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: goto 9602 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: goto 9603 | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: look cleric | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: stat mob cleric | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: goto 9604 | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: look high | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: stat mob high | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: goto 9605 | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: goto 9606 | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: goto 9607 | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: goto 9608 | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: goto 9609 | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: goto 9610 | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: goto 9611 | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: stat mob statue | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: goto 9612 | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: look cleric | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: stat mob cleric | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: goto 9613 | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: goto 9614 | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: look ahkeem | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: stat mob ahkeem | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: goto 9615 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: look vera | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: stat mob vera | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: goto 9616 | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: stat mob statue | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: goto 9617 | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: goto 9618 | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: goto 9619 | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: goto 9620 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: goto 9621 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: look Nabil | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: stat mob Nabil | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: goto 9622 | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: look butch | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: stat mob butch | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: goto 9623 | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: look elvira | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: stat mob elvira | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: goto 9624 | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: look braheem | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: stat mob braheem | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: goto 9625 | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: stat mob mage | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: goto 9626 | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: goto 9627 | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: goto 9628 | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: look shopkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: stat mob shopkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: goto 9629 | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: look abdul | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: stat mob abdul | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: goto 9630 | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: goto 9631 | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: look mercenary | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: stat mob mercenary | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: goto 9632 | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: goto 9633 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: goto 9634 | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: goto 9635 | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: look baker | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: stat mob baker | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: goto 9636 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: look igor | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: stat mob igor | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: goto 9637 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: look stitch | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: stat mob stitch | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: goto 9638 | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: look patch | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: stat mob patch | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: goto 9639 | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: goto 9640 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: goto 9641 | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: goto 9642 | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: look shipwright | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: stat mob shipwright | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: goto 9643 | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: goto 9644 | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: look blacksmith | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: stat mob blacksmith | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: goto 9645 | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: look horse | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: stat mob horse | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: goto 9646 | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: goto 9647 | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: goto 9648 | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: stat mob mage | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: goto 9649 | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: goto 9650 | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: goto 9651 | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: goto 9652 | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: goto 9653 | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: goto 9654 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: look mayor | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: stat mob mayor | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: goto 9655 | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: goto 9656 | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: goto 9657 | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: goto 9658 | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: goto 9659 | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: goto 9660 | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: goto 9661 | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: look servant | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: stat mob servant | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: look chef | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: stat mob chef | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: goto 9662 | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: goto 9663 | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: goto 9664 | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: goto 9665 | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: goto 9666 | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: look allah | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: stat mob allah | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: goto 9667 | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: goto 9668 | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: look vulture | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: stat mob vulture | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: goto 9669 | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: look alley | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: stat mob alley | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: goto 9670 | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: goto 9671 | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: goto 9672 | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: goto 9673 | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: goto 9674 | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: goto 9675 | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: goto 9676 | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: goto 9677 | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: goto 9678 | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: look gardener | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: stat mob gardener | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: goto 9679 | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: goto 9680 | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: goto 9681 | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: goto 9682 | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: goto 9683 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: look nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: stat mob nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: look pegasus | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: stat mob pegasus | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: goto 9684 | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: goto 9685 | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: goto 9686 | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: goto 9687 | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: look eunuch | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: stat mob eunuch | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: look harem | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: stat mob harem | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: goto 9688 | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: stat mob sultans | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: goto 9689 | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: look sultan | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: stat mob sultan | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: goto 9690 | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: goto 9691 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: look jailer | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: stat mob jailer | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: goto 9692 | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: goto 9693 | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: goto 9694 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: goto 9695 | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: goto 9696 | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: look wolverine | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: stat mob wolverine | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: goto 9697 | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: look chimera | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: stat mob chimera | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: goto 9698 | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: look behir | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: stat mob behir | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: goto 9699 | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: look dog | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: stat mob dog | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: goto 9700 | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: look cryohydra | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: stat mob cryohydra | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: goto 9701 | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: look giant | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: stat mob giant | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: goto 9702 | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: look couatl | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: stat mob couatl | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: goto 9703 | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: stat mob lion | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: goto 9704 | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: look giant | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: stat mob giant | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: goto 9705 | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: goto 9706 | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: look tiger | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: stat mob tiger | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: stat mob lion | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: look eagle | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: stat mob eagle | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: goto 9710 | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: goto 9719 | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: goto 9720 | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: goto 9721 | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: goto 9722 | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: goto 9723 | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: goto 9724 | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: goto 9725 | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: goto 9726 | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: goto 9734 | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: goto 9735 | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: goto 9736 | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: goto 9737 | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: goto 9738 | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: goto 9739 | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: goto 9740 | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: goto 9741 | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: goto 9742 | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: goto 9743 | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: goto 9744 | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: goto 9745 | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: goto 9746 | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: goto 9747 | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: goto 9748 | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: goto 9749 | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: goto 9750 | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: goto 9772 | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: goto 9773 | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: goto 9774 | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: goto 9775 | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: goto 9778 | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: goto 9781 | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: goto 9782 | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: goto 9783 | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: goto 9784 | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: goto 9785 | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: goto 9786 | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: goto 9787 | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: goto 9788 | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: goto 9789 | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: goto 9790 | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: goto 9791 | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: goto 9792 | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: goto 9793 | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: goto 9794 | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: goto 9795 | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: goto 9796 | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: goto 9797 | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: goto 9798 | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: goto 9799 | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: look ixitxachitl | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: stat mob ixitxachitl | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13697 / 13697 | same |
| 1344 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 108.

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

### Step 9: `Harnessimp: rngseed 9035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 10: `Harnessimp: goto 9500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Entrance to the Dancing Daemon Inn [Room 9500]
  You find yourself in an entrance foyer to the Dancing Daemon Inn. Chrome
plated stairs spiral up to the reception area. To the south you hear the
sounds of merriment and drinking and from the west you hear the bustling
activity of New Thalos.

<<20>>
```

</details>

### Step 11: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Entrance to the Dancing Daemon Inn [Room 9500]
  You find yourself in an entrance foyer to the Dancing Daemon Inn. Chrome
plated stairs spiral up to the reception area. To the south you hear the
sounds of merriment and drinking and from the west you hear the bustling
activity of New Thalos.

<<20>>
```

</details>

### Step 12: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9500:
South - The Dancing Daemon Inn (room 9502)
West  - Sultan's Walk (room 9520)
Up    - The Reception Area (room 9501)

<<20>>
```

</details>

### Step 13: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Entrance to the Dancing Daemon Inn'
Area: 'New Thalos'
Vnum: 9500  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You find yourself in an entrance foyer to the Dancing Daemon Inn. Chrome
plated stairs spiral up to the reception area. To the south you hear the
sounds of merriment and drinking and from the west you hear the bustling
activity of New Thalos.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9502.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see people dancing and drinking.
Door: 3.  To: 9520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see people walking by on Sultan's Walk.
Door: 4.  To: 9501.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The spiral stairs lead up to the reception area.

<<20>>
```

</details>

### Step 14: `Harnessimp: goto 9501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Reception Area [Room 9501]
  You are now standing in the reception of New Thalos. A huge mahogany
desk is here along with two sofas and a coffee table covered in magazines.
The plush carpeting under your feet is a nice change from the rugged paths
you are used to travelling. A chrome stairway spirals downstairs to the
tavern of the Dancing Daemon Inn, and your future adventures in New Thalos.
A dark skinned, veiled woman greets you from behind the desk.

<<20>>
```

</details>

### Step 15: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Reception Area [Room 9501]
  You are now standing in the reception of New Thalos. A huge mahogany
desk is here along with two sofas and a coffee table covered in magazines.
The plush carpeting under your feet is a nice change from the rugged paths
you are used to travelling. A chrome stairway spirals downstairs to the
tavern of the Dancing Daemon Inn, and your future adventures in New Thalos.
A dark skinned, veiled woman greets you from behind the desk.

<<20>>
```

</details>

### Step 16: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9501:
Down  - The Entrance to the Dancing Daemon Inn (room 9500)

<<20>>
```

</details>

### Step 17: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Reception Area'
Area: 'New Thalos'
Vnum: 9501  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 124.
Description:
You are now standing in the reception of New Thalos. A huge mahogany
desk is here along with two sofas and a coffee table covered in magazines.
The plush carpeting under your feet is a nice change from the rugged paths
you are used to travelling. A chrome stairway spirals downstairs to the
tavern of the Dancing Daemon Inn, and your future adventures in New Thalos.
Extra description keywords: '1.1picture 2.picture 3.picture 4.picture'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 9500.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The stairs lead down to the Daemon.

<<20>>
```

</details>

### Step 18: `Harnessimp: look receptionist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This arabian beauty is obviously the daughter of some high ranking
official. As you attempt to sneak a peek under her veil you notice
a small moon-shaped birthmark on her left cheek.
The receptionist is in excellent condition.

<<20>>
```

</details>

### Step 19: `Harnessimp: stat mob receptionist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle receptionist
Vnum: 9504  Format: new  Race: human  Group: 0  Sex: female  Room: 9501
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 346/346  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 800  Gold: 3  Silver: 152  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: sitting  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the receptionist
Long  description: A dark skinned, veiled woman greets you from behind the desk.

<<20>>
```

</details>

### Step 20: `Harnessimp: goto 9502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Dancing Daemon Inn [Room 9502]
  A huge circling wet-bar takes up most of the east end of the Daemon. An
old mage reclines against the mirror behind the bar absentmindedly pouring
several drinks at once with his refined telekinesis. The Lokettes, a local
band, are playing their usual gig on the stage. The large booths along the
wall are filled with people drinking and having a grand time. You feel like
partying here.
The only obvious exit is to the north.
     A neon-lit juke box sits in the corner of the bar.
Brother John, lead singer for the Lokettes, stands on stage.
An old withered mage/bartender leans against the bar.

<<20>>
```

</details>

### Step 21: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Dancing Daemon Inn [Room 9502]
  A huge circling wet-bar takes up most of the east end of the Daemon. An
old mage reclines against the mirror behind the bar absentmindedly pouring
several drinks at once with his refined telekinesis. The Lokettes, a local
band, are playing their usual gig on the stage. The large booths along the
wall are filled with people drinking and having a grand time. You feel like
partying here.
The only obvious exit is to the north.
     A neon-lit juke box sits in the corner of the bar.
Brother John, lead singer for the Lokettes, stands on stage.
An old withered mage/bartender leans against the bar.

<<20>>
```

</details>

### Step 22: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9502:
North - The Entrance to the Dancing Daemon Inn (room 9500)

<<20>>
```

</details>

### Step 23: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Dancing Daemon Inn'
Area: 'New Thalos'
Vnum: 9502  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A huge circling wet-bar takes up most of the east end of the Daemon. An
old mage reclines against the mirror behind the bar absentmindedly pouring
several drinks at once with his refined telekinesis. The Lokettes, a local
band, are playing their usual gig on the stage. The large booths along the
wall are filled with people drinking and having a grand time. You feel like
partying here.
The only obvious exit is to the north.
Extra description keywords: 'bar'.
Characters: harnessimp oldstyle oldstyle.
Objects:    juke.
Door: 0.  To: 9500.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the entrance to the Daemon.

<<20>>
```

</details>

### Step 24: `Harnessimp: look bartender`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks distracted as he pours five drinks at once without error.
The withered mage/bartender is in excellent condition.

<<20>>
```

</details>

### Step 25: `Harnessimp: stat mob bartender`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle bartender
Vnum: 9505  Format: new  Race: human  Group: 0  Sex: male  Room: 9502
Count: 1  Killed: 0
Str: 13(13)  Int: 19(19)  Wis: 16(16)  Dex: 17(17)  Con: 15(15)
Hp: 473/473  Mana: 139/139  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 4  Silver: 202  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 40
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 5
Act: npc sentinel mage no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the withered mage/bartender
Long  description: An old withered mage/bartender leans against the bar.

<<20>>
```

</details>

### Step 26: `Harnessimp: look john`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see the lead singer of the Lokettes lip synching to an old Zeppelin tune.
Brother John is in excellent condition.

<<20>>
```

</details>

### Step 27: `Harnessimp: stat mob john`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle john brother singer lead
Vnum: 9506  Format: new  Race: human  Group: 0  Sex: male  Room: 9502
Count: 1  Killed: 0
Str: 13(13)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 14(14)
Hp: 286/286  Mana: 166/166  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: 0  Gold: 2  Silver: 80  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 0  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Brother John
Long  description: Brother John, lead singer for the Lokettes, stands on stage.

<<20>>
```

</details>

### Step 28: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    11 -- ] a glass of blue oasis
[ 0    14 -- ] a glass of wine
[ 0     8 -- ] a bottle of grog

<<20>>
```

</details>

### Step 29: `Harnessimp: goto 9503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Medina [Room 9503]
  You stand on the Medina, on the larger open areas in New Thalos. People
walk to and fro carrying on their day to day business. The Common Square
of the people opens up to the south and the Medina continues north.
A panhandler rests here.

<<20>>
```

</details>

### Step 30: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Medina [Room 9503]
  You stand on the Medina, on the larger open areas in New Thalos. People
walk to and fro carrying on their day to day business. The Common Square
of the people opens up to the south and the Medina continues north.
A panhandler rests here.

<<20>>
```

</details>

### Step 31: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9503:
North - The Medina (room 9504)
South - The Common Square (room 9510)

<<20>>
```

</details>

### Step 32: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Medina'
Area: 'New Thalos'
Vnum: 9503  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand on the Medina, on the larger open areas in New Thalos. People
walk to and fro carrying on their day to day business. The Common Square
of the people opens up to the south and the Medina continues north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9504.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see medina.
Door: 2.  To: 9510.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the Common square.

<<20>>
```

</details>

### Step 33: `Harnessimp: look panhandler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small skinny man rests here hoping to find a warm heart.
A panhandler is in excellent condition.

<<20>>
```

</details>

### Step 34: `Harnessimp: stat mob panhandler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle panhandler
Vnum: 9507  Format: new  Race: human  Group: 0  Sex: male  Room: 9503
Count: 1  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 35/35  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -20  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: resting  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a panhandler
Long  description: A panhandler rests here.

<<20>>
```

</details>

### Step 35: `Harnessimp: goto 9504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Medina [Room 9504]
  You are walking along a wide open expanse of road connecting the market
square to the common square. Panhandlers, beggars, and other such riff-
raff wander about hoping to catch those few who with open hearts.
The medina continues to the south and the market spreads out to the north.
A panhandler rests here.

<<20>>
```

</details>

### Step 36: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Medina [Room 9504]
  You are walking along a wide open expanse of road connecting the market
square to the common square. Panhandlers, beggars, and other such riff-
raff wander about hoping to catch those few who with open hearts.
The medina continues to the south and the market spreads out to the north.
A panhandler rests here.

<<20>>
```

</details>

### Step 37: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9504:
North - The Southern Market Square (room 9505)
South - The Medina (room 9503)

<<20>>
```

</details>

### Step 38: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Medina'
Area: 'New Thalos'
Vnum: 9504  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking along a wide open expanse of road connecting the market
square to the common square. Panhandlers, beggars, and other such riff-
raff wander about hoping to catch those few who with open hearts.
The medina continues to the south and the market spreads out to the north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9505.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the market.
Door: 2.  To: 9503.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the medina.

<<20>>
```

</details>

### Step 39: `Harnessimp: look panhandler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small skinny man rests here staring at your clothes.
A panhandler is in excellent condition.

<<20>>
```

</details>

### Step 40: `Harnessimp: stat mob panhandler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle panhandler
Vnum: 9508  Format: new  Race: human  Group: 0  Sex: male  Room: 9504
Count: 1  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 45/45  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -20  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: resting  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a panhandler
Long  description: A panhandler rests here.

<<20>>
```

</details>

### Step 41: `Harnessimp: goto 9505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southern Market Square [Room 9505]
  The large square of markets fills your vision. Strange sights and sounds,
those known only to the New Thalos market, barrage your senses. The only
hope of making any sense of what's going on here is to wander around. The
Market continues north, west, and east, with the Medina trailing off south.
Caramon the Knight stands here.

<<20>>
```

</details>

### Step 42: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southern Market Square [Room 9505]
  The large square of markets fills your vision. Strange sights and sounds,
those known only to the New Thalos market, barrage your senses. The only
hope of making any sense of what's going on here is to wander around. The
Market continues north, west, and east, with the Medina trailing off south.
Caramon the Knight stands here.

<<20>>
```

</details>

### Step 43: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9505:
North - The Center of Market Square (room 9506)
East  - The Southeastern Market Square (room 9507)
South - The Medina (room 9504)
West  - The Southwestern Market Square (room 9508)

<<20>>
```

</details>

### Step 44: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Southern Market Square'
Area: 'New Thalos'
Vnum: 9505  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The large square of markets fills your vision. Strange sights and sounds,
those known only to the New Thalos market, barrage your senses. The only
hope of making any sense of what's going on here is to wander around. The
Market continues north, west, and east, with the Medina trailing off south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9504.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 45: `Harnessimp: look caramon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see nothing special.
Caramon is in excellent condition.

Caramon is using:
<worn on torso>     a suit of banded mail
<wielded>           the halberd

<<20>>
```

</details>

### Step 46: `Harnessimp: stat mob caramon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle caramon
Vnum: 9539  Format: new  Race: human  Group: 0  Sex: male  Room: 9505
Count: 1  Killed: 0
Str: 18(18)  Int: 16(16)  Wis: 17(17)  Dex: 17(17)  Con: 18(18)
Hp: 635/635  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -200  Gold: 3  Silver: 151  Exp: 0
Armor: pierce: -111  bash: -111  slash: -111  magic: 40
Hit: 4  Dam: 12  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 42
Act: npc stay_area warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: Caramon
Long  description: Caramon the Knight stands here.

<<20>>
```

</details>

### Step 47: `Harnessimp: goto 9506`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Center of Market Square [Room 9506]
  You are standing on the Center of Market Square, the famous square of
New Thalos. A large, peculiar looking statue is standing in the middle
of the square. The square extends in every direction.
     A large fountain is here gurgling out an endless stream of water.
Raistlin, the Arch-Magician stands here.
A small man walks around scribbling in a notebook.

<<20>>
```

</details>

### Step 48: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Center of Market Square [Room 9506]
  You are standing on the Center of Market Square, the famous square of
New Thalos. A large, peculiar looking statue is standing in the middle
of the square. The square extends in every direction.
     A large fountain is here gurgling out an endless stream of water.
Raistlin, the Arch-Magician stands here.
A small man walks around scribbling in a notebook.

<<20>>
```

</details>

### Step 49: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9506:
North - The Northern Market Square (room 9515)
East  - The Eastern Market Square (room 9517)
South - The Southern Market Square (room 9505)
West  - The Western Market Square (room 9509)

<<20>>
```

</details>

### Step 50: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Center of Market Square'
Area: 'New Thalos'
Vnum: 9506  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the Center of Market Square, the famous square of
New Thalos. A large, peculiar looking statue is standing in the middle
of the square. The square extends in every direction.
Extra description keywords: 'statue'.
Characters: harnessimp oldstyle oldstyle.
Objects:    fountain.
Door: 0.  To: 9515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9505.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 51: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The city's tax collector walks from store to store collecting the
Sultan's fee for living in his grand city.
The tax collector is in excellent condition.

<<20>>
```

</details>

### Step 52: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle man tax collector
Vnum: 9537  Format: new  Race: human  Group: 0  Sex: male  Room: 9506
Count: 1  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 67/67  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the tax collector
Long  description: A small man walks around scribbling in a notebook.

<<20>>
```

</details>

### Step 53: `Harnessimp: look raistlin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special.
Raistlin is in excellent condition.

<<20>>
```

</details>

### Step 54: `Harnessimp: stat mob raistlin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle raistlin
Vnum: 9540  Format: new  Race: human  Group: 0  Sex: male  Room: 9506
Count: 1  Killed: 0
Str: 14(14)  Int: 20(20)  Wis: 17(17)  Dex: 18(18)  Con: 16(16)
Hp: 540/540  Mana: 212/212  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 200  Gold: 6  Silver: 160  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: -10
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc scavenger stay_area wimpy mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Raistlin
Long  description: Raistlin, the Arch-Magician stands here.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 55: `Harnessimp: goto 9507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southeastern Market Square [Room 9507]
  In this corner of the market some of the largest warriors in the land
tower over you. It's easy to understand why they hangout here once you
notice the weapon shop and the armory close by. Perhaps you might stop
in and take a look at the wares these shops have to offer.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 56: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southeastern Market Square [Room 9507]
  In this corner of the market some of the largest warriors in the land
tower over you. It's easy to understand why they hangout here once you
notice the weapon shop and the armory close by. Perhaps you might stop
in and take a look at the wares these shops have to offer.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 57: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9507:
North - The Eastern Market Square (room 9517)
East  - Abdul's Armor (room 9629)
South - Igor's Implements of Destruction (room 9636)
West  - The Southern Market Square (room 9505)

<<20>>
```

</details>

### Step 58: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Southeastern Market Square'
Area: 'New Thalos'
Vnum: 9507  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
In this corner of the market some of the largest warriors in the land
tower over you. It's easy to understand why they hangout here once you
notice the weapon shop and the armory close by. Perhaps you might stop
in and take a look at the wares these shops have to offer.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9629.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9636.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9505.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 59: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 60: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9507
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1046/1046  Mana: 173/173  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 8  Silver: 24  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 61: `Harnessimp: goto 9508`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southwestern Market Square [Room 9508]
  This area of the market seems relatively quiet, save the high-pitched
banter of the shopkeeps attempting to lure you into their stores.  South
you see the bread stand and west is the entrance to the general store.
The market's sprawl continues east and north of here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 62: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Southwestern Market Square [Room 9508]
  This area of the market seems relatively quiet, save the high-pitched
banter of the shopkeeps attempting to lure you into their stores.  South
you see the bread stand and west is the entrance to the general store.
The market's sprawl continues east and north of here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 63: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9508:
North - The Western Market Square (room 9509)
East  - The Southern Market Square (room 9505)
South - The Bread Stand (room 9635)
West  - The General Store (room 9628)

<<20>>
```

</details>

### Step 64: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Southwestern Market Square'
Area: 'New Thalos'
Vnum: 9508  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This area of the market seems relatively quiet, save the high-pitched
banter of the shopkeeps attempting to lure you into their stores.  South
you see the bread stand and west is the entrance to the general store.
The market's sprawl continues east and north of here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9505.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9635.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the grocer's.
Door: 3.  To: 9628.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the general store.

<<20>>
```

</details>

### Step 65: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 66: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9508
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1045/1045  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 7  Silver: 849  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 8
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 67: `Harnessimp: goto 9509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Western Market Square [Room 9509]
  This area of the square seems a bit more subdued than the rest. You
notice that most of the outland adventurers mill around the southern
end of the market, while the townfolk seem to keep their business in
the northern end.  West Main Street begins here and heads for the
gate. The market's expanse fills the other directions.
A nomad merchant looks you over.
A bodyguard stands here.

<<20>>
```

</details>

### Step 68: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Western Market Square [Room 9509]
  This area of the square seems a bit more subdued than the rest. You
notice that most of the outland adventurers mill around the southern
end of the market, while the townfolk seem to keep their business in
the northern end.  West Main Street begins here and heads for the
gate. The market's expanse fills the other directions.
A nomad merchant looks you over.
A bodyguard stands here.

<<20>>
```

</details>

### Step 69: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9509:
North - The Northwestern Market Square (room 9514)
East  - The Center of Market Square (room 9506)
South - The Southwestern Market Square (room 9508)
West  - West Main Street (room 9526)

<<20>>
```

</details>

### Step 70: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The Western Market Square'
Area: 'New Thalos'
Vnum: 9509  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This area of the square seems a bit more subdued than the rest. You
notice that most of the outland adventurers mill around the southern
end of the market, while the townfolk seem to keep their business in
the northern end.  West Main Street begins here and heads for the
gate. The market's expanse fills the other directions.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9526.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 71: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 72: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9509
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 136/136  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 42  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 73: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

<<20>>
```

</details>

### Step 74: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9509
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 128/128  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 59  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.

<<20>>
```

</details>

### Step 75: `Harnessimp: goto 9510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Common Square [Room 9510]
  People pass by talking to each other, or rest their weary bones on this
grassy field. You can hear faint sounds of the river to the south of you
as it passes through the city. Ishtar drive heads east and west from here
and the medina is to the north. South lies the Ishtar River bridge and the
southern gate.
A grubby beggar sits here in the filth.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 76: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Common Square [Room 9510]
  People pass by talking to each other, or rest their weary bones on this
grassy field. You can hear faint sounds of the river to the south of you
as it passes through the city. Ishtar drive heads east and west from here
and the medina is to the north. South lies the Ishtar River bridge and the
southern gate.
A grubby beggar sits here in the filth.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 77: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9510:
North - The Medina (room 9503)
East  - East Ishtar Drive (room 9537)
South - The Southern Bridge (room 9512)
West  - West Ishtar Drive (room 9536)

<<20>>
```

</details>

### Step 78: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The Common Square'
Area: 'New Thalos'
Vnum: 9510  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
People pass by talking to each other, or rest their weary bones on this
grassy field. You can hear faint sounds of the river to the south of you
as it passes through the city. Ishtar drive heads east and west from here
and the medina is to the north. South lies the Ishtar River bridge and the
southern gate.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9503.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the medina.
Door: 1.  To: 9537.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9512.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the bridge over the river.
Door: 3.  To: 9536.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 79: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 80: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9510
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 94/94  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 15  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 81: `Harnessimp: look beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This poor soul seems down on his luck, perhaps you might spare a dime?
A beggar is in excellent condition.

<<20>>
```

</details>

### Step 82: `Harnessimp: stat mob beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle beggar
Vnum: 9509  Format: new  Race: human  Group: 0  Sex: male  Room: 9510
Count: 1  Killed: 0
Str: 9(9)  Int: 12(12)  Wis: 10(10)  Dex: 14(14)  Con: 10(10)
Hp: 16/16  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: -20  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy thief
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a beggar
Long  description: A grubby beggar sits here in the filth.

<<20>>
```

</details>

### Step 83: `Harnessimp: goto 9511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Outside the Southern Gate of New Thalos [Room 9511]
  You see before you the expanse of the Sands of Sorrow.  The shifting sands
stretch on endlessly to the south, hiding treasure and adventure.
A lamia stands here.
(Translucent) A raggety dervish stands here.
The wind kicks up some dust.

<<20>>
```

</details>

### Step 84: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Outside the Southern Gate of New Thalos [Room 9511]
  You see before you the expanse of the Sands of Sorrow.  The shifting sands
stretch on endlessly to the south, hiding treasure and adventure.
A lamia stands here.
(Translucent) A raggety dervish stands here.
The wind kicks up some dust.

<<20>>
```

</details>

### Step 85: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9511:
None.

<<20>>
```

</details>

### Step 86: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Outside the Southern Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9511  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see before you the expanse of the Sands of Sorrow.  The shifting sands
stretch on endlessly to the south, hiding treasure and adventure.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9513.  Key: 9501.  Exit flags: 3.
Keyword: 'gate'.  Description: (none).
Door: 2.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 87: `Harnessimp: look dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
What you see before you is really a baby air elemental.
The dirt devil is in excellent condition.

<<20>>
```

</details>

### Step 88: `Harnessimp: stat mob dirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dirt devil
Vnum: 9547  Format: new  Race: human  Group: 0  Sex: male  Room: 9511
Count: 1  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 15/15  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: -1000  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dirt devil
Long  description: The wind kicks up some dust.

<<20>>
```

</details>

### Step 89: `Harnessimp: look dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This man looks like he could use a lot of rest.
The raggety dervish is in excellent condition.

<<20>>
```

</details>

### Step 90: `Harnessimp: stat mob dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dervish
Vnum: 9549  Format: new  Race: human  Group: 0  Sex: male  Room: 9511
Count: 1  Killed: 0
Str: 10(10)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 12(12)
Hp: 116/116  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -750  Gold: 0  Silver: 27  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive mage
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by pass_door
Master: (none)  Leader: (none)  Pet: (none)
Short description: the raggety dervish
Long  description: A raggety dervish stands here.

<<20>>
```

</details>

### Step 91: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A half snake half woman creature rears back to attack you.
The lamia is in excellent condition.

<<20>>
```

</details>

### Step 92: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia
Vnum: 9548  Format: new  Race: human  Group: 0  Sex: female  Room: 9511
Count: 1  Killed: 0
Str: 13(13)  Int: 15(15)  Wis: 13(13)  Dex: 14(14)  Con: 14(14)
Hp: 93/93  Mana: 144/144  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -500  Gold: 0  Silver: 10  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 70
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive mage warrior
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the lamia
Long  description: A lamia stands here.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 93: `Harnessimp: goto 9512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Southern Bridge [Room 9512]
  Walking over the bridge you see the rushing waters of the Ishtar River.
To the south you see the Southern Gate of New Thalos and the Common
Square stretches out to the north.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 94: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Southern Bridge [Room 9512]
  Walking over the bridge you see the rushing waters of the Ishtar River.
To the south you see the Southern Gate of New Thalos and the Common
Square stretches out to the north.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 95: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9512:
North - The Common Square (room 9510)
South - Inside the South Gate of New Thalos (room 9513)
Down  - Too dark to tell (room 9585)

<<20>>
```

</details>

### Step 96: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Southern Bridge'
Area: 'New Thalos'
Vnum: 9512  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Walking over the bridge you see the rushing waters of the Ishtar River.
To the south you see the Southern Gate of New Thalos and the Common
Square stretches out to the north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9510.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9513.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9585.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 97: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

The sultan's guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield
<wielded>           a scimitar

<<20>>
```

</details>

### Step 98: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9512
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 145/145  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 63
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 99: `Harnessimp: goto 9513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the South Gate of New Thalos [Room 9513]
  Two large stone towers rise up to greet you with the massive iron gate
swinging on ornately crafted hinges and emblazoned with the crest of
New Thalos. The makers of the city spared no expense in rebuilding the
defenses or their home. The Ishtar River bridge lies to the north and
wilderness to the south.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 100: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the South Gate of New Thalos [Room 9513]
  Two large stone towers rise up to greet you with the massive iron gate
swinging on ornately crafted hinges and emblazoned with the crest of
New Thalos. The makers of the city spared no expense in rebuilding the
defenses or their home. The Ishtar River bridge lies to the north and
wilderness to the south.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 101: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9513:
North - The Southern Bridge (room 9512)

<<20>>
```

</details>

### Step 102: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Inside the South Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9513  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Two large stone towers rise up to greet you with the massive iron gate
swinging on ornately crafted hinges and emblazoned with the crest of
New Thalos. The makers of the city spared no expense in rebuilding the
defenses or their home. The Ishtar River bridge lies to the north and
wilderness to the south.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9512.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9511.  Key: 9501.  Exit flags: 3.
Keyword: 'gate'.  Description: (none).

<<20>>
```

</details>

### Step 103: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to defend the city.
The sultans guard is in excellent condition.

The sultans guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield
<wielded>           a scimitar

<<20>>
```

</details>

### Step 104: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9562  Format: new  Race: human  Group: 0  Sex: male  Room: 9513
Count: 8  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 142/142  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 52  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 63
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultans guard
Long  description: A guard stands here, watching the gate.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 105: `Harnessimp: goto 9514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Northwestern Market Square [Room 9514]
  This corner of the market contains some of the most civilized folk in
New Thalos. To the north lies the humble store of the merchant Ahkeem, his
weavings known to be the best in the city. West of here is the entrance
to Nabil's Exotic Animals.
A bodyguard stands here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 106: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Northwestern Market Square [Room 9514]
  This corner of the market contains some of the most civilized folk in
New Thalos. To the north lies the humble store of the merchant Ahkeem, his
weavings known to be the best in the city. West of here is the entrance
to Nabil's Exotic Animals.
A bodyguard stands here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 107: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9514:
North - Ahkeem's Stuff (room 9614)
East  - The Northern Market Square (room 9515)
South - The Western Market Square (room 9509)
West  - Nabil's Exotic Animals (room 9621)

<<20>>
```

</details>

### Step 108: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Northwestern Market Square'
Area: 'New Thalos'
Vnum: 9514  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This corner of the market contains some of the most civilized folk in
New Thalos. To the north lies the humble store of the merchant Ahkeem, his
weavings known to be the best in the city. West of here is the entrance
to Nabil's Exotic Animals.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9614.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9621.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 109: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 110: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9514
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1037/1037  Mana: 192/192  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 11  Silver: 87  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 111: `Harnessimp: goto 9515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Northern Market Square [Room 9515]
  You stand in one of the most heavily used parts of town. To the north lies
the Palace of New Thalos and the Casbah; east west and south of here the
busy market thrives with life.
Gord the Rogue stands here.
Curley GreenLeaf stands here.

<<20>>
```

</details>

### Step 112: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Northern Market Square [Room 9515]
  You stand in one of the most heavily used parts of town. To the north lies
the Palace of New Thalos and the Casbah; east west and south of here the
busy market thrives with life.
Gord the Rogue stands here.
Curley GreenLeaf stands here.

<<20>>
```

</details>

### Step 113: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9515:
North - Sultan's Walk (room 9518)
East  - The Northeastern Market Square (room 9516)
South - The Center of Market Square (room 9506)
West  - The Northwestern Market Square (room 9514)

<<20>>
```

</details>

### Step 114: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The Northern Market Square'
Area: 'New Thalos'
Vnum: 9515  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in one of the most heavily used parts of town. To the north lies
the Palace of New Thalos and the Casbah; east west and south of here the
busy market thrives with life.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9518.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 115: `Harnessimp: look curley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special.
Curley GreenLeaf is in excellent condition.

<<20>>
```

</details>

### Step 116: `Harnessimp: stat mob curley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle curley greenleaf
Vnum: 9541  Format: new  Race: human  Group: 0  Sex: male  Room: 9515
Count: 1  Killed: 0
Str: 19(19)  Int: 16(16)  Wis: 20(20)  Dex: 16(16)  Con: 18(18)
Hp: 576/576  Mana: 218/218  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 5  Silver: 352  Exp: 0
Armor: pierce: -85  bash: -85  slash: -85  magic: 35
Hit: 3  Dam: 11  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 3
Act: npc stay_area cleric warrior
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Curley GreenLeaf
Long  description: Curley GreenLeaf stands here.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 117: `Harnessimp: look gord`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special.
Gord is in excellent condition.

<<20>>
```

</details>

### Step 118: `Harnessimp: stat mob gord`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle gord
Vnum: 9538  Format: new  Race: human  Group: 0  Sex: male  Room: 9515
Count: 1  Killed: 0
Str: 18(18)  Int: 17(17)  Wis: 16(16)  Dex: 20(20)  Con: 18(18)
Hp: 524/524  Mana: 176/176  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -200  Gold: 3  Silver: 471  Exp: 0
Armor: pierce: -110  bash: -110  slash: -110  magic: 0
Hit: 2  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc scavenger stay_area thief warrior no_align
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: Gord
Long  description: Gord the Rogue stands here.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 119: `Harnessimp: goto 9516`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Northeastern Market Square [Room 9516]
  Pandemonium. Chaos. Madness. A few other choice words come to mind as you
gaze into this corner of the market. The vegetable stand seems quiet enough
so you have to assume the noise comes from the Butchery. You have to
think for a while before you muster the will to enter this shop.
The market continues to the south and west.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 120: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Northeastern Market Square [Room 9516]
  Pandemonium. Chaos. Madness. A few other choice words come to mind as you
gaze into this corner of the market. The vegetable stand seems quiet enough
so you have to assume the noise comes from the Butchery. You have to
think for a while before you muster the will to enter this shop.
The market continues to the south and west.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 121: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9516:
North - Vera's Veggies (room 9615)
East  - The Butchary (room 9622)
South - The Eastern Market Square (room 9517)
West  - The Northern Market Square (room 9515)

<<20>>
```

</details>

### Step 122: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The Northeastern Market Square'
Area: 'New Thalos'
Vnum: 9516  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Pandemonium. Chaos. Madness. A few other choice words come to mind as you
gaze into this corner of the market. The vegetable stand seems quiet enough
so you have to assume the noise comes from the Butchery. You have to
think for a while before you muster the will to enter this shop.
The market continues to the south and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9615.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9622.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 123: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 124: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9516
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1053/1053  Mana: 173/173  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 14  Silver: 334  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 3
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 125: `Harnessimp: goto 9517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Eastern Market Square [Room 9517]
  You stand in the market of New Thalos, the gem of the desert. The
market is the hub of the city; all trade and commerce of any significance is
carried on here. The market spreads out in all directions save east; here
Main Street heads for the eastern gate.
A nomad merchant looks you over.
A bodyguard stands here.
A bodyguard stands here.

<<20>>
```

</details>

### Step 126: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Eastern Market Square [Room 9517]
  You stand in the market of New Thalos, the gem of the desert. The
market is the hub of the city; all trade and commerce of any significance is
carried on here. The market spreads out in all directions save east; here
Main Street heads for the eastern gate.
A nomad merchant looks you over.
A bodyguard stands here.
A bodyguard stands here.

<<20>>
```

</details>

### Step 127: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9517:
North - The Northeastern Market Square (room 9516)
East  - East Main Street (room 9527)
South - The Southeastern Market Square (room 9507)
West  - The Center of Market Square (room 9506)
A nomad merchant leaves south.

<<20>>
```

</details>

### Step 128: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Eastern Market Square'
Area: 'New Thalos'
Vnum: 9517  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in the market of New Thalos, the gem of the desert. The
market is the hub of the city; all trade and commerce of any significance is
carried on here. The market spreads out in all directions save east; here
Main Street heads for the eastern gate.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9527.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 129: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 130: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9517
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 35  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 131: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 132: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9673
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 128/128  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 59  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.

<<20>>
```

</details>

### Step 133: `Harnessimp: goto 9518`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9518]
  This cobblestone road aides your journey through town. Traveling north will
take you by the palace and the Dancing Daemon Inn, and south will put you on
the market square.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 134: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9518]
  This cobblestone road aides your journey through town. Traveling north will
take you by the palace and the Dancing Daemon Inn, and south will put you on
the market square.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 135: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9518:
North - Sultan's Walk (room 9519)
South - The Northern Market Square (room 9515)

<<20>>
```

</details>

### Step 136: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Sultan's Walk'
Area: 'New Thalos'
Vnum: 9518  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cobblestone road aides your journey through town. Traveling north will
take you by the palace and the Dancing Daemon Inn, and south will put you on
the market square.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9519.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 137: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

The sultan's guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 138: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9518
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 139/139  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 34  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 139: `Harnessimp: goto 9519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9519]
  This part of the road travels between one of the sturdy walls of the
Palace and the Dancing Daemon. To the east you peer through a small
window into the Daemon, seeing many people dancing and drinking. After
you tend to your other chores you plan on visiting the Daemon.
The walk continues north and south from here.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 140: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9519]
  This part of the road travels between one of the sturdy walls of the
Palace and the Dancing Daemon. To the east you peer through a small
window into the Daemon, seeing many people dancing and drinking. After
you tend to your other chores you plan on visiting the Daemon.
The walk continues north and south from here.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 141: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9519:
North - Sultan's Walk (room 9520)
South - Sultan's Walk (room 9518)

<<20>>
```

</details>

### Step 142: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Sultan's Walk'
Area: 'New Thalos'
Vnum: 9519  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This part of the road travels between one of the sturdy walls of the
Palace and the Dancing Daemon. To the east you peer through a small
window into the Daemon, seeing many people dancing and drinking. After
you tend to your other chores you plan on visiting the Daemon.
The walk continues north and south from here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9518.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 143: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

The sultan's guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 144: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9519
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 138/138  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 34  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 145: `Harnessimp: goto 9520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9520]
  The road here between the palace and the Dancing Daemon Inn seems well
worn by the travel of horses, carts, and leather boots. From the west you
hear the faint sound of trumpets announcing the arrival of some duke or
duchess to the palace. Safe haven awaits you to the east in the halls
of the Daemon, and Sultan's Walk continues north and south.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 146: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9520]
  The road here between the palace and the Dancing Daemon Inn seems well
worn by the travel of horses, carts, and leather boots. From the west you
hear the faint sound of trumpets announcing the arrival of some duke or
duchess to the palace. Safe haven awaits you to the east in the halls
of the Daemon, and Sultan's Walk continues north and south.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 147: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9520:
North - Sultan's Walk (room 9521)
East  - The Entrance to the Dancing Daemon Inn (room 9500)
South - Sultan's Walk (room 9519)
West  - The Palace Gate (room 9658)

<<20>>
```

</details>

### Step 148: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Sultan's Walk'
Area: 'New Thalos'
Vnum: 9520  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The road here between the palace and the Dancing Daemon Inn seems well
worn by the travel of horses, carts, and leather boots. From the west you
hear the faint sound of trumpets announcing the arrival of some duke or
duchess to the palace. Safe haven awaits you to the east in the halls
of the Daemon, and Sultan's Walk continues north and south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9521.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9500.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9519.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9658.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 149: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

The sultan's guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 150: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9520
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 141/141  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 23  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 151: `Harnessimp: goto 9521`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9521]
  The main road north from the square continues here, surrounded by the walls
of the palace and the Daemon. To the north you see the heavily guarded gate
and can make out faint sounds of trade to the south.

<<20>>
```

</details>

### Step 152: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sultan's Walk [Room 9521]
  The main road north from the square continues here, surrounded by the walls
of the palace and the Daemon. To the north you see the heavily guarded gate
and can make out faint sounds of trade to the south.

<<20>>
```

</details>

### Step 153: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9521:
North - Inside the Northern Gate of New Thalos (room 9522)
South - Sultan's Walk (room 9520)

<<20>>
```

</details>

### Step 154: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Sultan's Walk'
Area: 'New Thalos'
Vnum: 9521  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The main road north from the square continues here, surrounded by the walls
of the palace and the Daemon. To the north you see the heavily guarded gate
and can make out faint sounds of trade to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9522.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 155: `Harnessimp: goto 9522`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the Northern Gate of New Thalos [Room 9522]
  Two large stone towers rise up to greet you with a massive iron gate
swinging between on ornately crafted hinges and emblazend with the crest of
New Thalos. The makers of this city spared no costs in rebuilding the
defenses of their home. Sultan's Walk runs to the south and the Casbah
stretches out east and west. To the north lay wilderness of the desert.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 156: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the Northern Gate of New Thalos [Room 9522]
  Two large stone towers rise up to greet you with a massive iron gate
swinging between on ornately crafted hinges and emblazend with the crest of
New Thalos. The makers of this city spared no costs in rebuilding the
defenses of their home. Sultan's Walk runs to the south and the Casbah
stretches out east and west. To the north lay wilderness of the desert.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 157: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9522:
East  - The Casbah (room 9549)
South - Sultan's Walk (room 9521)
West  - The Casbah (room 9548)

<<20>>
```

</details>

### Step 158: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Northern Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9522  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Two large stone towers rise up to greet you with a massive iron gate
swinging between on ornately crafted hinges and emblazend with the crest of
New Thalos. The makers of this city spared no costs in rebuilding the
defenses of their home. Sultan's Walk runs to the south and the Casbah
stretches out east and west. To the north lay wilderness of the desert.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9667.  Key: 9501.  Exit flags: 3.
Keyword: 'gate'.  Description: (none).
Door: 1.  To: 9549.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9521.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9548.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 159: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to defend the city.
The sultans guard is in excellent condition.

The sultans guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 160: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9562  Format: new  Race: human  Group: 0  Sex: male  Room: 9522
Count: 8  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 144/144  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 57  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultans guard
Long  description: A guard stands here, watching the gate.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 161: `Harnessimp: goto 9523`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Inside the West Gate of New Thalos [Room 9523]
  Two large stone towers embedded in the wall loom over you. The massive
iron gate, emblazoned with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city
spared no expense to protect their home.  Main street heads towards
the market eastward and the eastern road passes through the Sands of
Sorrow to your west. To the south lies the entrance of the warrior's guild.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 162: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Inside the West Gate of New Thalos [Room 9523]
  Two large stone towers embedded in the wall loom over you. The massive
iron gate, emblazoned with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city
spared no expense to protect their home.  Main street heads towards
the market eastward and the eastern road passes through the Sands of
Sorrow to your west. To the south lies the entrance of the warrior's guild.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 163: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9523:
East  - West Main Street (room 9524)
South - Entrance to the Guild of Warriors' (room 9626)

<<20>>
```

</details>

### Step 164: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Inside the West Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9523  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Two large stone towers embedded in the wall loom over you. The massive
iron gate, emblazoned with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city
spared no expense to protect their home.  Main street heads towards
the market eastward and the eastern road passes through the Sands of
Sorrow to your west. To the south lies the entrance of the warrior's guild.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9524.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9626.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9669.  Key: 9501.  Exit flags: 3.
Keyword: 'gate'.  Description: (none).

<<20>>
```

</details>

### Step 165: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to defend the city.
The sultans guard is in excellent condition.

The sultans guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 166: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9562  Format: new  Race: human  Group: 0  Sex: male  Room: 9523
Count: 8  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 143/143  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 62  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultans guard
Long  description: A guard stands here, watching the gate.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 167: `Harnessimp: goto 9524`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9524]
  This is the main road traveling though the city. To the south you hear
the hammering of the repair shop and to the north is the grassy field
known as the temple square. Main street continues east and west.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 168: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9524]
  This is the main road traveling though the city. To the south you hear
the hammering of the repair shop and to the north is the grassy field
known as the temple square. Main street continues east and west.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 169: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9524:
North - The Temple Square (room 9620)
East  - West Main Street (room 9525)
South - The Repair Shop (room 9627)
West  - Inside the West Gate of New Thalos (room 9523)

<<20>>
```

</details>

### Step 170: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'West Main Street'
Area: 'New Thalos'
Vnum: 9524  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the main road traveling though the city. To the south you hear
the hammering of the repair shop and to the north is the grassy field
known as the temple square. Main street continues east and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9620.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9525.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9627.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9523.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 171: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 172: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9524
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 88/88  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 10  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 173: `Harnessimp: goto 9525`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9525]
  A foreman stands stand here watching over two construction workers
fixing a pothole. The road here branches off north and south into
two alleys behind the stores of the market. The main street continues
east and west from here.
The foreman stands here screaming at the workers.
A construction worker steadily works here.
A construction worker steadily works here.

<<20>>
```

</details>

### Step 174: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9525]
  A foreman stands stand here watching over two construction workers
fixing a pothole. The road here branches off north and south into
two alleys behind the stores of the market. The main street continues
east and west from here.
The foreman stands here screaming at the workers.
A construction worker steadily works here.
A construction worker steadily works here.

<<20>>
```

</details>

### Step 175: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9525:
North - Too dark to tell (room 9571)
East  - West Main Street (room 9526)
South - Too dark to tell (room 9572)
West  - West Main Street (room 9524)

<<20>>
```

</details>

### Step 176: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'West Main Street'
Area: 'New Thalos'
Vnum: 9525  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A foreman stands stand here watching over two construction workers
fixing a pothole. The road here branches off north and south into
two alleys behind the stores of the market. The main street continues
east and west from here.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9571.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9526.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9572.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9524.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 177: `Harnessimp: look construction`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A large sweaty looking man doesn't even return your glance.
A construction worker is in excellent condition.

A construction worker is using:
<wielded>           a sledge hammer

<<20>>
```

</details>

### Step 178: `Harnessimp: stat mob construction`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle construction worker
Vnum: 9520  Format: new  Race: human  Group: 0  Sex: male  Room: 9525
Count: 2  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 127/127  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 10  Gold: 0  Silver: 24  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 24
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a construction worker
Long  description: A construction worker steadily works here.

<<20>>
```

</details>

### Step 179: `Harnessimp: look foreman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A worried working dwarf stands here constantly making notes in his
book and looking at his watch.
The foreman is in excellent condition.

The foreman is using:
<wielded>           (Humming) a fountain pen

<<20>>
```

</details>

### Step 180: `Harnessimp: stat mob foreman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle foreman man
Vnum: 9519  Format: new  Race: human  Group: 0  Sex: male  Room: 9525
Count: 1  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 224/224  Mana: 144/144  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 0  Gold: 1  Silver: 2  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the foreman
Long  description: The foreman stands here screaming at the workers.

<<20>>
```

</details>

### Step 181: `Harnessimp: goto 9526`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9526]
  You are strolling on the street between Nabil's Exotic Animals and the general
store. To the west you hear a roadcrew at work and to the East, the sounds of
commerce taking place.  The air is filled with the smell of gold and riches.
On the wall of the store is a poster.

<<20>>
```

</details>

### Step 182: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Main Street [Room 9526]
  You are strolling on the street between Nabil's Exotic Animals and the general
store. To the west you hear a roadcrew at work and to the East, the sounds of
commerce taking place.  The air is filled with the smell of gold and riches.
On the wall of the store is a poster.

<<20>>
```

</details>

### Step 183: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9526:
East  - The Western Market Square (room 9509)
West  - West Main Street (room 9525)

<<20>>
```

</details>

### Step 184: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'West Main Street'
Area: 'New Thalos'
Vnum: 9526  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are strolling on the street between Nabil's Exotic Animals and the general
store. To the west you hear a roadcrew at work and to the East, the sounds of
commerce taking place.  The air is filled with the smell of gold and riches.
On the wall of the store is a poster.
Extra description keywords: 'poster'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9525.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 185: `Harnessimp: goto 9527`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9527]
  Here on East Main, you smell the odor of freshly slaughtered meat and
hear the pounding of new metal from the armory.  The Square is to
the west and a junction is to the East.
A tourist stands here looking lost.

<<20>>
```

</details>

### Step 186: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9527]
  Here on East Main, you smell the odor of freshly slaughtered meat and
hear the pounding of new metal from the armory.  The Square is to
the west and a junction is to the East.
A tourist stands here looking lost.

<<20>>
```

</details>

### Step 187: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9527:
East  - East Main Street (room 9528)
West  - The Eastern Market Square (room 9517)

<<20>>
```

</details>

### Step 188: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'East Main Street'
Area: 'New Thalos'
Vnum: 9527  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here on East Main, you smell the odor of freshly slaughtered meat and
hear the pounding of new metal from the armory.  The Square is to
the west and a junction is to the East.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 189: `Harnessimp: look tourist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a small round japanese man, with a camera around his neck and
a nose guard. He's looking at a small road map that he seems to be holding
upside down.
A tourist is in excellent condition.

<<20>>
```

</details>

### Step 190: `Harnessimp: stat mob tourist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle tourist
Vnum: 9568  Format: new  Race: human  Group: 0  Sex: male  Room: 9527
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 59/59  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a tourist
Long  description: A tourist stands here looking lost.

<<20>>
```

</details>

### Step 191: `Harnessimp: goto 9528`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9528]
  You are on East Main Street.  To the North is the beginning of
Guildsman's Row.  To the South is a dark alley.  The road also
continues to the East. There is a small sign on a wire hanging
across the junction.
A tourist stands here looking lost.

<<20>>
```

</details>

### Step 192: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9528]
  You are on East Main Street.  To the North is the beginning of
Guildsman's Row.  To the South is a dark alley.  The road also
continues to the East. There is a small sign on a wire hanging
across the junction.
A tourist stands here looking lost.

<<20>>
```

</details>

### Step 193: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9528:
North - Guildsman's Row (room 9564)
East  - East Main Street (room 9529)
South - Too dark to tell (room 9565)
West  - East Main Street (room 9527)

<<20>>
```

</details>

### Step 194: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'East Main Street'
Area: 'New Thalos'
Vnum: 9528  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on East Main Street.  To the North is the beginning of
Guildsman's Row.  To the South is a dark alley.  The road also
continues to the East. There is a small sign on a wire hanging
across the junction.
Extra description keywords: 'sign'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9564.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9565.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9527.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 195: `Harnessimp: look tourist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a small round japanese man, with a camera around his neck and
a nose guard. He's looking at a small road map that he seems to be holding
upside down.
A tourist is in excellent condition.

<<20>>
```

</details>

### Step 196: `Harnessimp: stat mob tourist`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle tourist
Vnum: 9568  Format: new  Race: human  Group: 0  Sex: male  Room: 9528
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 53/53  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a tourist
Long  description: A tourist stands here looking lost.

<<20>>
```

</details>

### Step 197: `Harnessimp: goto 9529`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9529]
  As you walk by the mercenary guild a cold chill causes you to shiver
uncontrollably. You see some shady looking characters lurking about the
entrance to this house of 'helpful' people. Perhaps curiosity gets the
best of you, but you wonder what could be going on inside. To the north
you see the open doors of the apothecary shop where one may buy many
magical livations.
Main Street continues east and west from here.
A vulture circles above you.

<<20>>
```

</details>

### Step 198: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9529]
  As you walk by the mercenary guild a cold chill causes you to shiver
uncontrollably. You see some shady looking characters lurking about the
entrance to this house of 'helpful' people. Perhaps curiosity gets the
best of you, but you wonder what could be going on inside. To the north
you see the open doors of the apothecary shop where one may buy many
magical livations.
Main Street continues east and west from here.
A vulture circles above you.

<<20>>
```

</details>

### Step 199: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9529:
North - The Witch's Brew (room 9623)
East  - East Main Street (room 9530)
South - The Mercenary's Guild (room 9630)
West  - East Main Street (room 9528)

<<20>>
```

</details>

### Step 200: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'East Main Street'
Area: 'New Thalos'
Vnum: 9529  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
As you walk by the mercenary guild a cold chill causes you to shiver
uncontrollably. You see some shady looking characters lurking about the
entrance to this house of 'helpful' people. Perhaps curiosity gets the
best of you, but you wonder what could be going on inside. To the north
you see the open doors of the apothecary shop where one may buy many
magical livations.
Main Street continues east and west from here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9623.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9530.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9630.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 201: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 202: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9529
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 203: `Harnessimp: goto 9530`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9530]
  The Main street through eastern New Thalos begins here and heads westward
towards the marketplace. One of the main gates can be seen to the east, and
Braheem's Magic Shop awaits your business to the north.
A vulture circles above you.

<<20>>
```

</details>

### Step 204: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Main Street [Room 9530]
  The Main street through eastern New Thalos begins here and heads westward
towards the marketplace. One of the main gates can be seen to the east, and
Braheem's Magic Shop awaits your business to the north.
A vulture circles above you.

<<20>>
```

</details>

### Step 205: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9530:
North - Braheem's Magic Shop (room 9624)
East  - Inside the Eastern Gate of New Thalos (room 9531)
West  - East Main Street (room 9529)

<<20>>
```

</details>

### Step 206: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'East Main Street'
Area: 'New Thalos'
Vnum: 9530  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The Main street through eastern New Thalos begins here and heads westward
towards the marketplace. One of the main gates can be seen to the east, and
Braheem's Magic Shop awaits your business to the north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9624.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9531.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 207: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 208: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9530
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 31/31  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 209: `Harnessimp: goto 9531`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Inside the Eastern Gate of New Thalos [Room 9531]
  Two large stone towers imbedded in the wall loom over you. The massive
iron gate, emblazened with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city spared no
expense in protecting their home.  Main street heads towards the market
westward and the wilderness beckons from the east. To the north lies the
entrance to the mages' guild.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 210: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Inside the Eastern Gate of New Thalos [Room 9531]
  Two large stone towers imbedded in the wall loom over you. The massive
iron gate, emblazened with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city spared no
expense in protecting their home.  Main street heads towards the market
westward and the wilderness beckons from the east. To the north lies the
entrance to the mages' guild.
A guard stands here, watching the gate.
A guard stands here, watching the gate.

<<20>>
```

</details>

### Step 211: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9531:
North - Entrance to the Mage's Tower (room 9625)
West  - East Main Street (room 9530)

<<20>>
```

</details>

### Step 212: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Eastern Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9531  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Two large stone towers imbedded in the wall loom over you. The massive
iron gate, emblazened with the crest of New Thalos, swings easily on
four ornately crafted hinges. It is obvious the makers of this city spared no
expense in protecting their home.  Main street heads towards the market
westward and the wilderness beckons from the east. To the north lies the
entrance to the mages' guild.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9625.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9668.  Key: 9501.  Exit flags: 3.
Keyword: 'gate'.  Description: (none).
Door: 3.  To: 9530.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 213: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to defend the city.
The sultans guard is in excellent condition.

The sultans guard is using:
<worn on torso>     a suit of splintmail
<worn as shield>    a splinted shield

<<20>>
```

</details>

### Step 214: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9562  Format: new  Race: human  Group: 0  Sex: male  Room: 9531
Count: 8  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 147/147  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 44  Exp: 0
Armor: pierce: -9  bash: -9  slash: -9  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 53
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultans guard
Long  description: A guard stands here, watching the gate.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 215: `Harnessimp: goto 9532`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cassandra's Catch of the Day [Room 9532]
  Nothing in your life has prepared you for the odor which fills your lungs.
Not wanting to offend the beautiful shopkeeper you hold your tongue and
quietly look over her selection.
Cassandra stands proudly over her selection.

<<20>>
```

</details>

### Step 216: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cassandra's Catch of the Day [Room 9532]
  Nothing in your life has prepared you for the odor which fills your lungs.
Not wanting to offend the beautiful shopkeeper you hold your tongue and
quietly look over her selection.
Cassandra stands proudly over her selection.

<<20>>
```

</details>

### Step 217: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9532:
South - East Ishtar Drive (room 9541)

<<20>>
```

</details>

### Step 218: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Cassandra's Catch of the Day'
Area: 'New Thalos'
Vnum: 9532  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 56.
Description:
Nothing in your life has prepared you for the odor which fills your lungs.
Not wanting to offend the beautiful shopkeeper you hold your tongue and
quietly look over her selection.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9541.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 219: `Harnessimp: look cassandra`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a happy weather-worn face whose lines suggest many years on the
open sea. It is only through years of fishing that she is able to withstand
the smell that permeates the air.
Cassandra is in excellent condition.

<<20>>
```

</details>

### Step 220: `Harnessimp: stat mob cassandra`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cassandra
Vnum: 9518  Format: new  Race: human  Group: 0  Sex: female  Room: 9532
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 470/470  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 3  Silver: 391  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Cassandra
Long  description: Cassandra stands proudly over her selection.

<<20>>
```

</details>

### Step 221: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0     6 -- ] a mussel
[ 0    12 -- ] a salted herring

<<20>>
```

</details>

### Step 222: `Harnessimp: goto 9533`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9533]
  This is the warehouse district of New Thalos. Strong men walk back and
forth from the docks to the warehouse carrying large crates loading
and unloading the boats as they sail down the river. To the north is
one of the entrances of the warehouse and West Ishtar leads east.
A strong dockworker walks by moving crates.
A strong dockworker walks by moving crates.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 223: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9533]
  This is the warehouse district of New Thalos. Strong men walk back and
forth from the docks to the warehouse carrying large crates loading
and unloading the boats as they sail down the river. To the north is
one of the entrances of the warehouse and West Ishtar leads east.
A strong dockworker walks by moving crates.
A strong dockworker walks by moving crates.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 224: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9533:
North - Warehouse (room 9640)
East  - West Ishtar Drive (room 9534)

<<20>>
```

</details>

### Step 225: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'West Ishtar Drive'
Area: 'New Thalos'
Vnum: 9533  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the warehouse district of New Thalos. Strong men walk back and
forth from the docks to the warehouse carrying large crates loading
and unloading the boats as they sail down the river. To the north is
one of the entrances of the warehouse and West Ishtar leads east.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9640.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9534.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 226: `Harnessimp: look dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Although seemingly dull witted, this hulking mass carries the huge
crates from the boats like so many lilies.
The dockworker is in excellent condition.

<<20>>
```

</details>

### Step 227: `Harnessimp: stat mob dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dockworker
Vnum: 9536  Format: new  Race: human  Group: 0  Sex: male  Room: 9533
Count: 7  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 159/159  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 47  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dockworker
Long  description: A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 228: `Harnessimp: goto 9534`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9534]
  A few men walk by almost pushing you out of the way as they go about
their business of loading and unloading the boats. An entrance to the
huge warehouses of New Thalos is to the north and the Ishtar River
quietly flows by to the south. Ishtar Drive continues east and west.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 229: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9534]
  A few men walk by almost pushing you out of the way as they go about
their business of loading and unloading the boats. An entrance to the
huge warehouses of New Thalos is to the north and the Ishtar River
quietly flows by to the south. Ishtar Drive continues east and west.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 230: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9534:
North - Warehouse (room 9641)
East  - West Ishtar Drive (room 9535)
West  - West Ishtar Drive (room 9533)

<<20>>
```

</details>

### Step 231: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'West Ishtar Drive'
Area: 'New Thalos'
Vnum: 9534  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A few men walk by almost pushing you out of the way as they go about
their business of loading and unloading the boats. An entrance to the
huge warehouses of New Thalos is to the north and the Ishtar River
quietly flows by to the south. Ishtar Drive continues east and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9641.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9535.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9533.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 232: `Harnessimp: look dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Although seemingly dull witted, this hulking mass carries the huge
crates from the boats like so many lilies.
The dockworker is in excellent condition.

<<20>>
```

</details>

### Step 233: `Harnessimp: stat mob dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dockworker
Vnum: 9536  Format: new  Race: human  Group: 0  Sex: male  Room: 9534
Count: 7  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 170/170  Mana: 131/131  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dockworker
Long  description: A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 234: `Harnessimp: goto 9535`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9535]
  The cobblestone road is moist here, the trail of water heading down to
the boat ramp. Catching your balance as you start to slide on the slick
pavement you grab on to the handrail someone has conveniently placed here.
To the north is the Shipwright and Ishtar Drive continues east and west.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 235: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9535]
  The cobblestone road is moist here, the trail of water heading down to
the boat ramp. Catching your balance as you start to slide on the slick
pavement you grab on to the handrail someone has conveniently placed here.
To the north is the Shipwright and Ishtar Drive continues east and west.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 236: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9535:
North - Shipwright (room 9642)
East  - West Ishtar Drive (room 9536)
South - Boat Ramp (room 9543)
West  - West Ishtar Drive (room 9534)

<<20>>
```

</details>

### Step 237: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'West Ishtar Drive'
Area: 'New Thalos'
Vnum: 9535  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The cobblestone road is moist here, the trail of water heading down to
the boat ramp. Catching your balance as you start to slide on the slick
pavement you grab on to the handrail someone has conveniently placed here.
To the north is the Shipwright and Ishtar Drive continues east and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9642.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9536.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9543.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9534.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 238: `Harnessimp: look dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Although seemingly dull witted, this hulking mass carries the huge
crates from the boats like so many lilies.
The dockworker is in excellent condition.

<<20>>
```

</details>

### Step 239: `Harnessimp: stat mob dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dockworker
Vnum: 9536  Format: new  Race: human  Group: 0  Sex: male  Room: 9535
Count: 7  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 169/169  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 38  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dockworker
Long  description: A strong dockworker walks by moving crates.
The dockworker has arrived.

<<20>>
```

</details>

### Step 240: `Harnessimp: goto 9536`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9536]
  A cool breeze blows up off the river chilling the sweat otherwise present
on you skin. Orders and sometimes curses can be heard from the west
in the direction of the warehouses. The common square opens up to the east
and Ishtar Drive continues west.

<<20>>
```

</details>

### Step 241: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
West Ishtar Drive [Room 9536]
  A cool breeze blows up off the river chilling the sweat otherwise present
on you skin. Orders and sometimes curses can be heard from the west
in the direction of the warehouses. The common square opens up to the east
and Ishtar Drive continues west.

<<20>>
```

</details>

### Step 242: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9536:
East  - The Common Square (room 9510)
West  - West Ishtar Drive (room 9535)

<<20>>
```

</details>

### Step 243: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'West Ishtar Drive'
Area: 'New Thalos'
Vnum: 9536  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A cool breeze blows up off the river chilling the sweat otherwise present
on you skin. Orders and sometimes curses can be heard from the west
in the direction of the warehouses. The common square opens up to the east
and Ishtar Drive continues west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9510.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9535.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 244: `Harnessimp: goto 9537`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9537]
  Loud hammering and the sound of red hot iron cooling in water reaches
your ears as you stand in front of the blacksmith. A small boy runs up
to you with big eyes and as you return his gaze runs off down the road.
The common square can be seen to the west and Ishtar Drive continues
to the east.

<<20>>
```

</details>

### Step 245: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9537]
  Loud hammering and the sound of red hot iron cooling in water reaches
your ears as you stand in front of the blacksmith. A small boy runs up
to you with big eyes and as you return his gaze runs off down the road.
The common square can be seen to the west and Ishtar Drive continues
to the east.

<<20>>
```

</details>

### Step 246: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9537:
North - The Forge (room 9644)
East  - East Ishtar Drive (room 9539)
West  - The Common Square (room 9510)

<<20>>
```

</details>

### Step 247: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9537  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Loud hammering and the sound of red hot iron cooling in water reaches
your ears as you stand in front of the blacksmith. A small boy runs up
to you with big eyes and as you return his gaze runs off down the road.
The common square can be seen to the west and Ishtar Drive continues
to the east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9644.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9539.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9510.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 248: `Harnessimp: goto 9538`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9538]
  The wide road bordering the south of town continues to the east and
west here, bordered only by the hay-loft to the north and the Ishtar
River to the south.

<<20>>
```

</details>

### Step 249: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9538]
  The wide road bordering the south of town continues to the east and
west here, bordered only by the hay-loft to the north and the Ishtar
River to the south.

<<20>>
```

</details>

### Step 250: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9538:
East  - East Ishtar Drive (room 9540)
West  - East Ishtar Drive (room 9539)

<<20>>
```

</details>

### Step 251: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9538  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The wide road bordering the south of town continues to the east and
west here, bordered only by the hay-loft to the north and the Ishtar
River to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9540.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9539.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 252: `Harnessimp: goto 9539`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9539]
  Small clumps of hay strewn about the ground alerts you to the fact that
you have reached the stables. Arabian stallions as well as many other
fine breeds of horses can be purchased for a price. Ishtar road continues
east and west.

<<20>>
```

</details>

### Step 253: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9539]
  Small clumps of hay strewn about the ground alerts you to the fact that
you have reached the stables. Arabian stallions as well as many other
fine breeds of horses can be purchased for a price. Ishtar road continues
east and west.

<<20>>
```

</details>

### Step 254: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9539:
North - The Royal Stables (room 9645)
East  - East Ishtar Drive (room 9538)
West  - East Ishtar Drive (room 9537)

<<20>>
```

</details>

### Step 255: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9539  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Small clumps of hay strewn about the ground alerts you to the fact that
you have reached the stables. Arabian stallions as well as many other
fine breeds of horses can be purchased for a price. Ishtar road continues
east and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9645.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9538.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9537.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 256: `Harnessimp: goto 9540`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9540]
  Even in broad daylight, you can hardly see into the back alley that begins
here and heads north. Sounds of loud drunken folk and the occasional
screaming cat emenate from the direction. Luckily you have the choice of
going east or west down the drive as well.

<<20>>
```

</details>

### Step 257: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9540]
  Even in broad daylight, you can hardly see into the back alley that begins
here and heads north. Sounds of loud drunken folk and the occasional
screaming cat emenate from the direction. Luckily you have the choice of
going east or west down the drive as well.

<<20>>
```

</details>

### Step 258: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9540:
North - Too dark to tell (room 9568)
East  - East Ishtar Drive (room 9541)
West  - East Ishtar Drive (room 9538)

<<20>>
```

</details>

### Step 259: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9540  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Even in broad daylight, you can hardly see into the back alley that begins
here and heads north. Sounds of loud drunken folk and the occasional
screaming cat emenate from the direction. Luckily you have the choice of
going east or west down the drive as well.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9568.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see murky darkness.
Door: 1.  To: 9541.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9538.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 260: `Harnessimp: goto 9541`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9541]
  Your highly acute sense of smell reports you have reached the entrance
to the fish market. Although renowned for it fresh catches and
wide selection of aquarian delicacies you wonder how much longer you
can endure the smell! The Ishtar River flows alongside to the south
with the drive running alongside it east to west.

<<20>>
```

</details>

### Step 261: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9541]
  Your highly acute sense of smell reports you have reached the entrance
to the fish market. Although renowned for it fresh catches and
wide selection of aquarian delicacies you wonder how much longer you
can endure the smell! The Ishtar River flows alongside to the south
with the drive running alongside it east to west.

<<20>>
```

</details>

### Step 262: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9541:
North - Cassandra's Catch of the Day (room 9532)
East  - East Ishtar Drive (room 9542)
West  - East Ishtar Drive (room 9540)

<<20>>
```

</details>

### Step 263: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9541  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Your highly acute sense of smell reports you have reached the entrance
to the fish market. Although renowned for it fresh catches and
wide selection of aquarian delicacies you wonder how much longer you
can endure the smell! The Ishtar River flows alongside to the south
with the drive running alongside it east to west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9532.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9542.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9540.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 264: `Harnessimp: goto 9542`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9542]
  The sound of squawking gulls and the smell of rotting fish gives you a hint
of your location. The Ishtar River flows south of you, but looks crystal
clear, so it cannot be the source of this putrid smell. Looking north you
notice a small sign hanging over the dump.

<<20>>
```

</details>

### Step 265: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
East Ishtar Drive [Room 9542]
  The sound of squawking gulls and the smell of rotting fish gives you a hint
of your location. The Ishtar River flows south of you, but looks crystal
clear, so it cannot be the source of this putrid smell. Looking north you
notice a small sign hanging over the dump.

<<20>>
```

</details>

### Step 266: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9542:
North - The Dump (room 9647)
West  - East Ishtar Drive (room 9541)

<<20>>
```

</details>

### Step 267: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'East Ishtar Drive'
Area: 'New Thalos'
Vnum: 9542  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The sound of squawking gulls and the smell of rotting fish gives you a hint
of your location. The Ishtar River flows south of you, but looks crystal
clear, so it cannot be the source of this putrid smell. Looking north you
notice a small sign hanging over the dump.
Extra description keywords: 'sign'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9647.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9541.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 268: `Harnessimp: goto 9543`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Boat Ramp [Room 9543]
  This sloped slab of stone allows easy passage to and from the Ishtar.
Boats are moored to the docks here awaiting their masters to return from
the warehouses and the pubs. The waters of the Ishtar lap at your feet
to the south and Ishtar Drive is to the north.

<<20>>
```

</details>

### Step 269: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Boat Ramp [Room 9543]
  This sloped slab of stone allows easy passage to and from the Ishtar.
Boats are moored to the docks here awaiting their masters to return from
the warehouses and the pubs. The waters of the Ishtar lap at your feet
to the south and Ishtar Drive is to the north.

<<20>>
```

</details>

### Step 270: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9543:
North - West Ishtar Drive (room 9535)
South - Too dark to tell (room 9586)

<<20>>
```

</details>

### Step 271: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Boat Ramp'
Area: 'New Thalos'
Vnum: 9543  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This sloped slab of stone allows easy passage to and from the Ishtar.
Boats are moored to the docks here awaiting their masters to return from
the warehouses and the pubs. The waters of the Ishtar lap at your feet
to the south and Ishtar Drive is to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9535.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9586.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 272: `Harnessimp: look dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 273: `Harnessimp: stat mob dockworker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dockworker
Vnum: 9536  Format: new  Race: human  Group: 0  Sex: male  Room: 9535
Count: 7  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 161/161  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 87  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dockworker
Long  description: A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 274: `Harnessimp: goto 9544`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
West Casbah [Room 9544]
  The air takes on a somber note as you stand before the entrance to the
jailhouse of New Thalos. Hopefully you won't ever see this structure from
the inside. The northwest tower stands here with a spiral staircase
leading up. The avenue ends here, only exiting to the east.
A guard stands here, protecting the innocent.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 275: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
West Casbah [Room 9544]
  The air takes on a somber note as you stand before the entrance to the
jailhouse of New Thalos. Hopefully you won't ever see this structure from
the inside. The northwest tower stands here with a spiral staircase
leading up. The avenue ends here, only exiting to the east.
A guard stands here, protecting the innocent.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 276: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9544:
East  - West Casbah (room 9545)
South - Jail (room 9653)
Up    - North-West Tower (room 9659)

<<20>>
```

</details>

### Step 277: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'West Casbah'
Area: 'New Thalos'
Vnum: 9544  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The air takes on a somber note as you stand before the entrance to the
jailhouse of New Thalos. Hopefully you won't ever see this structure from
the inside. The northwest tower stands here with a spiral staircase
leading up. The avenue ends here, only exiting to the east.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9545.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9653.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9659.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 278: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 279: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9544
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1044/1044  Mana: 184/184  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 15  Silver: 113  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 280: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 281: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9544
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 23  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 282: `Harnessimp: goto 9545`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Casbah [Room 9545]
  You have almost reached the end of the avenue in this direction, the
number of guards in this part of town is nearly doubled. To the north
the familiar city wall protects you from the wilderness. Looking south
marble stairs rise towards the entrance of city hall surrounded by
massive white pillars. The avenue continues west and south from here.
A guard stands here, protecting the innocent.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 283: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
West Casbah [Room 9545]
  You have almost reached the end of the avenue in this direction, the
number of guards in this part of town is nearly doubled. To the north
the familiar city wall protects you from the wilderness. Looking south
marble stairs rise towards the entrance of city hall surrounded by
massive white pillars. The avenue continues west and south from here.
A guard stands here, protecting the innocent.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 284: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9545:
East  - The Casbah (room 9546)
South - City Hall (room 9654)
West  - West Casbah (room 9544)

<<20>>
```

</details>

### Step 285: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'West Casbah'
Area: 'New Thalos'
Vnum: 9545  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have almost reached the end of the avenue in this direction, the
number of guards in this part of town is nearly doubled. To the north
the familiar city wall protects you from the wilderness. Looking south
marble stairs rise towards the entrance of city hall surrounded by
massive white pillars. The avenue continues west and south from here.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9546.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9654.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9544.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 286: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 287: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9545
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1050/1050  Mana: 179/179  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 10  Silver: 787  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 8
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 288: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 289: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9545
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 142/142  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 22  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 290: `Harnessimp: goto 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9546]
  The wall of the palace curves south from here, a darkened alley runs along
it in that direction. West of here you see the steps of the city hall
and notice the increase in the number of guards. To the east the avenue
continues.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 291: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9546]
  The wall of the palace curves south from here, a darkened alley runs along
it in that direction. West of here you see the steps of the city hall
and notice the increase in the number of guards. To the east the avenue
continues.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 292: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9546:
East  - The Casbah (room 9547)
South - Alley (room 9558)
West  - West Casbah (room 9545)

<<20>>
```

</details>

### Step 293: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9546  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The wall of the palace curves south from here, a darkened alley runs along
it in that direction. West of here you see the steps of the city hall
and notice the increase in the number of guards. To the east the avenue
continues.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9547.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9558.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9545.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 294: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 295: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9546
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 145/145  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 24  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 296: `Harnessimp: goto 9547`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9547]
  As you travel down the road towards towards the city hall you look up
at the guards walking along the wall keeping watch. South of you stands
the great walls of the palace and the avenue goes east and west.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 297: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9547]
  As you travel down the road towards towards the city hall you look up
at the guards walking along the wall keeping watch. South of you stands
the great walls of the palace and the avenue goes east and west.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 298: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9547:
East  - The Casbah (room 9548)
West  - The Casbah (room 9546)

<<20>>
```

</details>

### Step 299: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9547  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
As you travel down the road towards towards the city hall you look up
at the guards walking along the wall keeping watch. South of you stands
the great walls of the palace and the avenue goes east and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9548.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9546.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 300: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 301: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9547
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 302: `Harnessimp: goto 9548`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9548]
  The cobblestone pavement runs along the north wall here. South of you
stand the great walls of the palace and the avenue goes east and west.

<<20>>
```

</details>

### Step 303: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9548]
  The cobblestone pavement runs along the north wall here. South of you
stand the great walls of the palace and the avenue goes east and west.

<<20>>
```

</details>

### Step 304: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9548:
East  - Inside the Northern Gate of New Thalos (room 9522)
West  - The Casbah (room 9547)

<<20>>
```

</details>

### Step 305: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9548  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The cobblestone pavement runs along the north wall here. South of you
stand the great walls of the palace and the avenue goes east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9522.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9547.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 306: `Harnessimp: goto 9549`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9549]
  The activity here is only slightly less than chaotic. Young boys run to
and fro with stern intent, and older gentleman swagger down the street
towards the library. To the west you can see the tall towers of the
northern gate, and the avenue continues east.

<<20>>
```

</details>

### Step 307: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9549]
  The activity here is only slightly less than chaotic. Young boys run to
and fro with stern intent, and older gentleman swagger down the street
towards the library. To the west you can see the tall towers of the
northern gate, and the avenue continues east.

<<20>>
```

</details>

### Step 308: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9549:
East  - The Casbah (room 9550)
West  - Inside the Northern Gate of New Thalos (room 9522)

<<20>>
```

</details>

### Step 309: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9549  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The activity here is only slightly less than chaotic. Young boys run to
and fro with stern intent, and older gentleman swagger down the street
towards the library. To the west you can see the tall towers of the
northern gate, and the avenue continues east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9550.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9522.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 310: `Harnessimp: goto 9550`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9550]
  Walking along the cobblestone path you feel secure with the walls of the
city towering over you. You hear the scraping sounds of metal on stone
and look up to see a large, strong guard looking out to the north. To the
east lies the intersection on Guildsman's Row and the northern gate is
a short walk to the west.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 311: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9550]
  Walking along the cobblestone path you feel secure with the walls of the
city towering over you. You hear the scraping sounds of metal on stone
and look up to see a large, strong guard looking out to the north. To the
east lies the intersection on Guildsman's Row and the northern gate is
a short walk to the west.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 312: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9550:
East  - The Casbah (room 9551)
West  - The Casbah (room 9549)

<<20>>
```

</details>

### Step 313: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9550  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Walking along the cobblestone path you feel secure with the walls of the
city towering over you. You hear the scraping sounds of metal on stone
and look up to see a large, strong guard looking out to the north. To the
east lies the intersection on Guildsman's Row and the northern gate is
a short walk to the west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9551.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9549.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 314: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 315: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9550
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1051/1051  Mana: 184/184  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 8  Silver: 696  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 7
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 316: `Harnessimp: goto 9551`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9551]
  The din of the guilds assaults your senses as you reach this intersection;
the sound of hammering, the smell of tanned leather, and the smoke rising
from the smithy all rush up to greet you. The avenue continues east and
west form here and the row leads south.

<<20>>
```

</details>

### Step 317: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9551]
  The din of the guilds assaults your senses as you reach this intersection;
the sound of hammering, the smell of tanned leather, and the smoke rising
from the smithy all rush up to greet you. The avenue continues east and
west form here and the row leads south.

<<20>>
```

</details>

### Step 318: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9551:
East  - The Casbah (room 9552)
South - Guildsman's Row (room 9560)
West  - The Casbah (room 9550)

<<20>>
```

</details>

### Step 319: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9551  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The din of the guilds assaults your senses as you reach this intersection;
the sound of hammering, the smell of tanned leather, and the smoke rising
from the smithy all rush up to greet you. The avenue continues east and
west form here and the row leads south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9552.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9560.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9550.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 320: `Harnessimp: goto 9552`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9552]
  You walk between the solid stone wall of the city and that of the Mason's
guild. Young children and their nannys walk around enjoying the safety
of the city. The avenue runs east and west from here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 321: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9552]
  You walk between the solid stone wall of the city and that of the Mason's
guild. Young children and their nannys walk around enjoying the safety
of the city. The avenue runs east and west from here.
An Elite Royal Guard stands here smiling happily.

<<20>>
```

</details>

### Step 322: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9552:
East  - The Casbah (room 9553)
West  - The Casbah (room 9551)

<<20>>
```

</details>

### Step 323: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9552  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk between the solid stone wall of the city and that of the Mason's
guild. Young children and their nannys walk around enjoying the safety
of the city. The avenue runs east and west from here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9553.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9551.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 324: `Harnessimp: look royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see one of the Royal Guards from Midgaard who seems to have gone
through some training.
The Royal Guard is in excellent condition.

<<20>>
```

</details>

### Step 325: `Harnessimp: stat mob royal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle royal guard elite
Vnum: 9582  Format: new  Race: human  Group: 0  Sex: male  Room: 9552
Count: 8  Killed: 0
Str: 19(19)  Int: 17(17)  Wis: 18(18)  Dex: 18(18)  Con: 19(19)
Hp: 1060/1060  Mana: 175/175  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 12  Silver: 399  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc stay_area wimpy warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Royal Guard
Long  description: An Elite Royal Guard stands here smiling happily.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 326: `Harnessimp: goto 9553`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9553]
  You have almost reached the end of the avenue in this direction. Walking
towards the north-east corner of the city you notice the population density
here is much less then the rest of the town. A few old men hobbling on
canes and young men intent on studies are the only travelers of the path
to the library on a regular basis. The avenue continues east and west from
here
A vulture circles above you.

<<20>>
```

</details>

### Step 327: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9553]
  You have almost reached the end of the avenue in this direction. Walking
towards the north-east corner of the city you notice the population density
here is much less then the rest of the town. A few old men hobbling on
canes and young men intent on studies are the only travelers of the path
to the library on a regular basis. The avenue continues east and west from
here
A vulture circles above you.

<<20>>
```

</details>

### Step 328: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9553:
East  - The Casbah (room 9554)
West  - The Casbah (room 9552)

<<20>>
```

</details>

### Step 329: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9553  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have almost reached the end of the avenue in this direction. Walking
towards the north-east corner of the city you notice the population density
here is much less then the rest of the town. A few old men hobbling on
canes and young men intent on studies are the only travelers of the path
to the library on a regular basis. The avenue continues east and west from
here
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9554.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9552.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 330: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 331: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9553
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 23/23  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 332: `Harnessimp: goto 9554`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9554]
  The avenue ends here, turning south to become Kali Row. Traveling in that
direction will take you to the library and the grand dance hall of the city.
The Northeast Tower of the wall is accessible here up a spiral staircase.

<<20>>
```

</details>

### Step 333: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Casbah [Room 9554]
  The avenue ends here, turning south to become Kali Row. Traveling in that
direction will take you to the library and the grand dance hall of the city.
The Northeast Tower of the wall is accessible here up a spiral staircase.

<<20>>
```

</details>

### Step 334: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9554:
South - Kali Row (room 9555)
West  - The Casbah (room 9553)
Up    - North-East Tower (room 9662)

<<20>>
```

</details>

### Step 335: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Casbah'
Area: 'New Thalos'
Vnum: 9554  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The avenue ends here, turning south to become Kali Row. Traveling in that
direction will take you to the library and the grand dance hall of the city.
The Northeast Tower of the wall is accessible here up a spiral staircase.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9555.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9553.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9662.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 336: `Harnessimp: goto 9555`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Kali Row [Room 9555]
  This is a small, newly added section of the town. The city's library
can be entered through the door to the west and The Casbah
begins it's journey a little ways north of here. The row and the
entrance to the dance hall is to the south.
An old man sits here playing chess.
An old man sits here playing chess.

<<20>>
```

</details>

### Step 337: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Kali Row [Room 9555]
  This is a small, newly added section of the town. The city's library
can be entered through the door to the west and The Casbah
begins it's journey a little ways north of here. The row and the
entrance to the dance hall is to the south.
An old man sits here playing chess.
An old man sits here playing chess.

<<20>>
```

</details>

### Step 338: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9555:
North - The Casbah (room 9554)
South - Kali Row (room 9556)
West  - The Library (room 9651)

<<20>>
```

</details>

### Step 339: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Kali Row'
Area: 'New Thalos'
Vnum: 9555  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a small, newly added section of the town. The city's library
can be entered through the door to the west and The Casbah
begins it's journey a little ways north of here. The row and the
entrance to the dance hall is to the south.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9554.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9556.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9651.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 340: `Harnessimp: look old`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He seems intent on winning.
The old man is in excellent condition.

The old man is using:
<wielded>           a chessboard

<<20>>
```

</details>

### Step 341: `Harnessimp: stat mob old`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle old man
Vnum: 9545  Format: new  Race: human  Group: 0  Sex: male  Room: 9555
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 52/52  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 200  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 10
Act: npc wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the old man
Long  description: An old man sits here playing chess.

<<20>>
```

</details>

### Step 342: `Harnessimp: goto 9556`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Kali Row [Room 9556]
  The short row ends abruptly here at the entrance to the dance hall of
New Thalos. The entrance to the hall is to the west and the row continues
northward.

<<20>>
```

</details>

### Step 343: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Kali Row [Room 9556]
  The short row ends abruptly here at the entrance to the dance hall of
New Thalos. The entrance to the hall is to the west and the row continues
northward.

<<20>>
```

</details>

### Step 344: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9556:
North - Kali Row (room 9555)
West  - The Dance Hall (room 9652)

<<20>>
```

</details>

### Step 345: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Kali Row'
Area: 'New Thalos'
Vnum: 9556  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The short row ends abruptly here at the entrance to the dance hall of
New Thalos. The entrance to the hall is to the west and the row continues
northward.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9555.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9652.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 346: `Harnessimp: goto 9557`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9557]
  The small passage continues north and south.

<<20>>
```

</details>

### Step 347: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9557]
  The small passage continues north and south.

<<20>>
```

</details>

### Step 348: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9557:
North - Too dark to tell (room 9578)
South - Too dark to tell (room 9580)

<<20>>
```

</details>

### Step 349: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9557  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9578.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9580.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 350: `Harnessimp: goto 9558`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9558]
  This is a dark alley running between the palace and city hall. Not a lot
here, unless you're partial to spiders and rats.

<<20>>
```

</details>

### Step 351: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9558]
  This is a dark alley running between the palace and city hall. Not a lot
here, unless you're partial to spiders and rats.

<<20>>
```

</details>

### Step 352: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9558:
North - The Casbah (room 9546)
South - Too dark to tell (room 9559)

<<20>>
```

</details>

### Step 353: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9558  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a dark alley running between the palace and city hall. Not a lot
here, unless you're partial to spiders and rats.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9546.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9559.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 354: `Harnessimp: goto 9559`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Alley [Room 9559]
  The alley ends here.

<<20>>
```

</details>

### Step 355: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Alley [Room 9559]
  The alley ends here.

<<20>>
```

</details>

### Step 356: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9559:
North - Alley (room 9558)

<<20>>
```

</details>

### Step 357: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9559  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
The alley ends here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9558.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9575.  Key: -1.  Exit flags: 3.
Keyword: 'manhole hole man'.  Description: You see a manhole covering an opening in the road.

<<20>>
```

</details>

### Step 358: `Harnessimp: goto 9560`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9560]
  This row is a hive of activity second only to the actual market
square itself. Along this row stands all the guilds of the working
class citizens of New Thalos;  here all the items sold in the square
are made. Along this particular stretch of the row lie the Bowyer/
Fletcher to the west and the Mason's to the east. The row leads
off to the south and East Casbah is to the north.

<<20>>
```

</details>

### Step 359: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9560]
  This row is a hive of activity second only to the actual market
square itself. Along this row stands all the guilds of the working
class citizens of New Thalos;  here all the items sold in the square
are made. Along this particular stretch of the row lie the Bowyer/
Fletcher to the west and the Mason's to the east. The row leads
off to the south and East Casbah is to the north.

<<20>>
```

</details>

### Step 360: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9560:
North - The Casbah (room 9551)
East  - The Mason's (room 9656)
South - Guildsman's Row (room 9561)
West  - The Boyer/Fletcher's (room 9655)

<<20>>
```

</details>

### Step 361: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Guildsman's Row'
Area: 'New Thalos'
Vnum: 9560  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This row is a hive of activity second only to the actual market
square itself. Along this row stands all the guilds of the working
class citizens of New Thalos;  here all the items sold in the square
are made. Along this particular stretch of the row lie the Bowyer/
Fletcher to the west and the Mason's to the east. The row leads
off to the south and East Casbah is to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9551.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9656.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9561.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9655.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 362: `Harnessimp: goto 9561`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9561]
  The guilds continue here, to the west is the Weaver's guild, and to the
east stands the Craftsman's Guild. The row of guilds continues north
and south from here.

<<20>>
```

</details>

### Step 363: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9561]
  The guilds continue here, to the west is the Weaver's guild, and to the
east stands the Craftsman's Guild. The row of guilds continues north
and south from here.

<<20>>
```

</details>

### Step 364: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9561:
North - Guildsman's Row (room 9560)
East  - The Craftsman's Guild (room 9607)
South - Guildsman's Row (room 9562)
West  - The Weaver's Guild (room 9606)

<<20>>
```

</details>

### Step 365: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Guildsman's Row'
Area: 'New Thalos'
Vnum: 9561  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The guilds continue here, to the west is the Weaver's guild, and to the
east stands the Craftsman's Guild. The row of guilds continues north
and south from here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9560.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9607.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9562.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9606.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 366: `Harnessimp: goto 9562`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9562]
  Only one guild offers its door to this stretch of the row; the Tanner's
Guild, to the west. To the east is a beautifully sculpted marble door
allowing entrance to the Museum of the Greater Gods. The row of
Guilds leads north and south.

<<20>>
```

</details>

### Step 367: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9562]
  Only one guild offers its door to this stretch of the row; the Tanner's
Guild, to the west. To the east is a beautifully sculpted marble door
allowing entrance to the Museum of the Greater Gods. The row of
Guilds leads north and south.

<<20>>
```

</details>

### Step 368: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9562:
North - Guildsman's Row (room 9561)
East  - The Museum of the Greater Gods (room 9611)
South - Guildsman's Row (room 9563)
West  - The Tanner's Guild (room 9664)

<<20>>
```

</details>

### Step 369: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Guildsman's Row'
Area: 'New Thalos'
Vnum: 9562  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Only one guild offers its door to this stretch of the row; the Tanner's
Guild, to the west. To the east is a beautifully sculpted marble door
allowing entrance to the Museum of the Greater Gods. The row of
Guilds leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9561.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9611.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9563.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9664.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 370: `Harnessimp: goto 9563`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9563]
  After the guilds were built the people of the city used some of the extra
space to erect a shrine to their patron saints. The result of this labor
became the Museum of the greater gods. You may enter the sacred hall to
the east.
A vulture circles above you.

<<20>>
```

</details>

### Step 371: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9563]
  After the guilds were built the people of the city used some of the extra
space to erect a shrine to their patron saints. The result of this labor
became the Museum of the greater gods. You may enter the sacred hall to
the east.
A vulture circles above you.

<<20>>
```

</details>

### Step 372: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9563:
North - Guildsman's Row (room 9562)
East  - The Museum of the Greater Gods (room 9616)
South - Guildsman's Row (room 9564)

<<20>>
```

</details>

### Step 373: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Guildsman's Row'
Area: 'New Thalos'
Vnum: 9563  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
After the guilds were built the people of the city used some of the extra
space to erect a shrine to their patron saints. The result of this labor
became the Museum of the greater gods. You may enter the sacred hall to
the east.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9562.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9616.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9564.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 374: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 375: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9563
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 27/27  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 376: `Harnessimp: goto 9564`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9564]
  This small cramped road is worn with travel as apprentices to the guilds
run merchandise from the guildhouses to the shops on market square. The
guildhouses lie to the north and Main street is to the south.

<<20>>
```

</details>

### Step 377: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guildsman's Row [Room 9564]
  This small cramped road is worn with travel as apprentices to the guilds
run merchandise from the guildhouses to the shops on market square. The
guildhouses lie to the north and Main street is to the south.

<<20>>
```

</details>

### Step 378: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9564:
North - Guildsman's Row (room 9563)
South - East Main Street (room 9528)

<<20>>
```

</details>

### Step 379: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Guildsman's Row'
Area: 'New Thalos'
Vnum: 9564  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small cramped road is worn with travel as apprentices to the guilds
run merchandise from the guildhouses to the shops on market square. The
guildhouses lie to the north and Main street is to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9563.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 380: `Harnessimp: goto 9565`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9565]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 381: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9565]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 382: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9565:
North - East Main Street (room 9528)
South - Too dark to tell (room 9566)

<<20>>
```

</details>

### Step 383: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9565  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9566.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 384: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small starved cat.
The alley cat is in excellent condition.

<<20>>
```

</details>

### Step 385: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9565
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 27/27  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 386: `Harnessimp: goto 9566`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley [Room 9566]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Fatima the Elven Invoker stands here.
Kareem the Dwarven Mercenary stands here.
Mustafah the Human Robber stands here.

<<20>>
```

</details>

### Step 387: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley [Room 9566]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Fatima the Elven Invoker stands here.
Kareem the Dwarven Mercenary stands here.
Mustafah the Human Robber stands here.

<<20>>
```

</details>

### Step 388: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9566:
North - Too dark to tell (room 9565)
East  - Too dark to tell (room 9567)
West  - Ye Old Leather Shoppe (room 9637)

<<20>>
```

</details>

### Step 389: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9566  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9565.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9567.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9637.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 390: `Harnessimp: look mustafah`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Mustafah is in excellent condition.

<<20>>
```

</details>

### Step 391: `Harnessimp: stat mob mustafah`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle mustafah
Vnum: 9530  Format: new  Race: human  Group: 0  Sex: male  Room: 9566
Count: 1  Killed: 0
Str: 10(10)  Int: 13(13)  Wis: 11(11)  Dex: 15(15)  Con: 11(11)
Hp: 81/81  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 70
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: Mustafah
Long  description: Mustafah the Human Robber stands here.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 392: `Harnessimp: look kareem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Kareem is in excellent condition.

<<20>>
```

</details>

### Step 393: `Harnessimp: stat mob kareem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle kareem
Vnum: 9532  Format: new  Race: human  Group: 0  Sex: male  Room: 9566
Count: 1  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 181/181  Mana: 127/127  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 65  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Kareem
Long  description: Kareem the Dwarven Mercenary stands here.

<<20>>
```

</details>

### Step 394: `Harnessimp: look fatima`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Fatima is in excellent condition.

<<20>>
```

</details>

### Step 395: `Harnessimp: stat mob fatima`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fatima
Vnum: 9531  Format: new  Race: human  Group: 0  Sex: male  Room: 9566
Count: 1  Killed: 0
Str: 10(10)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 12(12)
Hp: 105/105  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 31  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 70
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy mage no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Fatima
Long  description: Fatima the Elven Invoker stands here.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 396: `Harnessimp: look aziz`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 397: `Harnessimp: stat mob aziz`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle aziz
Vnum: 9529  Format: new  Race: human  Group: 0  Sex: male  Room: 9637
Count: 1  Killed: 0
Str: 11(11)  Int: 16(16)  Wis: 16(16)  Dex: 13(13)  Con: 12(12)
Hp: 130/130  Mana: 162/162  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: 0  Gold: 0  Silver: 81  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 60
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy cleric mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Aziz
Long  description: Aziz the Human Canon stands here.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 398: `Harnessimp: goto 9567`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9567]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 399: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9567]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 400: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9567:
East  - Smuggler's Inn (room 9638)
South - Too dark to tell (room 9568)
West  - Too dark to tell (room 9566)

<<20>>
```

</details>

### Step 401: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9567  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9638.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9568.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9566.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 402: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small starved cat.
The alley cat is in excellent condition.

<<20>>
```

</details>

### Step 403: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9567
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 29/29  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 404: `Harnessimp: goto 9568`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley [Room 9568]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A skinny kid wanders around.
A skinny kid wanders around.
A skinny kid wanders around.

<<20>>
```

</details>

### Step 405: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Alley [Room 9568]
  Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
A skinny kid wanders around.
A skinny kid wanders around.
A skinny kid wanders around.

<<20>>
```

</details>

### Step 406: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9568:
North - Too dark to tell (room 9567)
South - East Ishtar Drive (room 9540)

<<20>>
```

</details>

### Step 407: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9568  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Even with your light you cannot seem to penetrate the magical cloak of
darkness covering this alley.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9567.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9540.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 408: `Harnessimp: look kid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This small child sees you looking at him and quickly looks away.
The skinny kid is in excellent condition.

<<20>>
```

</details>

### Step 409: `Harnessimp: stat mob kid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle kid thief
Vnum: 9535  Format: new  Race: human  Group: 0  Sex: male  Room: 9568
Count: 3  Killed: 0
Str: 10(10)  Int: 13(13)  Wis: 11(11)  Dex: 15(15)  Con: 11(11)
Hp: 84/84  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 100  Gold: 0  Silver: 15  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 70
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: the skinny kid
Long  description: A skinny kid wanders around.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 410: `Harnessimp: goto 9569`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9569]
  This is a tiny corner in the alley.  The temple walls are North and West.
You notice a fair amount of footprints to the east.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 411: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9569]
  This is a tiny corner in the alley.  The temple walls are North and West.
You notice a fair amount of footprints to the east.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 412: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9569:
East  - Too dark to tell (room 9570)
South - Too dark to tell (room 9571)

<<20>>
```

</details>

### Step 413: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9569  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
This is a tiny corner in the alley.  The temple walls are North and West.
You notice a fair amount of footprints to the east.
Extra description keywords: 'footprint'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9570.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9571.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 414: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small starved cat.
The alley cat is in excellent condition.

<<20>>
```

</details>

### Step 415: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9569
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 31/31  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 416: `Harnessimp: goto 9570`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9570]
  This is a dead end to the tiny alley.  There is an unusual amount of wear
appearent on the ground.

<<20>>
```

</details>

### Step 417: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9570]
  This is a dead end to the tiny alley.  There is an unusual amount of wear
appearent on the ground.

<<20>>
```

</details>

### Step 418: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9570:
West  - Too dark to tell (room 9569)

<<20>>
```

</details>

### Step 419: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9570  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
This is a dead end to the tiny alley.  There is an unusual amount of wear
appearent on the ground.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9569.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9578.  Key: -1.  Exit flags: 3.
Keyword: 'manhole man hole'.  Description: You see a small iron circle imbedded in the ground.

<<20>>
```

</details>

### Step 420: `Harnessimp: goto 9571`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9571]
  You are in a tiny ally between the temple and Nabil's Exotic Animals. You hear
some shouting and general roadwork to the south.  The ground is rough and
in need of repair.  In the road is a small pothole.

<<20>>
```

</details>

### Step 421: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Alley [Room 9571]
  You are in a tiny ally between the temple and Nabil's Exotic Animals. You hear
some shouting and general roadwork to the south.  The ground is rough and
in need of repair.  In the road is a small pothole.

<<20>>
```

</details>

### Step 422: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9571:
North - Too dark to tell (room 9569)
South - West Main Street (room 9525)

<<20>>
```

</details>

### Step 423: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9571  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are in a tiny ally between the temple and Nabil's Exotic Animals. You hear
some shouting and general roadwork to the south.  The ground is rough and
in need of repair.  In the road is a small pothole.
Extra description keywords: 'pothole'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9569.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9525.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 424: `Harnessimp: goto 9572`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9572]
  You are on a small alley between the repair shop and the general store.
Nothing much here but small rodents and dust.

<<20>>
```

</details>

### Step 425: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9572]
  You are on a small alley between the repair shop and the general store.
Nothing much here but small rodents and dust.

<<20>>
```

</details>

### Step 426: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9572:
North - West Main Street (room 9525)
South - Too dark to tell (room 9573)

<<20>>
```

</details>

### Step 427: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9572  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are on a small alley between the repair shop and the general store.
Nothing much here but small rodents and dust.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9525.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9573.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 428: `Harnessimp: goto 9573`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9573]
  This is a small corner in the alley behind the warehouses and the guild
of warrior's. You notice  some small scrapings to the west.

<<20>>
```

</details>

### Step 429: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9573]
  This is a small corner in the alley behind the warehouses and the guild
of warrior's. You notice  some small scrapings to the west.

<<20>>
```

</details>

### Step 430: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9573:
North - Too dark to tell (room 9572)
East  - Too dark to tell (room 9574)

<<20>>
```

</details>

### Step 431: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9573  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
This is a small corner in the alley behind the warehouses and the guild
of warrior's. You notice  some small scrapings to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9572.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9574.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 432: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 433: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9669
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 434: `Harnessimp: goto 9574`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9574]
  The alley ends here as do the footprints you had noticed earlier.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 435: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Alley [Room 9574]
  The alley ends here as do the footprints you had noticed earlier.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 436: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9574:
West  - Too dark to tell (room 9573)

<<20>>
```

</details>

### Step 437: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Alley'
Area: 'New Thalos'
Vnum: 9574  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
The alley ends here as do the footprints you had noticed earlier.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9573.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9581.  Key: -1.  Exit flags: 3.
Keyword: 'manhole man hole'.  Description: You see a small round iron plate set in the ground.

<<20>>
```

</details>

### Step 438: `Harnessimp: goto 9575`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9575]
  You are in a small underground passage beneath the city. You see a small
glint of light from above and the passage continues south.

<<20>>
```

</details>

### Step 439: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9575]
  You are in a small underground passage beneath the city. You see a small
glint of light from above and the passage continues south.

<<20>>
```

</details>

### Step 440: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9575:
South - Too dark to tell (room 9576)

<<20>>
```

</details>

### Step 441: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9575  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small underground passage beneath the city. You see a small
glint of light from above and the passage continues south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9576.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9559.  Key: -1.  Exit flags: 3.
Keyword: 'man hole manhole'.  Description: (none).

<<20>>
```

</details>

### Step 442: `Harnessimp: goto 9576`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9576]
  The passage continues north and south.

<<20>>
```

</details>

### Step 443: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9576]
  The passage continues north and south.

<<20>>
```

</details>

### Step 444: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9576:
North - Too dark to tell (room 9575)
South - Too dark to tell (room 9577)

<<20>>
```

</details>

### Step 445: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9576  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The passage continues north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9575.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9577.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 446: `Harnessimp: goto 9577`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9577]
  The tunnel branches here going north, east, and west.

<<20>>
```

</details>

### Step 447: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9577]
  The tunnel branches here going north, east, and west.

<<20>>
```

</details>

### Step 448: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9577:
North - Too dark to tell (room 9576)
East  - Too dark to tell (room 9578)
West  - Too dark to tell (room 9579)

<<20>>
```

</details>

### Step 449: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9577  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel branches here going north, east, and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9576.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9578.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9579.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 450: `Harnessimp: goto 9578`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9578]
  The alley turns again here and heads south and west. You notice a small
glint of light from above.

<<20>>
```

</details>

### Step 451: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9578]
  The alley turns again here and heads south and west. You notice a small
glint of light from above.

<<20>>
```

</details>

### Step 452: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9578:
South - Too dark to tell (room 9557)
West  - Too dark to tell (room 9577)

<<20>>
```

</details>

### Step 453: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9578  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The alley turns again here and heads south and west. You notice a small
glint of light from above.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9557.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9577.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9570.  Key: -1.  Exit flags: 3.
Keyword: 'manhole man hole'.  Description: (none).

<<20>>
```

</details>

### Step 454: `Harnessimp: goto 9579`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Underground [Room 9579]
  The passage ends here and you hear some low chanting from the west.
You also notice the clearing of dust on the ground but can't seem to
find any door in that direction.

<<20>>
```

</details>

### Step 455: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Underground [Room 9579]
  The passage ends here and you hear some low chanting from the west.
You also notice the clearing of dust on the ground but can't seem to
find any door in that direction.

<<20>>
```

</details>

### Step 456: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9579:
East  - Too dark to tell (room 9577)

<<20>>
```

</details>

### Step 457: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9579  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The passage ends here and you hear some low chanting from the west.
You also notice the clearing of dust on the ground but can't seem to
find any door in that direction.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9577.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 458: `Harnessimp: goto 9580`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9580]
  The small passage continues north and south from here.

<<20>>
```

</details>

### Step 459: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9580]
  The small passage continues north and south from here.

<<20>>
```

</details>

### Step 460: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9580:
North - Too dark to tell (room 9557)
South - Too dark to tell (room 9581)

<<20>>
```

</details>

### Step 461: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9580  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues north and south from here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9557.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9581.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 462: `Harnessimp: goto 9581`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9581]
  The small passage heads north and east from here. You here the sounds
of the city above you.

<<20>>
```

</details>

### Step 463: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9581]
  The small passage heads north and east from here. You here the sounds
of the city above you.

<<20>>
```

</details>

### Step 464: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9581:
North - Too dark to tell (room 9580)
East  - Too dark to tell (room 9582)

<<20>>
```

</details>

### Step 465: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9581  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage heads north and east from here. You here the sounds
of the city above you.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9580.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9582.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9574.  Key: -1.  Exit flags: 3.
Keyword: 'manhole man hole'.  Description: (none).

<<20>>
```

</details>

### Step 466: `Harnessimp: goto 9582`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9582]
  The tunnel continues you west and east. Hopefully you have a good sense
of direction.

<<20>>
```

</details>

### Step 467: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Underground [Room 9582]
  The tunnel continues you west and east. Hopefully you have a good sense
of direction.

<<20>>
```

</details>

### Step 468: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9582:
East  - Too dark to tell (room 9592)
West  - Too dark to tell (room 9581)

<<20>>
```

</details>

### Step 469: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9582  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel continues you west and east. Hopefully you have a good sense
of direction.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9592.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9581.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 470: `Harnessimp: goto 9583`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9583]
  High above you on the top of the city wall guards look down to see if you
wish to exit the city via water. To do so they must open the iron grating
in front of you from above. The horrid smell of the dump wafts down from
the shore.

<<20>>
```

</details>

### Step 471: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9583]
  High above you on the top of the city wall guards look down to see if you
wish to exit the city via water. To do so they must open the iron grating
in front of you from above. The horrid smell of the dump wafts down from
the shore.

<<20>>
```

</details>

### Step 472: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9583:
East  - Too dark to tell (room 9724)
West  - Too dark to tell (room 9584)

<<20>>
```

</details>

### Step 473: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9583  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
High above you on the top of the city wall guards look down to see if you
wish to exit the city via water. To do so they must open the iron grating
in front of you from above. The horrid smell of the dump wafts down from
the shore.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9584.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 474: `Harnessimp: goto 9584`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9584]
  The gentle flow of the river carries you eastward;  looking up you see
couples strolling along the road. To the west you see the southern
bridge and to the east you see the iron grating protecting the city from
unwanted guests.

<<20>>
```

</details>

### Step 475: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9584]
  The gentle flow of the river carries you eastward;  looking up you see
couples strolling along the road. To the west you see the southern
bridge and to the east you see the iron grating protecting the city from
unwanted guests.

<<20>>
```

</details>

### Step 476: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9584:
East  - Too dark to tell (room 9583)
West  - Too dark to tell (room 9585)

<<20>>
```

</details>

### Step 477: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9584  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The gentle flow of the river carries you eastward;  looking up you see
couples strolling along the road. To the west you see the southern
bridge and to the east you see the iron grating protecting the city from
unwanted guests.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9583.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9585.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 478: `Harnessimp: goto 9585`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9585]
  You hear your voice echo as you float under the bridge above. The city
construction crews have just recently finished the small ladder giving
common-folk easy access to the river.  From here, the river flows east and
west.

<<20>>
```

</details>

### Step 479: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9585]
  You hear your voice echo as you float under the bridge above. The city
construction crews have just recently finished the small ladder giving
common-folk easy access to the river.  From here, the river flows east and
west.

<<20>>
```

</details>

### Step 480: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9585:
East  - Too dark to tell (room 9584)
West  - Too dark to tell (room 9586)
Up    - The Southern Bridge (room 9512)

<<20>>
```

</details>

### Step 481: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9585  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You hear your voice echo as you float under the bridge above. The city
construction crews have just recently finished the small ladder giving
common-folk easy access to the river.  From here, the river flows east and
west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9584.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9586.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9512.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 482: `Harnessimp: goto 9586`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9586]
  This part of the river seems alive with activity. Boats moored to the
docks near the ramp north of here make navigation a bit more trying.
As the river flows eastward you can see the southern bridge in that
direction.

<<20>>
```

</details>

### Step 483: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9586]
  This part of the river seems alive with activity. Boats moored to the
docks near the ramp north of here make navigation a bit more trying.
As the river flows eastward you can see the southern bridge in that
direction.

<<20>>
```

</details>

### Step 484: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9586:
North - Boat Ramp (room 9543)
East  - Too dark to tell (room 9585)
West  - Too dark to tell (room 9587)

<<20>>
```

</details>

### Step 485: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9586  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This part of the river seems alive with activity. Boats moored to the
docks near the ramp north of here make navigation a bit more trying.
As the river flows eastward you can see the southern bridge in that
direction.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9543.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9585.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9587.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 486: `Harnessimp: goto 9587`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9587]
  The river flows through a huge iron grating from the wilderness through
the city. Strong guards above await word to open the portal
should any citizen require exit or entry.

<<20>>
```

</details>

### Step 487: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9587]
  The river flows through a huge iron grating from the wilderness through
the city. Strong guards above await word to open the portal
should any citizen require exit or entry.

<<20>>
```

</details>

### Step 488: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9587:
East  - Too dark to tell (room 9586)
West  - Too dark to tell (room 9723)

<<20>>
```

</details>

### Step 489: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9587  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows through a huge iron grating from the wilderness through
the city. Strong guards above await word to open the portal
should any citizen require exit or entry.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9586.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 490: `Harnessimp: goto 9588`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9588]
  You seem to have stumbled into a small hand made passage. The wall to
the west  doesn't look quite right but searching it reveals no secret
doors. The only exit it seems is east.

<<20>>
```

</details>

### Step 491: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9588]
  You seem to have stumbled into a small hand made passage. The wall to
the west  doesn't look quite right but searching it reveals no secret
doors. The only exit it seems is east.

<<20>>
```

</details>

### Step 492: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9588:
East  - Too dark to tell (room 9589)

<<20>>
```

</details>

### Step 493: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Dark Passage'
Area: 'New Thalos'
Vnum: 9588  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You seem to have stumbled into a small hand made passage. The wall to
the west  doesn't look quite right but searching it reveals no secret
doors. The only exit it seems is east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9589.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 494: `Harnessimp: goto 9589`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9589]
  The small passage continues east and west from here. Again you notice
something peculiar about the wall, this time to the north, but you
fail to find any secret doors. Voices can be faintly heard from the north.

<<20>>
```

</details>

### Step 495: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9589]
  The small passage continues east and west from here. Again you notice
something peculiar about the wall, this time to the north, but you
fail to find any secret doors. Voices can be faintly heard from the north.

<<20>>
```

</details>

### Step 496: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9589:
East  - Too dark to tell (room 9590)
West  - Too dark to tell (room 9588)

<<20>>
```

</details>

### Step 497: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Dark Passage'
Area: 'New Thalos'
Vnum: 9589  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues east and west from here. Again you notice
something peculiar about the wall, this time to the north, but you
fail to find any secret doors. Voices can be faintly heard from the north.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9590.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9588.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 498: `Harnessimp: goto 9590`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9590]
  The small passage continues west and east from here.

<<20>>
```

</details>

### Step 499: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9590]
  The small passage continues west and east from here.

<<20>>
```

</details>

### Step 500: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9590:
East  - Too dark to tell (room 9591)
West  - Too dark to tell (room 9589)

<<20>>
```

</details>

### Step 501: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Dark Passage'
Area: 'New Thalos'
Vnum: 9590  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east from here.
Extra description keywords: 'boulder'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9591.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9589.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 502: `Harnessimp: goto 9591`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9591]
  The small passage ends here for no apparent reason. Looking around you
find a small ladder half buried in the dirt. setting it up you find a
trap door in the ceiling. The passage continues west from here.

<<20>>
```

</details>

### Step 503: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark Passage [Room 9591]
  The small passage ends here for no apparent reason. Looking around you
find a small ladder half buried in the dirt. setting it up you find a
trap door in the ceiling. The passage continues west from here.

<<20>>
```

</details>

### Step 504: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9591:
West  - Too dark to tell (room 9590)
Up    - Too dark to tell (room 9670)

<<20>>
```

</details>

### Step 505: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Dark Passage'
Area: 'New Thalos'
Vnum: 9591  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage ends here for no apparent reason. Looking around you
find a small ladder half buried in the dirt. setting it up you find a
trap door in the ceiling. The passage continues west from here.
Extra description keywords: 'fire'.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9590.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9670.  Key: -1.  Exit flags: 1.
Keyword: 'secret'.  Description: (none).

<<20>>
```

</details>

### Step 506: `Harnessimp: goto 9592`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9592]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 507: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9592]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 508: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9592:
East  - Too dark to tell (room 9593)
West  - Too dark to tell (room 9582)

<<20>>
```

</details>

### Step 509: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9592  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east.
Extra description keywords: 'cloud'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9593.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9582.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 510: `Harnessimp: goto 9593`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9593]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 511: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9593]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 512: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9593:
East  - Too dark to tell (room 9600)
West  - Too dark to tell (room 9592)

<<20>>
```

</details>

### Step 513: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9593  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9600.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9592.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 514: `Harnessimp: goto 9594`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Common Room of the Clan MacCleod [Room 9594]
  You have entered a large hall with passages leading off in all directions.
A large table dominates the center of this hall with many chairs were
the clan gathers for feasting, merriment, and meetings. On the walls
hang large tapestries paying homage to their leader Conner MacCleod.

<<20>>
```

</details>

### Step 515: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Common Room of the Clan MacCleod [Room 9594]
  You have entered a large hall with passages leading off in all directions.
A large table dominates the center of this hall with many chairs were
the clan gathers for feasting, merriment, and meetings. On the walls
hang large tapestries paying homage to their leader Conner MacCleod.

<<20>>
```

</details>

### Step 516: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9594:
North - Inside the Castle of Clan MacCleod (room 9599)
East  - Ice's Room (room 9596)
West  - Naazgul's Room (room 9597)
Up    - Zippoii's Room (room 9595)
Down  - Tank's Room (room 9598)

<<20>>
```

</details>

### Step 517: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'Common Room of the Clan MacCleod'
Area: 'New Thalos'
Vnum: 9594  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 40.
Description:
You have entered a large hall with passages leading off in all directions.
A large table dominates the center of this hall with many chairs were
the clan gathers for feasting, merriment, and meetings. On the walls
hang large tapestries paying homage to their leader Conner MacCleod.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9599.  Key: -1.  Exit flags: 1.
Keyword: 'iron gate'.  Description: (none).
Door: 1.  To: 9596.  Key: -1.  Exit flags: 1.
Keyword: 'door east'.  Description: (none).
Door: 2.  To: 6100.  Key: 7901.  Exit flags: 39.
Keyword: 'drawbridge draw bridge door'.  Description: (none).
Door: 3.  To: 9597.  Key: -1.  Exit flags: 1.
Keyword: 'door west'.  Description: (none).
Door: 4.  To: 9595.  Key: -1.  Exit flags: 1.
Keyword: 'door up'.  Description: (none).
Door: 5.  To: 9598.  Key: -1.  Exit flags: 1.
Keyword: 'door down'.  Description: (none).

<<20>>
```

</details>

### Step 518: `Harnessimp: goto 9595`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Zippoii's Room [Room 9595]
  Climbing up the staircase you enter the hovel of a curious mage. A small
uncomfortable looking bed rests in the corner, surrounded by ancient
tomes. On the worn desk next to the window candles burn low, casting
strange shadows on the walls. The only noticeable decor is the mounted
head of the Demi-Lich.

<<20>>
```

</details>

### Step 519: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Zippoii's Room [Room 9595]
  Climbing up the staircase you enter the hovel of a curious mage. A small
uncomfortable looking bed rests in the corner, surrounded by ancient
tomes. On the worn desk next to the window candles burn low, casting
strange shadows on the walls. The only noticeable decor is the mounted
head of the Demi-Lich.

<<20>>
```

</details>

### Step 520: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9595:
Down  - Common Room of the Clan MacCleod (room 9594)

<<20>>
```

</details>

### Step 521: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Zippoii's Room'
Area: 'New Thalos'
Vnum: 9595  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
Climbing up the staircase you enter the hovel of a curious mage. A small
uncomfortable looking bed rests in the corner, surrounded by ancient
tomes. On the worn desk next to the window candles burn low, casting
strange shadows on the walls. The only noticeable decor is the mounted
head of the Demi-Lich.
Characters: harnessimp.
Objects:   .
Door: 5.  To: 9594.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 522: `Harnessimp: goto 9596`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Ice's Room [Room 9596]
  Brrrrrr, it's COLD in here. Must be 30 below. It would seem the cleric
Ice lives up to his name. Healing herbs and other such things line
the walls in racks, holy symbols and pictures cover the walls, and
the smiley face button stuck on his bedpost tells you he'll probably
help you out all he can. As you turn to leave the room the mounted head
of Kalas stares past you into emptiness.

<<20>>
```

</details>

### Step 523: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Ice's Room [Room 9596]
  Brrrrrr, it's COLD in here. Must be 30 below. It would seem the cleric
Ice lives up to his name. Healing herbs and other such things line
the walls in racks, holy symbols and pictures cover the walls, and
the smiley face button stuck on his bedpost tells you he'll probably
help you out all he can. As you turn to leave the room the mounted head
of Kalas stares past you into emptiness.

<<20>>
```

</details>

### Step 524: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9596:
West  - Common Room of the Clan MacCleod (room 9594)

<<20>>
```

</details>

### Step 525: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Ice's Room'
Area: 'New Thalos'
Vnum: 9596  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
Brrrrrr, it's COLD in here. Must be 30 below. It would seem the cleric
Ice lives up to his name. Healing herbs and other such things line
the walls in racks, holy symbols and pictures cover the walls, and
the smiley face button stuck on his bedpost tells you he'll probably
help you out all he can. As you turn to leave the room the mounted head
of Kalas stares past you into emptiness.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9594.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 526: `Harnessimp: goto 9597`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Naazgul's Room [Room 9597]
  Three Rings for the Elven-kings under the sky,
  Seven for the Dwarf-lords in their halls of stone,
Nine for Mortal Men doomed to die,
  One for the Dark Lord on his Dark Throne
In the Land of Mordor where Shadows lie.
  One ring to rule them all, One ring to find them,
  One ring to bring them all and in the darkness bind them
In the Land of Mordor where the Shadows lie.

If I have to explain, you wouldn't understand.

<<20>>
```

</details>

### Step 527: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Naazgul's Room [Room 9597]
  Three Rings for the Elven-kings under the sky,
  Seven for the Dwarf-lords in their halls of stone,
Nine for Mortal Men doomed to die,
  One for the Dark Lord on his Dark Throne
In the Land of Mordor where Shadows lie.
  One ring to rule them all, One ring to find them,
  One ring to bring them all and in the darkness bind them
In the Land of Mordor where the Shadows lie.

If I have to explain, you wouldn't understand.

<<20>>
```

</details>

### Step 528: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9597:
North - Saska's Library (room 9710)
East  - Common Room of the Clan MacCleod (room 9594)

<<20>>
```

</details>

### Step 529: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Naazgul's Room'
Area: 'New Thalos'
Vnum: 9597  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
Three Rings for the Elven-kings under the sky,
  Seven for the Dwarf-lords in their halls of stone,
Nine for Mortal Men doomed to die,
  One for the Dark Lord on his Dark Throne
In the Land of Mordor where Shadows lie.
  One ring to rule them all, One ring to find them,
  One ring to bring them all and in the darkness bind them
In the Land of Mordor where the Shadows lie.

If I have to explain, you wouldn't understand.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9594.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 530: `Harnessimp: goto 9598`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Tank's Room [Room 9598]
  Now here's a room that is easy to understand. A bed, a dresser, and a
rack for weapons and armor are all that occupy it. Some posters adorn
the walls, to add color, proclaiming things such as Live fast, Die Young,
and a homemade one in the corner with a picture of Ice and under it the
inscription, "I LOVE the resurrection spell". The only thing out of
place in this happy-go-lucky room is mounted head of Crimson Death.

<<20>>
```

</details>

### Step 531: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Tank's Room [Room 9598]
  Now here's a room that is easy to understand. A bed, a dresser, and a
rack for weapons and armor are all that occupy it. Some posters adorn
the walls, to add color, proclaiming things such as Live fast, Die Young,
and a homemade one in the corner with a picture of Ice and under it the
inscription, "I LOVE the resurrection spell". The only thing out of
place in this happy-go-lucky room is mounted head of Crimson Death.

<<20>>
```

</details>

### Step 532: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9598:
Up    - Common Room of the Clan MacCleod (room 9594)

<<20>>
```

</details>

### Step 533: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Tank's Room'
Area: 'New Thalos'
Vnum: 9598  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
Now here's a room that is easy to understand. A bed, a dresser, and a
rack for weapons and armor are all that occupy it. Some posters adorn
the walls, to add color, proclaiming things such as Live fast, Die Young,
and a homemade one in the corner with a picture of Ice and under it the
inscription, "I LOVE the resurrection spell". The only thing out of
place in this happy-go-lucky room is mounted head of Crimson Death.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 9594.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 534: `Harnessimp: goto 9599`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the Castle of Clan MacCleod [Room 9599]
  You have entered the grand hall of the castle. A huge throne dominates a
raised area in the northern part of then room. In front of this stands a
drafting table.
Shelbye stands here.

<<20>>
```

</details>

### Step 535: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the Castle of Clan MacCleod [Room 9599]
  You have entered the grand hall of the castle. A huge throne dominates a
raised area in the northern part of then room. In front of this stands a
drafting table.
Shelbye stands here.

<<20>>
```

</details>

### Step 536: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9599:
South - Common Room of the Clan MacCleod (room 9594)

<<20>>
```

</details>

### Step 537: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Castle of Clan MacCleod'
Area: 'New Thalos'
Vnum: 9599  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
You have entered the grand hall of the castle. A huge throne dominates a
raised area in the northern part of then room. In front of this stands a
drafting table.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9594.  Key: -1.  Exit flags: 1.
Keyword: 'iron gate'.  Description: (none).

<<20>>
```

</details>

### Step 538: `Harnessimp: look shelbye`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special.
Shelbye is in excellent condition.

<<20>>
```

</details>

### Step 539: `Harnessimp: stat mob shelbye`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle shelbye
Vnum: 9569  Format: new  Race: human  Group: 0  Sex: male  Room: 9599
Count: 1  Killed: 0
Str: 16(16)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 17(17)
Hp: 909/909  Mana: 193/193  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -1000  Gold: 4  Silver: 299  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 1  Dam: 10  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 3
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: Shelbye
Long  description: Shelbye stands here.

<<20>>
```

</details>

### Step 540: `Harnessimp: goto 9600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9600]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 541: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9600]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 542: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9600:
East  - Too dark to tell (room 9601)
West  - Too dark to tell (room 9593)

<<20>>
```

</details>

### Step 543: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9600  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9601.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9593.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 544: `Harnessimp: goto 9601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9601]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 545: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9601]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 546: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9601:
East  - Too dark to tell (room 9602)
West  - Too dark to tell (room 9600)

<<20>>
```

</details>

### Step 547: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9601  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9602.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9600.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 548: `Harnessimp: goto 9602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9602]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 549: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground [Room 9602]
  The small passage continues west and east.

<<20>>
```

</details>

### Step 550: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9602:
East  - Too dark to tell (room 9588)
West  - Too dark to tell (room 9601)

<<20>>
```

</details>

### Step 551: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground'
Area: 'New Thalos'
Vnum: 9602  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The small passage continues west and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9588.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9601.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 552: `Harnessimp: goto 9603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Cleric's Sanctum [Room 9603]
  You walk down the staircase into the silent inner sanctum. Here sits
your guildmaster ready to assist you when the time is right. The room
is completely silent. The only obvious exit is back up the staircase
into the the Nectar.
(White Aura) Your guildmaster stands here.

<<20>>
```

</details>

### Step 553: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Cleric's Sanctum [Room 9603]
  You walk down the staircase into the silent inner sanctum. Here sits
your guildmaster ready to assist you when the time is right. The room
is completely silent. The only obvious exit is back up the staircase
into the the Nectar.
(White Aura) Your guildmaster stands here.

<<20>>
```

</details>

### Step 554: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9603:
Up    - Nectar of the Gods (room 9619)

<<20>>
```

</details>

### Step 555: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Cleric's Sanctum'
Area: 'New Thalos'
Vnum: 9603  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 124.
Description:
You walk down the staircase into the silent inner sanctum. Here sits
your guildmaster ready to assist you when the time is right. The room
is completely silent. The only obvious exit is back up the staircase
into the the Nectar.
Characters: harnessimp cleric.
Objects:   .
Door: 1.  To: 9579.  Key: -1.  Exit flags: 3.
Keyword: 'secret door'.  Description: You notice the floor at the base of the eastern wall has some faint
scratches in it.
Door: 4.  To: 9619.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 556: `Harnessimp: look cleric`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
An older man wrapped in purple, long-flowing robes meditates here.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 557: `Harnessimp: stat mob cleric`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: cleric guildmaster
Vnum: 9501  Format: new  Race: human  Group: 0  Sex: male  Room: 9603
Count: 1  Killed: 0
Str: 22(22)  Int: 21(21)  Wis: 24(24)  Dex: 20(20)  Con: 21(21)
Hp: 30001/30001  Mana: 500/500  Move: 100/100  Practices: 0
Lv: 40  Class: mobile  Align: 250  Gold: 90  Silver: 7347  Exp: 0
Armor: pierce: -200  bash: -200  slash: -200  magic: -200
Hit: 14  Dam: 14  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 6d7  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 77
Act: npc sentinel train practice cleric no_purge skill_train
Comm: no_shout no_tell no_channels
Offense: disarm dodge fade kick parry
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildmaster
Long  description: Your guildmaster stands here.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 40.

<<20>>
```

</details>

### Step 558: `Harnessimp: goto 9604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Chamber of the High Priest [Room 9604]
  You have entered the chamber of the most holy man in New Thalos. The
High Priest advises the Sultan on all matters in the world of the sacred.
From what you have heard however, this holy man has a bit of a temper,
and he doesn't look very happy that you've disturbed his prayers.
The only obvious exit is south.
(White Aura) The high priest rests here meditating, well he WAS meditating.

<<20>>
```

</details>

### Step 559: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Chamber of the High Priest [Room 9604]
  You have entered the chamber of the most holy man in New Thalos. The
High Priest advises the Sultan on all matters in the world of the sacred.
From what you have heard however, this holy man has a bit of a temper,
and he doesn't look very happy that you've disturbed his prayers.
The only obvious exit is south.
(White Aura) The high priest rests here meditating, well he WAS meditating.

<<20>>
```

</details>

### Step 560: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9604:
South - Inside the Temple (room 9608)

<<20>>
```

</details>

### Step 561: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Chamber of the High Priest'
Area: 'New Thalos'
Vnum: 9604  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have entered the chamber of the most holy man in New Thalos. The
High Priest advises the Sultan on all matters in the world of the sacred.
From what you have heard however, this holy man has a bit of a temper,
and he doesn't look very happy that you've disturbed his prayers.
The only obvious exit is south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9608.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 562: `Harnessimp: look high`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He does NOT look real happy that you have disturbed him.
The high priest is in excellent condition.

<<20>>
```

</details>

### Step 563: `Harnessimp: stat mob high`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle high priest
Vnum: 9581  Format: new  Race: human  Group: 0  Sex: male  Room: 9604
Count: 1  Killed: 0
Str: 17(17)  Int: 18(18)  Wis: 21(21)  Dex: 17(17)  Con: 17(17)
Hp: 888/888  Mana: 187/187  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 1000  Gold: 9  Silver: 445  Exp: 0
Armor: pierce: -110  bash: -110  slash: -110  magic: 40
Hit: 2  Dam: 11  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc sentinel cleric
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the high priest
Long  description: The high priest rests here meditating, well he WAS meditating.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 564: `Harnessimp: goto 9605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
By the Altar [Room 9605]
  You are by the temple altar in the northern end of Temple of New
Thalos. A huge altar made of highly polished black onyx is standing
in front of you. Behind this altar sits a twelve foot tall statue of
Loki, the highest god in all the lands.

<<20>>
```

</details>

### Step 565: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
By the Altar [Room 9605]
  You are by the temple altar in the northern end of Temple of New
Thalos. A huge altar made of highly polished black onyx is standing
in front of you. Behind this altar sits a twelve foot tall statue of
Loki, the highest god in all the lands.

<<20>>
```

</details>

### Step 566: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9605:
South - Inside the Temple (room 9609)

<<20>>
```

</details>

### Step 567: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'By the Altar'
Area: 'New Thalos'
Vnum: 9605  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 76.
Description:
You are by the temple altar in the northern end of Temple of New
Thalos. A huge altar made of highly polished black onyx is standing
in front of you. Behind this altar sits a twelve foot tall statue of
Loki, the highest god in all the lands.
Extra description keywords: 'statue'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9609.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 568: `Harnessimp: goto 9606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Weaver's Guild [Room 9606]
  Rows and rows of uncut cloth lie about waiting to be hemmed up into
tailored clothes. Cotton is brought in from the countryside and
spun up into cloth and dyed different colors. A young boy walks
in, grabs a pile of clothing and leaves.

<<20>>
```

</details>

### Step 569: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Weaver's Guild [Room 9606]
  Rows and rows of uncut cloth lie about waiting to be hemmed up into
tailored clothes. Cotton is brought in from the countryside and
spun up into cloth and dyed different colors. A young boy walks
in, grabs a pile of clothing and leaves.

<<20>>
```

</details>

### Step 570: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9606:
East  - Guildsman's Row (room 9561)

<<20>>
```

</details>

### Step 571: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Weaver's Guild'
Area: 'New Thalos'
Vnum: 9606  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Rows and rows of uncut cloth lie about waiting to be hemmed up into
tailored clothes. Cotton is brought in from the countryside and
spun up into cloth and dyed different colors. A young boy walks
in, grabs a pile of clothing and leaves.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9561.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 572: `Harnessimp: goto 9607`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Craftsman's Guild [Room 9607]
  You have entered a busy workshop filled with people running amok
with various tools and materials.  The air is tense with the rush to
complete various projects and creations.
A vulture circles above you.

<<20>>
```

</details>

### Step 573: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Craftsman's Guild [Room 9607]
  You have entered a busy workshop filled with people running amok
with various tools and materials.  The air is tense with the rush to
complete various projects and creations.
A vulture circles above you.

<<20>>
```

</details>

### Step 574: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9607:
West  - Guildsman's Row (room 9561)

<<20>>
```

</details>

### Step 575: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Craftsman's Guild'
Area: 'New Thalos'
Vnum: 9607  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have entered a busy workshop filled with people running amok
with various tools and materials.  The air is tense with the rush to
complete various projects and creations.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9561.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 576: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 577: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9607
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 26/26  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 578: `Harnessimp: goto 9608`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Inside the Temple [Room 9608]
  The temple continues here, but not on such a grand scale. The place
still looks immaculate. To the north you see the chamber of the High
Priest and a sign on the door in BIG letters thats says DO NOT DISTURB.
To the south is the entrance to the Cleric's Guild.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 579: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Inside the Temple [Room 9608]
  The temple continues here, but not on such a grand scale. The place
still looks immaculate. To the north you see the chamber of the High
Priest and a sign on the door in BIG letters thats says DO NOT DISTURB.
To the south is the entrance to the Cleric's Guild.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 580: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9608:
North - Chamber of the High Priest (room 9604)
East  - Inside the Temple (room 9609)
South - Entrance to the Guild of Clerics (room 9612)

<<20>>
```

</details>

### Step 581: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Temple'
Area: 'New Thalos'
Vnum: 9608  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The temple continues here, but not on such a grand scale. The place
still looks immaculate. To the north you see the chamber of the High
Priest and a sign on the door in BIG letters thats says DO NOT DISTURB.
To the south is the entrance to the Cleric's Guild.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9604.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9609.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9612.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 582: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 583: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9608
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 90/90  Mana: 140/140  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 584: `Harnessimp: goto 9609`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the Temple [Room 9609]
  Huge marble pillars rise on either side of you and grab hold of the ceiling.
Between each of these, fine softstone frescoes have been carved depicting
scenes from the religous history of New Thalos. Rows of pews face forward
giving their full attention to the pulpit rising high  above the ground. The
deep red carpeting underfoot shows not a speck of wear or dirt. It's obvious
that New Thalonians take religion seriously.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 585: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the Temple [Room 9609]
  Huge marble pillars rise on either side of you and grab hold of the ceiling.
Between each of these, fine softstone frescoes have been carved depicting
scenes from the religous history of New Thalos. Rows of pews face forward
giving their full attention to the pulpit rising high  above the ground. The
deep red carpeting underfoot shows not a speck of wear or dirt. It's obvious
that New Thalonians take religion seriously.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 586: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9609:
North - By the Altar (room 9605)
East  - Donation Room (room 9610)
South - The Temple Gates (room 9613)
West  - Inside the Temple (room 9608)

<<20>>
```

</details>

### Step 587: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Temple'
Area: 'New Thalos'
Vnum: 9609  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
Huge marble pillars rise on either side of you and grab hold of the ceiling.
Between each of these, fine softstone frescoes have been carved depicting
scenes from the religous history of New Thalos. Rows of pews face forward
giving their full attention to the pulpit rising high  above the ground. The
deep red carpeting underfoot shows not a speck of wear or dirt. It's obvious
that New Thalonians take religion seriously.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9605.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9610.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9613.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9608.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 588: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 589: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9609
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 94/94  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 590: `Harnessimp: goto 9610`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Donation Room [Room 9610]
  This room is new to the temple.  It was created during the hard times
that have struck the city in recent decades.  Luckily for them the sultan
had been hoarding some of the basic necessities for just such an occasion.
These days the donation room depends on the generosity of wealthy
adventureres, and a curse on any that walk in to get all.

<<20>>
```

</details>

### Step 591: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Donation Room [Room 9610]
  This room is new to the temple.  It was created during the hard times
that have struck the city in recent decades.  Luckily for them the sultan
had been hoarding some of the basic necessities for just such an occasion.
These days the donation room depends on the generosity of wealthy
adventureres, and a curse on any that walk in to get all.

<<20>>
```

</details>

### Step 592: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9610:
West  - Inside the Temple (room 9609)

<<20>>
```

</details>

### Step 593: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Donation Room'
Area: 'New Thalos'
Vnum: 9610  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This room is new to the temple.  It was created during the hard times
that have struck the city in recent decades.  Luckily for them the sultan
had been hoarding some of the basic necessities for just such an occasion.
These days the donation room depends on the generosity of wealthy
adventureres, and a curse on any that walk in to get all.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9609.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 594: `Harnessimp: goto 9611`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Museum of the Greater Gods [Room 9611]
  Four large stone statues reside in the museum. They were constructed by
the people of New Thalos to pay homage to the saints they believe to
have saved all their lives.
The statue of Shandra stands here.
The statue of Nati stands here.
The statue of Landru stands here.
The statue of Nightshade stands here.
A bodyguard stands here.

<<20>>
```

</details>

### Step 595: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Museum of the Greater Gods [Room 9611]
  Four large stone statues reside in the museum. They were constructed by
the people of New Thalos to pay homage to the saints they believe to
have saved all their lives.
The statue of Shandra stands here.
The statue of Nati stands here.
The statue of Landru stands here.
The statue of Nightshade stands here.
A bodyguard stands here.

<<20>>
```

</details>

### Step 596: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9611:
South - The Museum of the Greater Gods (room 9616)
West  - Guildsman's Row (room 9562)

<<20>>
```

</details>

### Step 597: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Museum of the Greater Gods'
Area: 'New Thalos'
Vnum: 9611  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Four large stone statues reside in the museum. They were constructed by
the people of New Thalos to pay homage to the saints they believe to
have saved all their lives.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9616.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9562.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 598: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 599: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9611
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 148/148  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 42  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 600: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This statue poses the Lady of the Mountains in a simple robe, with
her long tresses sensibly pulled back from her smooth, smiling face.
The statue of Shandra is in excellent condition.

<<20>>
```

</details>

### Step 601: `Harnessimp: stat mob statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle statue
Vnum: 9526  Format: new  Race: human  Group: 0  Sex: female  Room: 9611
Count: 1  Killed: 0
Str: 20(20)  Int: 17(17)  Wis: 21(21)  Dex: 17(17)  Con: 19(19)
Hp: 969/969  Mana: 272/272  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 10  Silver: 59  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 20
Hit: 3  Dam: 14  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d12  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel cleric warrior
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the statue of Shandra
Long  description: The statue of Shandra stands here.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 602: `Harnessimp: goto 9612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to the Guild of Clerics [Room 9612]
  This hall pales in comparison to that of the main hall, but is beautiful
in its own right. Shaven heads and brown robes can be seen milling about
quitely talking to each other. North is back inside the temple proper,
and south is the entrance to the cleric's bar.
The Guard for the Guild of Clerics stands here.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 603: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to the Guild of Clerics [Room 9612]
  This hall pales in comparison to that of the main hall, but is beautiful
in its own right. Shaven heads and brown robes can be seen milling about
quitely talking to each other. North is back inside the temple proper,
and south is the entrance to the cleric's bar.
The Guard for the Guild of Clerics stands here.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 604: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9612:
North - Inside the Temple (room 9608)
South - Nectar of the Gods (room 9619)

<<20>>
```

</details>

### Step 605: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Guild of Clerics'
Area: 'New Thalos'
Vnum: 9612  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This hall pales in comparison to that of the main hall, but is beautiful
in its own right. Shaven heads and brown robes can be seen milling about
quitely talking to each other. North is back inside the temple proper,
and south is the entrance to the cleric's bar.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9608.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9619.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 606: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

<<20>>
```

</details>

### Step 607: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9612
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 134/134  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 23  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.

<<20>>
```

</details>

### Step 608: `Harnessimp: look cleric`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This man looks like a cleric/warrior, I wouldn't mess with him.
The guildguard is in excellent condition.

<<20>>
```

</details>

### Step 609: `Harnessimp: stat mob cleric`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cleric guildguard
Vnum: 9557  Format: new  Race: human  Group: 0  Sex: male  Room: 9612
Count: 1  Killed: 0
Str: 18(18)  Int: 15(15)  Wis: 19(19)  Dex: 15(15)  Con: 17(17)
Hp: 391/391  Mana: 144/144  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: 0  Gold: 2  Silver: 4  Exp: 0
Armor: pierce: -60  bash: -60  slash: -60  magic: 60
Hit: 2  Dam: 8  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel cleric warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildguard
Long  description: The Guard for the Guild of Clerics stands here.

<<20>>
```

</details>

### Step 610: `Harnessimp: goto 9613`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Temple Gates [Room 9613]
  You stand before the entrance way to the Temple of New Thalos. Two large
wrought iron gates lie open before you. Although they might not ever be
used, the priests in the temple are ready to defend themselves, should
their city ever come under siege again.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 611: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Temple Gates [Room 9613]
  You stand before the entrance way to the Temple of New Thalos. Two large
wrought iron gates lie open before you. Although they might not ever be
used, the priests in the temple are ready to defend themselves, should
their city ever come under siege again.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 612: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9613:
North - Inside the Temple (room 9609)
South - The Temple Square (room 9620)
Down  - The Temple Square (room 9620)

<<20>>
```

</details>

### Step 613: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Gates'
Area: 'New Thalos'
Vnum: 9613  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand before the entrance way to the Temple of New Thalos. Two large
wrought iron gates lie open before you. Although they might not ever be
used, the priests in the temple are ready to defend themselves, should
their city ever come under siege again.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9609.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9620.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9620.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 614: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 615: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9613
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 90/90  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 616: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 617: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle centaur guard
Vnum: 1715  Format: new  Race: human  Group: 0  Sex: male  Room: 1716
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 125/125  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 12
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible
Master: (none)  Leader: (none)  Pet: (none)
Short description: a centaur guard
Long  description: A strong centaur is standing guard here.

<<20>>
```

</details>

### Step 618: `Harnessimp: goto 9614`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Ahkeem's Stuff [Room 9614]
  You step into a shop swirling with smoke.  Ahkeem seems to have a liking for
things not of this world...very strange stuff indeed.  There is a large sign on
the wall.
Ahkeem the tailor welcomes you to his store.
A small grey-haired man walks around spouting gospel.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 619: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Ahkeem's Stuff [Room 9614]
  You step into a shop swirling with smoke.  Ahkeem seems to have a liking for
things not of this world...very strange stuff indeed.  There is a large sign on
the wall.
Ahkeem the tailor welcomes you to his store.
A small grey-haired man walks around spouting gospel.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 620: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9614:
South - The Northwestern Market Square (room 9514)

<<20>>
```

</details>

### Step 621: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ahkeem's Stuff'
Area: 'New Thalos'
Vnum: 9614  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
You step into a shop swirling with smoke.  Ahkeem seems to have a liking for
things not of this world...very strange stuff indeed.  There is a large sign on
the wall.
Extra description keywords: 'note sign'.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 622: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small starved cat.
The alley cat is in excellent condition.

<<20>>
```

</details>

### Step 623: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9614
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 31/31  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 624: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sad case may have been an evangelist in another lifetime. He is known
to stand on corners and accost passers-by with his doomsday preaching.
The wandering prophet is in excellent condition.

<<20>>
```

</details>

### Step 625: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle man wandering prophet
Vnum: 9542  Format: new  Race: human  Group: 0  Sex: male  Room: 9614
Count: 7  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 15(15)  Dex: 11(11)  Con: 11(11)
Hp: 88/88  Mana: 130/130  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 0  Gold: 0  Silver: 14  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wandering prophet
Long  description: A small grey-haired man walks around spouting gospel.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 626: `Harnessimp: look ahkeem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This middle-aged man looks over you with disdain and quickly suggests a new
wardrobe.
Ahkeem the tailor is in excellent condition.

Ahkeem the tailor is using:
<wielded>           a pair of sewing shears

<<20>>
```

</details>

### Step 627: `Harnessimp: stat mob ahkeem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle ahkeem tailor
Vnum: 9513  Format: new  Race: human  Group: 0  Sex: male  Room: 9614
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 479/479  Mana: 141/141  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 3  Silver: 265  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 11  Carry weight: 20
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Ahkeem the tailor
Long  description: Ahkeem the tailor welcomes you to his store.

<<20>>
```

</details>

### Step 628: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    16 -- ] a belt
[ 0    24 -- ] a pair of hiking boots
[ 0   400 -- ] a fur cloak
[ 0    24 -- ] a girdle
[ 0    16 -- ] a pair of hose
[ 0    72 -- ] a common robe
[ 0   400 -- ] an embroidered robe
[ 0    40 -- ] a pair of sandles
[ 0    16 -- ] a sash
[ 0   640 -- ] a silk jacket

<<20>>
```

</details>

### Step 629: `Harnessimp: goto 9615`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Vera's Veggies [Room 9615]
  This is a busy place.  Customers shuffle around, bartering for lower prices
on the wide selection of vegetables.  You can still hear your mother telling
you 'Eat your Veggies'.  That's probably why you're mudding right now and
not hanging out with mom.  But wait...Vera looks just like your mother!
There is a large poster, behind the counter, taped to the wall.
Vera the veggie lady beams as you look over her stand.
A bodyguard stands here.

<<20>>
```

</details>

### Step 630: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Vera's Veggies [Room 9615]
  This is a busy place.  Customers shuffle around, bartering for lower prices
on the wide selection of vegetables.  You can still hear your mother telling
you 'Eat your Veggies'.  That's probably why you're mudding right now and
not hanging out with mom.  But wait...Vera looks just like your mother!
There is a large poster, behind the counter, taped to the wall.
Vera the veggie lady beams as you look over her stand.
A bodyguard stands here.

<<20>>
```

</details>

### Step 631: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9615:
South - The Northeastern Market Square (room 9516)

<<20>>
```

</details>

### Step 632: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Vera's Veggies'
Area: 'New Thalos'
Vnum: 9615  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
This is a busy place.  Customers shuffle around, bartering for lower prices
on the wide selection of vegetables.  You can still hear your mother telling
you 'Eat your Veggies'.  That's probably why you're mudding right now and
not hanging out with mom.  But wait...Vera looks just like your mother!
There is a large poster, behind the counter, taped to the wall.
Extra description keywords: 'note poster'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 633: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 634: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9615
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 136/136  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 56  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 635: `Harnessimp: look vera`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A tall slender elf stands before you smiling broadly.
Vera the veggie lady is in excellent condition.

<<20>>
```

</details>

### Step 636: `Harnessimp: stat mob vera`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vera
Vnum: 9514  Format: new  Race: human  Group: 0  Sex: female  Room: 9615
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 482/482  Mana: 160/160  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 2  Silver: 256  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 5  Carry weight: 7
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Vera the veggie lady
Long  description: Vera the veggie lady beams as you look over her stand.

<<20>>
```

</details>

### Step 637: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0     6 -- ] an egg
[ 0     9 -- ] a carrot
[ 0    18 -- ] a tomato
[ 0     4 -- ] a fig
[ 0     9 -- ] some dates

<<20>>
```

</details>

### Step 638: `Harnessimp: goto 9616`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Museum of the Greater Gods [Room 9616]
  This room is identical to the one north of it, but contains four differnt
statues.
The statue of Satin stands here.
There a statue of Furey standing here.
The statue of Alander stands here.
The statue of Zump stands here.

<<20>>
```

</details>

### Step 639: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Museum of the Greater Gods [Room 9616]
  This room is identical to the one north of it, but contains four differnt
statues.
The statue of Satin stands here.
There a statue of Furey standing here.
The statue of Alander stands here.
The statue of Zump stands here.

<<20>>
```

</details>

### Step 640: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9616:
North - The Museum of the Greater Gods (room 9611)
West  - Guildsman's Row (room 9563)

<<20>>
```

</details>

### Step 641: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Museum of the Greater Gods'
Area: 'New Thalos'
Vnum: 9616  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This room is identical to the one north of it, but contains four differnt
statues.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9611.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9563.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 642: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The statue of Satin, a small elven woman in mage robes, smiles serenely
and her eyes twinkle with gentle humour.  You take a step back in fear.
The statue of Satin is in excellent condition.

<<20>>
```

</details>

### Step 643: `Harnessimp: stat mob statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle statue
Vnum: 9525  Format: new  Race: human  Group: 0  Sex: female  Room: 9616
Count: 1  Killed: 0
Str: 20(20)  Int: 17(17)  Wis: 21(21)  Dex: 17(17)  Con: 19(19)
Hp: 977/977  Mana: 255/255  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: 1000  Gold: 11  Silver: 494  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 20
Hit: 3  Dam: 14  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d12  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc sentinel cleric warrior
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the statue of Satin
Long  description: The statue of Satin stands here.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 644: `Harnessimp: goto 9617`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Base of the Tower [Room 9617]
  You walk into a cold room whose only feature is an old wooden staircase
spirling up along the wall to a higher level. Up these stairs, you are
told, lies the old mage who may be able to help you advance in your
studies.

<<20>>
```

</details>

### Step 645: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Base of the Tower [Room 9617]
  You walk into a cold room whose only feature is an old wooden staircase
spirling up along the wall to a higher level. Up these stairs, you are
told, lies the old mage who may be able to help you advance in your
studies.

<<20>>
```

</details>

### Step 646: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9617:
East  - The Mage's Courtyard (room 9618)
Up    - The Mage's Laboratory (room 9648)

<<20>>
```

</details>

### Step 647: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Base of the Tower'
Area: 'New Thalos'
Vnum: 9617  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You walk into a cold room whose only feature is an old wooden staircase
spirling up along the wall to a higher level. Up these stairs, you are
told, lies the old mage who may be able to help you advance in your
studies.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9618.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9624.  Key: -1.  Exit flags: 3.
Keyword: 'secret door'.  Description: You see some small scratches on the floor near the base of the wall.
Door: 4.  To: 9648.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 648: `Harnessimp: goto 9618`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mage's Courtyard [Room 9618]
  You enter a small tiled courtyard with a small fountain in the middle.
Around the sides are four wrought iron benches with cushions where the
mages of the land sit and exchange ideas. To the west stands a two-story
tower where the leader of the mage's guild performs his experiments.

<<20>>
```

</details>

### Step 649: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mage's Courtyard [Room 9618]
  You enter a small tiled courtyard with a small fountain in the middle.
Around the sides are four wrought iron benches with cushions where the
mages of the land sit and exchange ideas. To the west stands a two-story
tower where the leader of the mage's guild performs his experiments.

<<20>>
```

</details>

### Step 650: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9618:
South - Entrance to the Mage's Tower (room 9625)
West  - Base of the Tower (room 9617)

<<20>>
```

</details>

### Step 651: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Mage's Courtyard'
Area: 'New Thalos'
Vnum: 9618  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You enter a small tiled courtyard with a small fountain in the middle.
Around the sides are four wrought iron benches with cushions where the
mages of the land sit and exchange ideas. To the west stands a two-story
tower where the leader of the mage's guild performs his experiments.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9625.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9617.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 652: `Harnessimp: goto 9619`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Nectar of the Gods [Room 9619]
  You are startled by the lavishness of this place. From what you know of
clerics they are supposed to be humble people, giving all their
material goods to their cause. Perhaps because only clerics are
allowed to enter this bar they have condoned making it as comfortable
as possible. In the corner stands a staircase leading down to the
meditaion chambers.

<<20>>
```

</details>

### Step 653: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Nectar of the Gods [Room 9619]
  You are startled by the lavishness of this place. From what you know of
clerics they are supposed to be humble people, giving all their
material goods to their cause. Perhaps because only clerics are
allowed to enter this bar they have condoned making it as comfortable
as possible. In the corner stands a staircase leading down to the
meditaion chambers.

<<20>>
```

</details>

### Step 654: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9619:
North - Entrance to the Guild of Clerics (room 9612)
Down  - Cleric's Sanctum (room 9603)

<<20>>
```

</details>

### Step 655: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Nectar of the Gods'
Area: 'New Thalos'
Vnum: 9619  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are startled by the lavishness of this place. From what you know of
clerics they are supposed to be humble people, giving all their
material goods to their cause. Perhaps because only clerics are
allowed to enter this bar they have condoned making it as comfortable
as possible. In the corner stands a staircase leading down to the
meditaion chambers.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9612.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9603.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 656: `Harnessimp: goto 9620`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Temple Square [Room 9620]
  You are standing on the meeting grounds of those with holy intentions.
Monks, bards, paladins and clerics mill around either preaching or
listening to their fellows preach. Huge marble steps lead up to the
gates of the temple and Main Street lies to the south.
A bodyguard stands here.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 657: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Temple Square [Room 9620]
  You are standing on the meeting grounds of those with holy intentions.
Monks, bards, paladins and clerics mill around either preaching or
listening to their fellows preach. Huge marble steps lead up to the
gates of the temple and Main Street lies to the south.
A bodyguard stands here.
A small grey-haired man walks around spouting gospel.

<<20>>
```

</details>

### Step 658: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9620:
North - The Temple Gates (room 9613)
South - West Main Street (room 9524)
Up    - The Temple Gates (room 9613)

<<20>>
```

</details>

### Step 659: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Square'
Area: 'New Thalos'
Vnum: 9620  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 32.
Description:
You are standing on the meeting grounds of those with holy intentions.
Monks, bards, paladins and clerics mill around either preaching or
listening to their fellows preach. Huge marble steps lead up to the
gates of the temple and Main Street lies to the south.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9613.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9524.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9613.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 660: `Harnessimp: goto 9621`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Nabil's Exotic Animals [Room 9621]
  You stand in a large building decorated with black marble and red satin.
A lavishly flourished sign details several exotics creatures and Nabil's
smiling face.  Cages crowd the room, some large, some small, and filled with
animals from the four corners of the world.  Various feeding and grooming
supplies fill the back half of the room, along with an assortment of
leashes for everything from giant rats to minotaur lizards.
Nabil, purveyor of exotic pets, is waiting to serve you.

<<20>>
```

</details>

### Step 661: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Nabil's Exotic Animals [Room 9621]
  You stand in a large building decorated with black marble and red satin.
A lavishly flourished sign details several exotics creatures and Nabil's
smiling face.  Cages crowd the room, some large, some small, and filled with
animals from the four corners of the world.  Various feeding and grooming
supplies fill the back half of the room, along with an assortment of
leashes for everything from giant rats to minotaur lizards.
Nabil, purveyor of exotic pets, is waiting to serve you.

<<20>>
```

</details>

### Step 662: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9621:
East  - The Northwestern Market Square (room 9514)

<<20>>
```

</details>

### Step 663: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Nabil's Exotic Animals'
Area: 'New Thalos'
Vnum: 9621  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4216.
Description:
You stand in a large building decorated with black marble and red satin.
A lavishly flourished sign details several exotics creatures and Nabil's
smiling face.  Cages crowd the room, some large, some small, and filled with
animals from the four corners of the world.  Various feeding and grooming
supplies fill the back half of the room, along with an assortment of
leashes for everything from giant rats to minotaur lizards.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 664: `Harnessimp: look Nabil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A large, well-fed shopkeeper, Nabil is adept at finding animals from all
parts of the world. He welcomes you warmly and offers to show you a pair
of priceless parrots.
Nabil is in excellent condition.

<<20>>
```

</details>

### Step 665: `Harnessimp: stat mob Nabil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle Nabil shopkeeper
Vnum: 9512  Format: new  Race: human  Group: 0  Sex: male  Room: 9621
Count: 1  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 480/480  Mana: 160/160  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 4  Silver: 280  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 1  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Nabil
Long  description: Nabil, purveyor of exotic pets, is waiting to serve you.

<<20>>
```

</details>

### Step 666: `Harnessimp: goto 9622`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Butchary [Room 9622]
  This shop has the aroma of freshly slaughterd beasts.  You feel right at home.
You see a fairly simple set up.  The corpses..er...selections hang on hooks,
still bleeding into catch pans that drain into a single underground vat.
You wonder where that leads....  Taped to the counter, almost obscured by
blood, there is a barely readable sign.
Butch the meatcutter stands here in his bloodied apron.
A vulture circles above you.

<<20>>
```

</details>

### Step 667: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Butchary [Room 9622]
  This shop has the aroma of freshly slaughterd beasts.  You feel right at home.
You see a fairly simple set up.  The corpses..er...selections hang on hooks,
still bleeding into catch pans that drain into a single underground vat.
You wonder where that leads....  Taped to the counter, almost obscured by
blood, there is a barely readable sign.
Butch the meatcutter stands here in his bloodied apron.
A vulture circles above you.

<<20>>
```

</details>

### Step 668: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9622:
West  - The Northeastern Market Square (room 9516)

<<20>>
```

</details>

### Step 669: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Butchary'
Area: 'New Thalos'
Vnum: 9622  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
This shop has the aroma of freshly slaughterd beasts.  You feel right at home.
You see a fairly simple set up.  The corpses..er...selections hang on hooks,
still bleeding into catch pans that drain into a single underground vat.
You wonder where that leads....  Taped to the counter, almost obscured by
blood, there is a barely readable sign.
Extra description keywords: 'note sign vat'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 3.  To: 9516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 670: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 671: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9622
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy pet
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 672: `Harnessimp: look butch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This stocky dwarf has a mad glint in his eye as he twirls his cleaver
carelessly into the air.
Butch the meatcutter is in excellent condition.

Butch the meatcutter is using:
<wielded>           a meat cleaver

<<20>>
```

</details>

### Step 673: `Harnessimp: stat mob butch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle butch
Vnum: 9515  Format: new  Race: human  Group: 0  Sex: male  Room: 9622
Count: 1  Killed: 0
Str: 17(17)  Int: 15(15)  Wis: 16(16)  Dex: 16(16)  Con: 17(17)
Hp: 471/471  Mana: 138/138  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 5  Silver: 54  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 2  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 4  Carry weight: 15
Act: npc sentinel pet warrior no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Butch the meatcutter
Long  description: Butch the meatcutter stands here in his bloodied apron.

<<20>>
```

</details>

### Step 674: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    10 -- ] a leg of lamb
[ 0    20 -- ] a side of beef
[ 0    12 -- ] a whole chicken

<<20>>
```

</details>

### Step 675: `Harnessimp: goto 9623`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Witch's Brew [Room 9623]
  The first thing you notice as you walk into this spacious shop is the
hundreds of candles that line the shelves. The swirling mist that surrounds
your feet makes it seem that you have stepped into a gateway to another
plane. A tall brunette stands behind her cluttered table unaware of
your entrance.  An ornately lettered sign floats above your head.
A vulture circles above you.
Elvira stands here mixing a love potion.
A vulture circles above you.

<<20>>
```

</details>

### Step 676: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Witch's Brew [Room 9623]
  The first thing you notice as you walk into this spacious shop is the
hundreds of candles that line the shelves. The swirling mist that surrounds
your feet makes it seem that you have stepped into a gateway to another
plane. A tall brunette stands behind her cluttered table unaware of
your entrance.  An ornately lettered sign floats above your head.
A vulture circles above you.
Elvira stands here mixing a love potion.
A vulture circles above you.

<<20>>
```

</details>

### Step 677: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9623:
South - East Main Street (room 9529)

<<20>>
```

</details>

### Step 678: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Witch's Brew'
Area: 'New Thalos'
Vnum: 9623  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
The first thing you notice as you walk into this spacious shop is the
hundreds of candles that line the shelves. The swirling mist that surrounds
your feet makes it seem that you have stepped into a gateway to another
plane. A tall brunette stands behind her cluttered table unaware of
your entrance.  An ornately lettered sign floats above your head.
Extra description keywords: 'note sign'.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 679: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 680: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9623
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 681: `Harnessimp: look elvira`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a very healthy female dressed in black, with long flowing
hair to match her outfit.
Elvira is in excellent condition.

<<20>>
```

</details>

### Step 682: `Harnessimp: stat mob elvira`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle elvira
Vnum: 9579  Format: new  Race: human  Group: 0  Sex: female  Room: 9623
Count: 1  Killed: 0
Str: 15(15)  Int: 21(21)  Wis: 18(18)  Dex: 19(19)  Con: 17(17)
Hp: 896/896  Mana: 176/176  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 0  Gold: 8  Silver: 620  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 1  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pierce
Fighting: (none)
Carry number: 5  Carry weight: 11
Act: npc sentinel mage no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: Elvira
Long  description: Elvira stands here mixing a love potion.

<<20>>
```

</details>

### Step 683: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 1   504 -- ] a glowing blue vial
[12  1776 -- ] a deep-green potion
[ 0   374 -- ] a crystal clear potion
[11  1533 -- ] an off white potion
[ 0   374 -- ] a dark blue potion

<<20>>
```

</details>

### Step 684: `Harnessimp: goto 9624`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Braheem's Magic Shop [Room 9624]
  You enter a shop crowded with bookshelves and clutterd with scrolls. The
owner seems to be hard at work on his latest magical creation. You see a
small sign on the wall.
Braheem stands here talking to the walls.
A bodyguard stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 685: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Braheem's Magic Shop [Room 9624]
  You enter a shop crowded with bookshelves and clutterd with scrolls. The
owner seems to be hard at work on his latest magical creation. You see a
small sign on the wall.
Braheem stands here talking to the walls.
A bodyguard stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 686: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9624:
South - East Main Street (room 9530)

<<20>>
```

</details>

### Step 687: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Braheem's Magic Shop'
Area: 'New Thalos'
Vnum: 9624  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
You enter a shop crowded with bookshelves and clutterd with scrolls. The
owner seems to be hard at work on his latest magical creation. You see a
small sign on the wall.
Extra description keywords: 'sign'.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9530.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 688: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 689: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9624
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 28/28  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 690: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 691: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9624
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 137/137  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 41  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 692: `Harnessimp: look braheem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a powerful but slighty insane mage.
Braheem is in excellent condition.

<<20>>
```

</details>

### Step 693: `Harnessimp: stat mob braheem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle braheem
Vnum: 9580  Format: new  Race: human  Group: 0  Sex: male  Room: 9624
Count: 1  Killed: 0
Str: 15(15)  Int: 21(21)  Wis: 18(18)  Dex: 19(19)  Con: 17(17)
Hp: 887/887  Mana: 156/156  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 0  Gold: 8  Silver: 306  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 1  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 4  Carry weight: 10
Act: npc sentinel mage no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: Braheem
Long  description: Braheem stands here talking to the walls.

<<20>>
```

</details>

### Step 694: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[17  4590 -- ] a scroll of recall
[13  4760 -- ] a grey-silver wand
[ 3   697 -- ] a wand of oak
[ 2   425 -- ] a pink wand

<<20>>
```

</details>

### Step 695: `Harnessimp: goto 9625`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Mage's Tower [Room 9625]
  The entrance hall is a small poorly lit room. It would seem its only
purpose is to house the powerful sorcerer standing here guarding
the entrance.
The Guard for the Guild of Mages stand here.

<<20>>
```

</details>

### Step 696: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Mage's Tower [Room 9625]
  The entrance hall is a small poorly lit room. It would seem its only
purpose is to house the powerful sorcerer standing here guarding
the entrance.
The Guard for the Guild of Mages stand here.

<<20>>
```

</details>

### Step 697: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9625:
North - The Mage's Courtyard (room 9618)
South - Inside the Eastern Gate of New Thalos (room 9531)

<<20>>
```

</details>

### Step 698: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Mage's Tower'
Area: 'New Thalos'
Vnum: 9625  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The entrance hall is a small poorly lit room. It would seem its only
purpose is to house the powerful sorcerer standing here guarding
the entrance.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9618.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9531.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 699: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This man looks like a mage/warrior, i wouldn't mess with him.
The guildguard is in excellent condition.

<<20>>
```

</details>

### Step 700: `Harnessimp: stat mob mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mage guildguard
Vnum: 9556  Format: new  Race: human  Group: 0  Sex: male  Room: 9625
Count: 1  Killed: 0
Str: 16(16)  Int: 18(18)  Wis: 16(16)  Dex: 17(17)  Con: 17(17)
Hp: 376/376  Mana: 164/164  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: 0  Gold: 3  Silver: 9  Exp: 0
Armor: pierce: -70  bash: -70  slash: -70  magic: 50
Hit: 1  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel mage warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildguard
Long  description: The Guard for the Guild of Mages stand here.

<<20>>
```

</details>

### Step 701: `Harnessimp: goto 9626`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Guild of Warriors' [Room 9626]
  This small hall is merely a check point to keep the unwanted out.
The Guard for the Guild of Warriors stands here.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 702: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Guild of Warriors' [Room 9626]
  This small hall is merely a check point to keep the unwanted out.
The Guard for the Guild of Warriors stands here.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 703: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9626:
North - Inside the West Gate of New Thalos (room 9523)
South - The Whet Stone (room 9633)

<<20>>
```

</details>

### Step 704: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Guild of Warriors''
Area: 'New Thalos'
Vnum: 9626  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This small hall is merely a check point to keep the unwanted out.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9523.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9633.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 705: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

<<20>>
```

</details>

### Step 706: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9626
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 127/127  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 67  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.

<<20>>
```

</details>

### Step 707: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The man looks like Conan's cousin, I wouldn't mess with him.
The guildguard is in excellent condition.

<<20>>
```

</details>

### Step 708: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle warrior guildguard
Vnum: 9558  Format: new  Race: human  Group: 0  Sex: male  Room: 9626
Count: 1  Killed: 0
Str: 17(17)  Int: 15(15)  Wis: 16(16)  Dex: 16(16)  Con: 17(17)
Hp: 383/383  Mana: 154/154  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: 0  Gold: 2  Silver: 275  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 55
Hit: 2  Dam: 8  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel warrior no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildguard
Long  description: The Guard for the Guild of Warriors stands here.

<<20>>
```

</details>

### Step 709: `Harnessimp: goto 9627`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Repair Shop [Room 9627]
  One of the most popular shops in New Thalos, this shop is always a hive
of activity. It is almost inhuman the way one man can fix all the area's
armor singlehandedly. If you have an item in need of repair simply give
it to the man behind the counter.

<<20>>
```

</details>

### Step 710: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Repair Shop [Room 9627]
  One of the most popular shops in New Thalos, this shop is always a hive
of activity. It is almost inhuman the way one man can fix all the area's
armor singlehandedly. If you have an item in need of repair simply give
it to the man behind the counter.

<<20>>
```

</details>

### Step 711: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9627:
North - West Main Street (room 9524)

<<20>>
```

</details>

### Step 712: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Repair Shop'
Area: 'New Thalos'
Vnum: 9627  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
One of the most popular shops in New Thalos, this shop is always a hive
of activity. It is almost inhuman the way one man can fix all the area's
armor singlehandedly. If you have an item in need of repair simply give
it to the man behind the counter.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9524.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 713: `Harnessimp: goto 9628`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The General Store [Room 9628]
  The new found wealth of this beautiful city is apearant in the exotic items
for sale here.  You wonder what would happen if you typed....LIST...
The shopkeeper stands here.

<<20>>
```

</details>

### Step 714: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The General Store [Room 9628]
  The new found wealth of this beautiful city is apearant in the exotic items
for sale here.  You wonder what would happen if you typed....LIST...
The shopkeeper stands here.

<<20>>
```

</details>

### Step 715: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9628:
East  - The Southwestern Market Square (room 9508)

<<20>>
```

</details>

### Step 716: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The General Store'
Area: 'New Thalos'
Vnum: 9628  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
The new found wealth of this beautiful city is apearant in the exotic items
for sale here.  You wonder what would happen if you typed....LIST...
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 717: `Harnessimp: look shopkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a half-elf sitting on a stool behind his counter.
The shopkeeper is in excellent condition.

<<20>>
```

</details>

### Step 718: `Harnessimp: stat mob shopkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle shopkeeper
Vnum: 9511  Format: new  Race: human  Group: 0  Sex: male  Room: 9628
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 485/485  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 1  Silver: 216  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 14
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the shopkeeper
Long  description: The shopkeeper stands here.

<<20>>
```

</details>

### Step 719: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    24 -- ] a sack
[ 0   100 -- ] an oil lamp
[ 0   100 -- ] a backpack
[ 0    16 -- ] a basket
[ 0     8 -- ] a candle
[ 0    54 -- ] a belt pouch

<<20>>
```

</details>

### Step 720: `Harnessimp: goto 9629`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Abdul's Armor [Room 9629]
  The sound of hammering metal grows louder as you enter the armory.  Young
boys run to and fro carrying buckets of water and coal.  A few dwarves work
on sections of armor in the back of the shop, their hammers working too fast
to follow.  The walls are adorned with all of Abdul's prize creations.  Here
you can purchase suits of armor meant to keep monsters from hacking you into
little pieces.
A note on the wall beckons newbies.
Abdul stands here, waiting to help you.

<<20>>
```

</details>

### Step 721: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Abdul's Armor [Room 9629]
  The sound of hammering metal grows louder as you enter the armory.  Young
boys run to and fro carrying buckets of water and coal.  A few dwarves work
on sections of armor in the back of the shop, their hammers working too fast
to follow.  The walls are adorned with all of Abdul's prize creations.  Here
you can purchase suits of armor meant to keep monsters from hacking you into
little pieces.
A note on the wall beckons newbies.
Abdul stands here, waiting to help you.

<<20>>
```

</details>

### Step 722: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9629:
West  - The Southeastern Market Square (room 9507)

<<20>>
```

</details>

### Step 723: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Abdul's Armor'
Area: 'New Thalos'
Vnum: 9629  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
The sound of hammering metal grows louder as you enter the armory.  Young
boys run to and fro carrying buckets of water and coal.  A few dwarves work
on sections of armor in the back of the shop, their hammers working too fast
to follow.  The walls are adorned with all of Abdul's prize creations.  Here
you can purchase suits of armor meant to keep monsters from hacking you into
little pieces.
A note on the wall beckons newbies.
Extra description keywords: 'note'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 724: `Harnessimp: look abdul`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Abdul returns your gaze with a steady eye. You quickly glance away under
his cold stare and place your order.
Abdul the armorer is in excellent condition.

<<20>>
```

</details>

### Step 725: `Harnessimp: stat mob abdul`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle abdul armorer
Vnum: 9516  Format: new  Race: human  Group: 0  Sex: male  Room: 9629
Count: 1  Killed: 0
Str: 17(17)  Int: 15(15)  Wis: 16(16)  Dex: 16(16)  Con: 17(17)
Hp: 474/474  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 1  Silver: 255  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 2  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pierce
Fighting: (none)
Carry number: 7  Carry weight: 165
Act: npc sentinel warrior no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Abdul the armorer
Long  description: Abdul stands here, waiting to help you.

<<20>>
```

</details>

### Step 726: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[20  4350 -- ] a suit of banded mail
[20  4350 -- ] a suit of brigandine
[25  5850 -- ] a suit of field plate
[ 0   264 -- ] a suit of ringmail
[ 8  1920 -- ] a suit of splintmail
[ 0   375 -- ] a wooden shield
[ 5  1065 -- ] a splinted shield

<<20>>
```

</details>

### Step 727: `Harnessimp: goto 9630`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mercenary's Guild [Room 9630]
  This guild is frowned upon by most of the population of New Thalos, but
the laws of supply and demand are irresistable. People come here when
they feel unable or are unwilling to fight their own battles. For a
small fee you may hire henchman.

<<20>>
```

</details>

### Step 728: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mercenary's Guild [Room 9630]
  This guild is frowned upon by most of the population of New Thalos, but
the laws of supply and demand are irresistable. People come here when
they feel unable or are unwilling to fight their own battles. For a
small fee you may hire henchman.

<<20>>
```

</details>

### Step 729: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9630:
North - East Main Street (room 9529)

<<20>>
```

</details>

### Step 730: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Mercenary's Guild'
Area: 'New Thalos'
Vnum: 9630  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This guild is frowned upon by most of the population of New Thalos, but
the laws of supply and demand are irresistable. People come here when
they feel unable or are unwilling to fight their own battles. For a
small fee you may hire henchman.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9632.  Key: -1.  Exit flags: 3.
Keyword: 'secret door'.  Description: You notice some small scratches in the floor next to the eastern wall.

<<20>>
```

</details>

### Step 731: `Harnessimp: goto 9631`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Mercenary's Guild [Room 9631]
  This is the storage room for the mercenaries to be hired.
A mercenary stands here waiting for a job.

<<20>>
```

</details>

### Step 732: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Mercenary's Guild [Room 9631]
  This is the storage room for the mercenaries to be hired.
A mercenary stands here waiting for a job.

<<20>>
```

</details>

### Step 733: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9631:
None.

<<20>>
```

</details>

### Step 734: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Name: 'The Mercenary's Guild'
Area: 'New Thalos'
Vnum: 9631  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
This is the storage room for the mercenaries to be hired.
Characters: harnessimp oldstyle.
Objects:   .

<<20>>
```

</details>

### Step 735: `Harnessimp: look mercenary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see an assassin down on his luck looking to be freelanced out.
The mercenary is in excellent condition.

<<20>>
```

</details>

### Step 736: `Harnessimp: stat mob mercenary`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle mercenary
Vnum: 9564  Format: new  Race: human  Group: 0  Sex: male  Room: 9631
Count: 1  Killed: 0
Str: 13(13)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 13(13)
Hp: 75/75  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel warrior no_align
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mercenary
Long  description: A mercenary stands here waiting for a job.

<<20>>
```

</details>

### Step 737: `Harnessimp: goto 9632`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to the Thieves' Guild [Room 9632]
  This small, dark room has a single torch mounted in the wall for light.
There is a small wooden bench and a book lying on it. The assassin
guarding the entrance from 'outsiders' stands as you walk in.
The Guard for the Guild of theives stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 738: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to the Thieves' Guild [Room 9632]
  This small, dark room has a single torch mounted in the wall for light.
There is a small wooden bench and a book lying on it. The assassin
guarding the entrance from 'outsiders' stands as you walk in.
The Guard for the Guild of theives stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 739: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9632:
South - The Filthy Unicorn (room 9639)
West  - The Mercenary's Guild (room 9630)

<<20>>
```

</details>

### Step 740: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Thieves' Guild'
Area: 'New Thalos'
Vnum: 9632  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This small, dark room has a single torch mounted in the wall for light.
There is a small wooden bench and a book lying on it. The assassin
guarding the entrance from 'outsiders' stands as you walk in.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9639.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9630.  Key: -1.  Exit flags: 1.
Keyword: 'secret door'.  Description: (none).

<<20>>
```

</details>

### Step 741: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 742: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9632
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 31/31  Mana: 101/101  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 743: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a thief dressed all in black, he quickly stands as you enter
and steps to bar your way. You notice his hands resting on two sheafs.
The guildguard is in excellent condition.

<<20>>
```

</details>

### Step 744: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle thief guildguard
Vnum: 9559  Format: new  Race: human  Group: 0  Sex: male  Room: 9632
Count: 1  Killed: 0
Str: 17(17)  Int: 16(16)  Wis: 15(15)  Dex: 19(19)  Con: 17(17)
Hp: 387/387  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: 0  Gold: 2  Silver: 232  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 30
Hit: 2  Dam: 8  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel thief warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildguard
Long  description: The Guard for the Guild of theives stands here.

<<20>>
```

</details>

### Step 745: `Harnessimp: goto 9633`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Whet Stone [Room 9633]
  Very large men with very large swords drink beer from very large mugs. Every-
thing in this room is BIG. The large round tables are scuffed and nicked from
the numerous bar brawls that have sprung up. It might be a good idea to hold
your tounge for a while as you soak up the atmosphere. There is an exit to
the east where the master swordsman awaits pupils to train with.

<<20>>
```

</details>

### Step 746: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Whet Stone [Room 9633]
  Very large men with very large swords drink beer from very large mugs. Every-
thing in this room is BIG. The large round tables are scuffed and nicked from
the numerous bar brawls that have sprung up. It might be a good idea to hold
your tounge for a while as you soak up the atmosphere. There is an exit to
the east where the master swordsman awaits pupils to train with.

<<20>>
```

</details>

### Step 747: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9633:
North - Entrance to the Guild of Warriors' (room 9626)
East  - Tournament and Practice Yard (room 9634)

<<20>>
```

</details>

### Step 748: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Whet Stone'
Area: 'New Thalos'
Vnum: 9633  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Very large men with very large swords drink beer from very large mugs. Every-
thing in this room is BIG. The large round tables are scuffed and nicked from
the numerous bar brawls that have sprung up. It might be a good idea to hold
your tounge for a while as you soak up the atmosphere. There is an exit to
the east where the master swordsman awaits pupils to train with.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9626.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9634.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 749: `Harnessimp: goto 9634`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tournament and Practice Yard [Room 9634]
  This is a wide expanse of grass filled with dummies, punching bags and
swordpupils. To the north you see a man dressed in black robes, unlike
his iron clad comrades, who you assume to be your master.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 750: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tournament and Practice Yard [Room 9634]
  This is a wide expanse of grass filled with dummies, punching bags and
swordpupils. To the north you see a man dressed in black robes, unlike
his iron clad comrades, who you assume to be your master.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 751: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9634:
West  - The Whet Stone (room 9633)

<<20>>
```

</details>

### Step 752: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Tournament and Practice Yard'
Area: 'New Thalos'
Vnum: 9634  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 124.
Description:
This is a wide expanse of grass filled with dummies, punching bags and
swordpupils. To the north you see a man dressed in black robes, unlike
his iron clad comrades, who you assume to be your master.
Characters: harnessimp warrior.
Objects:   .
Door: 1.  To: 9573.  Key: -1.  Exit flags: 3.
Keyword: 'secret door'.  Description: You see the grass near the base of the wall here is slightly torn.
Door: 3.  To: 9633.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 753: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A smaller man dressed in nothing but a tunic stands here waiting to train you.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 754: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: warrior guildmaster
Vnum: 9502  Format: new  Race: human  Group: 0  Sex: male  Room: 9634
Count: 1  Killed: 0
Str: 24(24)  Int: 20(20)  Wis: 21(21)  Dex: 23(23)  Con: 23(23)
Hp: 30001/30001  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 40  Class: mobile  Align: 0  Gold: 149  Silver: 2858  Exp: 0
Armor: pierce: -240  bash: -240  slash: -240  magic: -240
Hit: 25  Dam: 38  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  digestion
Fighting: (none)
Carry number: 0  Carry weight: 34
Act: npc sentinel train practice warrior no_purge skill_train
Comm: no_shout no_tell no_channels
Offense: area attack bash disarm dodge fast kick parry
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildmaster
Long  description: Your guildmaster stands here.

<<20>>
```

</details>

### Step 755: `Harnessimp: goto 9635`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Bread Stand [Room 9635]
  A small stand has been set up here, showing the shopkeep's humble
selection. You notice he has added a few things to his list.
The baker stands here playing solitaire.

<<20>>
```

</details>

### Step 756: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Bread Stand [Room 9635]
  A small stand has been set up here, showing the shopkeep's humble
selection. You notice he has added a few things to his list.
The baker stands here playing solitaire.

<<20>>
```

</details>

### Step 757: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9635:
North - The Southwestern Market Square (room 9508)

<<20>>
```

</details>

### Step 758: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The Bread Stand'
Area: 'New Thalos'
Vnum: 9635  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
A small stand has been set up here, showing the shopkeep's humble
selection. You notice he has added a few things to his list.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 759: `Harnessimp: look baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a large man in a white apron covered in flour from head to toe.
The baker is in excellent condition.

<<20>>
```

</details>

### Step 760: `Harnessimp: stat mob baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle baker
Vnum: 9510  Format: new  Race: human  Group: 0  Sex: male  Room: 9635
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 466/466  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 6  Silver: 65  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 0  Dam: 7  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 5  Carry weight: 6
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the baker
Long  description: The baker stands here playing solitaire.

<<20>>
```

</details>

### Step 761: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0     4 -- ] a hunk of cheese
[ 0     6 -- ] a bread
[ 0    26 -- ] some dry rations
[ 0    55 -- ] some iron rations
[ 0     3 -- ] some nuts

<<20>>
```

</details>

### Step 762: `Harnessimp: goto 9636`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Igor's Implements of Destruction [Room 9636]
  You can't help but shiver as you look at the selection of vicious weapons.
Huge swords and wicked looking axes hang on pegs around the room.  A dwarf
sits at a bench in the back hammering away on his latest creation.  It is
here you can buy rare and exotic items not found in other parts of the world.
A note catches your eye.
Igor stands here doing... something.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 763: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Igor's Implements of Destruction [Room 9636]
  You can't help but shiver as you look at the selection of vicious weapons.
Huge swords and wicked looking axes hang on pegs around the room.  A dwarf
sits at a bench in the back hammering away on his latest creation.  It is
here you can buy rare and exotic items not found in other parts of the world.
A note catches your eye.
Igor stands here doing... something.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 764: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9636:
North - The Southeastern Market Square (room 9507)

<<20>>
```

</details>

### Step 765: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Igor's Implements of Destruction'
Area: 'New Thalos'
Vnum: 9636  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 104.
Description:
You can't help but shiver as you look at the selection of vicious weapons.
Huge swords and wicked looking axes hang on pegs around the room.  A dwarf
sits at a bench in the back hammering away on his latest creation.  It is
here you can buy rare and exotic items not found in other parts of the world.
A note catches your eye.
Extra description keywords: 'note'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9750.  Key: 9591.  Exit flags: 39.
Keyword: 'secret sesame'.  Description: (none).

<<20>>
```

</details>

### Step 766: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

<<20>>
```

</details>

### Step 767: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9636
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 129/129  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 22  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.
The bodyguard has arrived.

<<20>>
```

</details>

### Step 768: `Harnessimp: look igor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a small dwarf with a large hump on his left shoulder.
Igor the weaponsmith is in excellent condition.

Igor the weaponsmith is using:
<held>              a sesame seed

<<20>>
```

</details>

### Step 769: `Harnessimp: stat mob igor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle igor weaponsmith
Vnum: 9517  Format: new  Race: human  Group: 0  Sex: male  Room: 9636
Count: 1  Killed: 0
Str: 17(17)  Int: 15(15)  Wis: 16(16)  Dex: 16(16)  Con: 17(17)
Hp: 478/478  Mana: 158/158  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 800  Gold: 4  Silver: 120  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 2  Dam: 9  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 3d6  Message:  slash
Fighting: (none)
Carry number: 13  Carry weight: 69
Act: npc sentinel warrior no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Igor the weaponsmith
Long  description: Igor stands here doing... something.

<<20>>
```

</details>

### Step 770: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[10   806 -- ] a morningstar
[ 6   140 -- ] an awl-pike
[ 8   351 -- ] a bardiche
[ 2   192 -- ] a bec de corbine
[ 2   192 -- ] a bill-guisarme
[ 2   192 -- ] a fauchard
[ 4   249 -- ] a glaive
[ 3   219 -- ] a guisarme
[ 0   273 -- ] a sickle
[13  1547 -- ] a two-handed bastard sword
[ 5   637 -- ] a scimitar
[11  1105 -- ] a rapier

<<20>>
```

</details>

### Step 771: `Harnessimp: goto 9637`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ye Old Leather Shoppe [Room 9637]
  You are standing on a thick oriental rug surrounded on all sides by racks
of numerous leather goods. A few women sit on leather cushions sewing in
some detail work on custom ordered jackets.  There is a note on the counter.
Aziz the Human Canon stands here.
Stitch, the leather dude reclines in his chair.

<<20>>
```

</details>

### Step 772: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ye Old Leather Shoppe [Room 9637]
  You are standing on a thick oriental rug surrounded on all sides by racks
of numerous leather goods. A few women sit on leather cushions sewing in
some detail work on custom ordered jackets.  There is a note on the counter.
Aziz the Human Canon stands here.
Stitch, the leather dude reclines in his chair.

<<20>>
```

</details>

### Step 773: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9637:
East  - Too dark to tell (room 9566)

<<20>>
```

</details>

### Step 774: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ye Old Leather Shoppe'
Area: 'New Thalos'
Vnum: 9637  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
You are standing on a thick oriental rug surrounded on all sides by racks
of numerous leather goods. A few women sit on leather cushions sewing in
some detail work on custom ordered jackets.  There is a note on the counter.
Extra description keywords: 'note'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9566.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 775: `Harnessimp: look stitch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a small hobbit with his feet kicked up on his desk waiting for
some sucker, um, customer to walk in his store.
Stitch, the leather dude. is in excellent condition.

<<20>>
```

</details>

### Step 776: `Harnessimp: stat mob stitch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle stitch
Vnum: 9584  Format: new  Race: human  Group: 0  Sex: male  Room: 9637
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 354/354  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 3  Silver: 206  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 12  Carry weight: 46
Act: npc sentinel wimpy no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Stitch, the leather dude.
Long  description: Stitch, the leather dude reclines in his chair.

<<20>>
```

</details>

### Step 777: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0   113 -- ] a buckler
[ 0   151 -- ] a leather jacket
[ 0    75 -- ] a pair of leather sleeves
[ 0    75 -- ] a leather cap
[ 0    75 -- ] a pair of leather pants
[ 0    75 -- ] a pair of leather gloves
[ 0    75 -- ] a pair of padded leather boots
[ 0   357 -- ] a studded leather jacket
[ 0   176 -- ] a pair of studded leather sleeves
[ 0   176 -- ] a pair of studded leather pants
[ 0   176 -- ] a pair of studded leather gloves
[ 0   262 -- ] a leather shield

<<20>>
```

</details>

### Step 778: `Harnessimp: goto 9638`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Smuggler's Inn [Room 9638]
  You are inside a filthy inn, that seemingly hasn't  been cleaned in decades.
Poker tables line the walls and everyone stares at you as you walk in.
You don't feel very welcome. The bar has numerous knife holes in it
and the bartender leans over waiting for your order.  A large sign, pinned
to the wall by a knife, awaits your inspection.
     A neon-lit juke box sits in the corner of the bar.
A large half-orc with a patch over one eye pours beer behind the counter

<<20>>
```

</details>

### Step 779: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Smuggler's Inn [Room 9638]
  You are inside a filthy inn, that seemingly hasn't  been cleaned in decades.
Poker tables line the walls and everyone stares at you as you walk in.
You don't feel very welcome. The bar has numerous knife holes in it
and the bartender leans over waiting for your order.  A large sign, pinned
to the wall by a knife, awaits your inspection.
     A neon-lit juke box sits in the corner of the bar.
A large half-orc with a patch over one eye pours beer behind the counter

<<20>>
```

</details>

### Step 780: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9638:
West  - Too dark to tell (room 9567)

<<20>>
```

</details>

### Step 781: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Smuggler's Inn'
Area: 'New Thalos'
Vnum: 9638  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are inside a filthy inn, that seemingly hasn't  been cleaned in decades.
Poker tables line the walls and everyone stares at you as you walk in.
You don't feel very welcome. The bar has numerous knife holes in it
and the bartender leans over waiting for your order.  A large sign, pinned
to the wall by a knife, awaits your inspection.
Extra description keywords: 'sign'.
Characters: harnessimp oldstyle.
Objects:    juke.
Door: 3.  To: 9567.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 782: `Harnessimp: look patch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a really big guy here who seems to have lost an eye in one manner
or another.
Patch the bartender is in excellent condition.

<<20>>
```

</details>

### Step 783: `Harnessimp: stat mob patch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle patch bartender
Vnum: 9583  Format: new  Race: human  Group: 0  Sex: male  Room: 9638
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 353/353  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 1  Silver: 149  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 11
Act: npc sentinel wimpy no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Patch the bartender
Long  description: A large half-orc with a patch over one eye pours beer behind the counter

<<20>>
```

</details>

### Step 784: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0     6 -- ] a flaming scorpion
[ 0   132 -- ] a barrel of beer
[ 0    13 -- ] a shot

<<20>>
```

</details>

### Step 785: `Harnessimp: goto 9639`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Filthy Unicorn [Room 9639]
  A draft chills your bones as you enter, though you see no open window or
door. Hooded figures lurk around in the shadows and speak in low voices.
A flash of steel lets you know that weapons are in great abundance
in this crowd. As you quickly check your beltpouch you notice
a small staircase leading down.

<<20>>
```

</details>

### Step 786: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Filthy Unicorn [Room 9639]
  A draft chills your bones as you enter, though you see no open window or
door. Hooded figures lurk around in the shadows and speak in low voices.
A flash of steel lets you know that weapons are in great abundance
in this crowd. As you quickly check your beltpouch you notice
a small staircase leading down.

<<20>>
```

</details>

### Step 787: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9639:
North - Too dark to tell (room 9632)
Down  - The Secret Yard (room 9646)

<<20>>
```

</details>

### Step 788: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Filthy Unicorn'
Area: 'New Thalos'
Vnum: 9639  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A draft chills your bones as you enter, though you see no open window or
door. Hooded figures lurk around in the shadows and speak in low voices.
A flash of steel lets you know that weapons are in great abundance
in this crowd. As you quickly check your beltpouch you notice
a small staircase leading down.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9632.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9646.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 789: `Harnessimp: goto 9640`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Warehouse [Room 9640]
  You are standing in a large room used to store merchandise made in the
city before it is shipped off. All the items here are made in New Thalos
and shipped to other parts of the land.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 790: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Warehouse [Room 9640]
  You are standing in a large room used to store merchandise made in the
city before it is shipped off. All the items here are made in New Thalos
and shipped to other parts of the land.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 791: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9640:
East  - Warehouse (room 9641)
South - West Ishtar Drive (room 9533)

<<20>>
```

</details>

### Step 792: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Warehouse'
Area: 'New Thalos'
Vnum: 9640  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in a large room used to store merchandise made in the
city before it is shipped off. All the items here are made in New Thalos
and shipped to other parts of the land.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9641.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9533.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 793: `Harnessimp: goto 9641`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Warehouse [Room 9641]
  Men walk to and fro counting crates and writing down their findings. This
area of the warehouse is used for storing the raw materials brought in
from areas outside the city. These goods are then delivered to the various
guilds. The export area of the warehouses is to the south.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 794: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Warehouse [Room 9641]
  Men walk to and fro counting crates and writing down their findings. This
area of the warehouse is used for storing the raw materials brought in
from areas outside the city. These goods are then delivered to the various
guilds. The export area of the warehouses is to the south.
A strong dockworker walks by moving crates.

<<20>>
```

</details>

### Step 795: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9641:
South - West Ishtar Drive (room 9534)
West  - Warehouse (room 9640)

<<20>>
```

</details>

### Step 796: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Warehouse'
Area: 'New Thalos'
Vnum: 9641  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Men walk to and fro counting crates and writing down their findings. This
area of the warehouse is used for storing the raw materials brought in
from areas outside the city. These goods are then delivered to the various
guilds. The export area of the warehouses is to the south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9534.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9640.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 797: `Harnessimp: goto 9642`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Shipwright [Room 9642]
  The wood under you feet creaks from years of being soaked in saltwater. An
old man with a curly, grey beard stand behind a small counter waiting to
take your order. Behind him are mounted various model sailboats and large
fish.  There is a large poster stapled to the counter.
An old captain rests here carving on a stick.

<<20>>
```

</details>

### Step 798: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Shipwright [Room 9642]
  The wood under you feet creaks from years of being soaked in saltwater. An
old man with a curly, grey beard stand behind a small counter waiting to
take your order. Behind him are mounted various model sailboats and large
fish.  There is a large poster stapled to the counter.
An old captain rests here carving on a stick.

<<20>>
```

</details>

### Step 799: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9642:
East  - Drafting Room (room 9643)
South - West Ishtar Drive (room 9535)

<<20>>
```

</details>

### Step 800: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Shipwright'
Area: 'New Thalos'
Vnum: 9642  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
The wood under you feet creaks from years of being soaked in saltwater. An
old man with a curly, grey beard stand behind a small counter waiting to
take your order. Behind him are mounted various model sailboats and large
fish.  There is a large poster stapled to the counter.
Extra description keywords: 'note poster'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9643.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9535.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 801: `Harnessimp: look shipwright`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see the shipwright of New Thalos, waiting to make someone a boat. He
beams a smile at you through his beard as you walk in.
The shipwright is in excellent condition.

<<20>>
```

</details>

### Step 802: `Harnessimp: stat mob shipwright`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle shipwright captain
Vnum: 9565  Format: new  Race: human  Group: 0  Sex: male  Room: 9642
Count: 1  Killed: 0
Str: 16(16)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 17(17)
Hp: 901/901  Mana: 180/180  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 0  Gold: 6  Silver: 694  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 1  Dam: 10  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 13
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the shipwright
Long  description: An old captain rests here carving on a stick.

<<20>>
```

</details>

### Step 803: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0   353 -- ] a leather jerkin
[ 0   178 -- ] a leather cap

<<20>>
```

</details>

### Step 804: `Harnessimp: goto 9643`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Drafting Room [Room 9643]
  The walls are covered with paper sketchings of hull designs. This room is
used by the shipwright to build his creations on paper before making
a single cut in wood.

<<20>>
```

</details>

### Step 805: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Drafting Room [Room 9643]
  The walls are covered with paper sketchings of hull designs. This room is
used by the shipwright to build his creations on paper before making
a single cut in wood.

<<20>>
```

</details>

### Step 806: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9643:
West  - Shipwright (room 9642)

<<20>>
```

</details>

### Step 807: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Drafting Room'
Area: 'New Thalos'
Vnum: 9643  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The walls are covered with paper sketchings of hull designs. This room is
used by the shipwright to build his creations on paper before making
a single cut in wood.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9642.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 808: `Harnessimp: goto 9644`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Forge [Room 9644]
  Very much like the weaponsmith this man deals in the molding of metal. It
seems that most of his creations deal with horses. On the walls you see
several horseshoes made of iron. The room is hot, hotter than the desert
just south of here, and one wonders how the smithy can stand it.  Some
letters have been burned into the wooden wall.
The blacksmith stands here pumping air into his fire.

<<20>>
```

</details>

### Step 809: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Forge [Room 9644]
  Very much like the weaponsmith this man deals in the molding of metal. It
seems that most of his creations deal with horses. On the walls you see
several horseshoes made of iron. The room is hot, hotter than the desert
just south of here, and one wonders how the smithy can stand it.  Some
letters have been burned into the wooden wall.
The blacksmith stands here pumping air into his fire.

<<20>>
```

</details>

### Step 810: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9644:
South - East Ishtar Drive (room 9537)

<<20>>
```

</details>

### Step 811: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Forge'
Area: 'New Thalos'
Vnum: 9644  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 124.
Description:
Very much like the weaponsmith this man deals in the molding of metal. It
seems that most of his creations deal with horses. On the walls you see
several horseshoes made of iron. The room is hot, hotter than the desert
just south of here, and one wonders how the smithy can stand it.  Some
letters have been burned into the wooden wall.
Extra description keywords: 'letters wall'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9537.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 812: `Harnessimp: look blacksmith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a large human, dripping in sweat, standing before you. He takes a
break from his swealtering work to bid you welcome.
The blacksmith is in excellent condition.

<<20>>
```

</details>

### Step 813: `Harnessimp: stat mob blacksmith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle blacksmith
Vnum: 9566  Format: new  Race: human  Group: 0  Sex: male  Room: 9644
Count: 1  Killed: 0
Str: 16(16)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 17(17)
Hp: 894/894  Mana: 183/183  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 0  Gold: 3  Silver: 376  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 1  Dam: 10  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 3  Carry weight: 10
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the blacksmith
Long  description: The blacksmith stands here pumping air into his fire.

<<20>>
```

</details>

### Step 814: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 5   750 -- ] a horse shoe
[ 0  1500 -- ] a saddle
[ 0   262 -- ] a riding crop

<<20>>
```

</details>

### Step 815: `Harnessimp: goto 9645`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Royal Stables [Room 9645]
  Nothing you wouldn't expect is here. Several stalls hold the Sultan's
choice Arabian Stallions, and each has its own trough for drinking.
A small boy wanders in sometimes with a shovel to remove the offensive
by-product of such beasts.
A horse stands here.
A horse stands here.
A horse stands here.
A horse stands here.
A horse stands here.

<<20>>
```

</details>

### Step 816: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Royal Stables [Room 9645]
  Nothing you wouldn't expect is here. Several stalls hold the Sultan's
choice Arabian Stallions, and each has its own trough for drinking.
A small boy wanders in sometimes with a shovel to remove the offensive
by-product of such beasts.
A horse stands here.
A horse stands here.
A horse stands here.
A horse stands here.
A horse stands here.

<<20>>
```

</details>

### Step 817: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9645:
East  - The Hay Loft (room 9649)
South - East Ishtar Drive (room 9539)

<<20>>
```

</details>

### Step 818: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Royal Stables'
Area: 'New Thalos'
Vnum: 9645  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Nothing you wouldn't expect is here. Several stalls hold the Sultan's
choice Arabian Stallions, and each has its own trough for drinking.
A small boy wanders in sometimes with a shovel to remove the offensive
by-product of such beasts.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9649.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9539.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 819: `Harnessimp: look horse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see one of the fine arabian beasts known about the land.
A horse is in excellent condition.

<<20>>
```

</details>

### Step 820: `Harnessimp: stat mob horse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle horse
Vnum: 9567  Format: new  Race: human  Group: 0  Sex: male  Room: 9645
Count: 6  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 56/56  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a horse
Long  description: A horse stands here.

<<20>>
```

</details>

### Step 821: `Harnessimp: goto 9646`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Secret Yard [Room 9646]
  This is a hidden yard known to only a few people in New Thalos. Here you
may train in the arts of stealing, picking locks, and becoming almost
invisible. A small staircase leads back up to the unicorn.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 822: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Secret Yard [Room 9646]
  This is a hidden yard known to only a few people in New Thalos. Here you
may train in the arts of stealing, picking locks, and becoming almost
invisible. A small staircase leads back up to the unicorn.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 823: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9646:
Up    - The Filthy Unicorn (room 9639)

<<20>>
```

</details>

### Step 824: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Secret Yard'
Area: 'New Thalos'
Vnum: 9646  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a hidden yard known to only a few people in New Thalos. Here you
may train in the arts of stealing, picking locks, and becoming almost
invisible. A small staircase leads back up to the unicorn.
Characters: harnessimp thief.
Objects:   .
Door: 2.  To: 9589.  Key: -1.  Exit flags: 3.
Keyword: 'secret door'.  Description: You see some small scratches in the wall to the south.
Door: 4.  To: 9639.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 825: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small elf dressed in black rests in the corner. As you enter he grabs
a knife an throws it at you. It lands the wall next to your left ear. We
will now begin, is all he says.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 826: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: thief guildmaster
Vnum: 9503  Format: new  Race: elf  Group: 0  Sex: male  Room: 9646
Count: 1  Killed: 0
Str: 24(24)  Int: 20(20)  Wis: 21(21)  Dex: 23(23)  Con: 23(23)
Hp: 30001/30001  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 40  Class: mobile  Align: -100  Gold: 457  Silver: 3565  Exp: 0
Armor: pierce: -240  bash: -240  slash: -240  magic: -240
Hit: 20  Dam: 18  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  digestion
Fighting: (none)
Carry number: 0  Carry weight: 53
Act: npc sentinel train practice warrior no_purge skill_train
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge fast kick_dirt parry trip
Immune: summon charm magic weapon
Resist: charm
Vulnerable: iron
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildmaster
Long  description: Your guildmaster stands here.

<<20>>
```

</details>

### Step 827: `Harnessimp: goto 9647`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Dump [Room 9647]
  This is the place where the people of the city dump their trash. Due to
the constant winds blowing down the moutains the smell is usually blown
outside the walls and over the desert.

<<20>>
```

</details>

### Step 828: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Dump [Room 9647]
  This is the place where the people of the city dump their trash. Due to
the constant winds blowing down the moutains the smell is usually blown
outside the walls and over the desert.

<<20>>
```

</details>

### Step 829: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9647:
South - East Ishtar Drive (room 9542)

<<20>>
```

</details>

### Step 830: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Dump'
Area: 'New Thalos'
Vnum: 9647  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the place where the people of the city dump their trash. Due to
the constant winds blowing down the moutains the smell is usually blown
outside the walls and over the desert.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9542.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 831: `Harnessimp: goto 9648`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Mage's Laboratory [Room 9648]
  You stand in the top of an old stone tower. Along the walls hundreds of
potions, scroll, and wands lie in disarray. The man you see before you
sits hunched over a small wooden table with two beakers of bubbling
liquid in front of him. He looks up as you enter and smiles broadly.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 832: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Mage's Laboratory [Room 9648]
  You stand in the top of an old stone tower. Along the walls hundreds of
potions, scroll, and wands lie in disarray. The man you see before you
sits hunched over a small wooden table with two beakers of bubbling
liquid in front of him. He looks up as you enter and smiles broadly.
Your guildmaster stands here.

<<20>>
```

</details>

### Step 833: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9648:
Down  - Base of the Tower (room 9617)

<<20>>
```

</details>

### Step 834: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Mage's Laboratory'
Area: 'New Thalos'
Vnum: 9648  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in the top of an old stone tower. Along the walls hundreds of
potions, scroll, and wands lie in disarray. The man you see before you
sits hunched over a small wooden table with two beakers of bubbling
liquid in front of him. He looks up as you enter and smiles broadly.
Characters: harnessimp mage.
Objects:   .
Door: 5.  To: 9617.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 835: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
An old man peering through ancient tomes rests here.
The guildmaster is in excellent condition.

<<20>>
```

</details>

### Step 836: `Harnessimp: stat mob mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: mage guildmaster
Vnum: 9500  Format: new  Race: human  Group: 0  Sex: male  Room: 9648
Count: 1  Killed: 0
Str: 20(20)  Int: 24(24)  Wis: 21(21)  Dex: 24(24)  Con: 21(21)
Hp: 30001/30001  Mana: 500/500  Move: 100/100  Practices: 0
Lv: 40  Class: mobile  Align: 0  Gold: 163  Silver: 4631  Exp: 0
Armor: pierce: -255  bash: -255  slash: -255  magic: -255
Hit: 13  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 5d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 52
Act: npc sentinel train practice mage no_purge skill_train
Comm: no_shout no_tell no_channels
Offense: dodge fast trip
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guildmaster
Long  description: Your guildmaster stands here.

<<20>>
```

</details>

### Step 837: `Harnessimp: goto 9649`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Hay Loft [Room 9649]
  Not as big as the ones you see on farms in the country, this hay loft
serves as a storage area for the horses in the stables. The young boy
you saw with the shovel seems to have taken up residence on the second
story.
A horse stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 838: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Hay Loft [Room 9649]
  Not as big as the ones you see on farms in the country, this hay loft
serves as a storage area for the horses in the stables. The young boy
you saw with the shovel seems to have taken up residence on the second
story.
A horse stands here.
A vulture circles above you.

<<20>>
```

</details>

### Step 839: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9649:
West  - The Royal Stables (room 9645)

<<20>>
```

</details>

### Step 840: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Hay Loft'
Area: 'New Thalos'
Vnum: 9649  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Not as big as the ones you see on farms in the country, this hay loft
serves as a storage area for the horses in the stables. The young boy
you saw with the shovel seems to have taken up residence on the second
story.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 3.  To: 9645.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 841: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 842: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9649
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 29/29  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 843: `Harnessimp: goto 9650`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Grand Entrance [Room 9650]
  Nowhere have you seen such an obscene display of wealth than in this
corridor. The shag carpeting under your feet makes it seem as if you are
walking on a cloud. Platinum candelabras hang delicately from the ceiling
casting light on the ancient tapestries adorning the walls. The crick
in your neck tells you it's time to stop staring. To the west the
numerous halls of the palace begin and the gate lies to the east.

<<20>>
```

</details>

### Step 844: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Grand Entrance [Room 9650]
  Nowhere have you seen such an obscene display of wealth than in this
corridor. The shag carpeting under your feet makes it seem as if you are
walking on a cloud. Platinum candelabras hang delicately from the ceiling
casting light on the ancient tapestries adorning the walls. The crick
in your neck tells you it's time to stop staring. To the west the
numerous halls of the palace begin and the gate lies to the east.

<<20>>
```

</details>

### Step 845: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9650:
North - Guard House (room 9660)
East  - The Palace Gate (room 9658)
South - Guard House (room 9657)
West  - Hall (room 9705)

<<20>>
```

</details>

### Step 846: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'The Grand Entrance'
Area: 'New Thalos'
Vnum: 9650  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Nowhere have you seen such an obscene display of wealth than in this
corridor. The shag carpeting under your feet makes it seem as if you are
walking on a cloud. Platinum candelabras hang delicately from the ceiling
casting light on the ancient tapestries adorning the walls. The crick
in your neck tells you it's time to stop staring. To the west the
numerous halls of the palace begin and the gate lies to the east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9660.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9658.  Key: 9500.  Exit flags: 33.
Keyword: 'gate'.  Description: (none).
Door: 2.  To: 9657.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9705.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 847: `Harnessimp: goto 9651`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Library [Room 9651]
  This building holds the vast collection of books and documents that
have been brought here by the committee appointed to recover the
lost knowledge of Thalos.  Rows of shelves, filled with book in every
condition, lines the walls.  The air has the aroma of old parchment and
glue.

<<20>>
```

</details>

### Step 848: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Library [Room 9651]
  This building holds the vast collection of books and documents that
have been brought here by the committee appointed to recover the
lost knowledge of Thalos.  Rows of shelves, filled with book in every
condition, lines the walls.  The air has the aroma of old parchment and
glue.

<<20>>
```

</details>

### Step 849: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9651:
East  - Kali Row (room 9555)

<<20>>
```

</details>

### Step 850: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Library'
Area: 'New Thalos'
Vnum: 9651  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This building holds the vast collection of books and documents that
have been brought here by the committee appointed to recover the
lost knowledge of Thalos.  Rows of shelves, filled with book in every
condition, lines the walls.  The air has the aroma of old parchment and
glue.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9555.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 851: `Harnessimp: goto 9652`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dance Hall [Room 9652]
  You seem to have missed a huge party.  The janitors are here cleaning up
the confetti and cigarette butts.  Hundreds of empty beer mugs on the
tables surrounding the dance floor suggest that the citizens love their
drink.  There is still a banner on the wall.

<<20>>
```

</details>

### Step 852: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dance Hall [Room 9652]
  You seem to have missed a huge party.  The janitors are here cleaning up
the confetti and cigarette butts.  Hundreds of empty beer mugs on the
tables surrounding the dance floor suggest that the citizens love their
drink.  There is still a banner on the wall.

<<20>>
```

</details>

### Step 853: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9652:
East  - Kali Row (room 9556)

<<20>>
```

</details>

### Step 854: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Dance Hall'
Area: 'New Thalos'
Vnum: 9652  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You seem to have missed a huge party.  The janitors are here cleaning up
the confetti and cigarette butts.  Hundreds of empty beer mugs on the
tables surrounding the dance floor suggest that the citizens love their
drink.  There is still a banner on the wall.
Extra description keywords: 'banner'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9556.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 855: `Harnessimp: goto 9653`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Jail [Room 9653]
  You are in jail. For some reason the god's feel you've screwed up
pretty bad and should be put away safely for a while.

<<20>>
```

</details>

### Step 856: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Jail [Room 9653]
  You are in jail. For some reason the god's feel you've screwed up
pretty bad and should be put away safely for a while.

<<20>>
```

</details>

### Step 857: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9653:
North - West Casbah (room 9544)

<<20>>
```

</details>

### Step 858: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Jail'
Area: 'New Thalos'
Vnum: 9653  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 120.
Description:
You are in jail. For some reason the god's feel you've screwed up
pretty bad and should be put away safely for a while.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9544.  Key: 9593.  Exit flags: 33.
Keyword: 'secret gate'.  Description: (none).

<<20>>
```

</details>

### Step 859: `Harnessimp: goto 9654`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
City Hall [Room 9654]
  You stand inside the administrative head of the city. Here the decisions
regarding city policy are made. Although the Sultan's word is law, he
usually spends his time on affairs outside the city wall.
The Mayor of New Thalos stands here.

<<20>>
```

</details>

### Step 860: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
City Hall [Room 9654]
  You stand inside the administrative head of the city. Here the decisions
regarding city policy are made. Although the Sultan's word is law, he
usually spends his time on affairs outside the city wall.
The Mayor of New Thalos stands here.

<<20>>
```

</details>

### Step 861: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9654:
North - West Casbah (room 9545)

<<20>>
```

</details>

### Step 862: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'City Hall'
Area: 'New Thalos'
Vnum: 9654  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand inside the administrative head of the city. Here the decisions
regarding city policy are made. Although the Sultan's word is law, he
usually spends his time on affairs outside the city wall.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9545.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 863: `Harnessimp: look mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a chubby hobbit dressed in his best suit.
The mayor is in excellent condition.

<<20>>
```

</details>

### Step 864: `Harnessimp: stat mob mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle mayor
Vnum: 9589  Format: new  Race: human  Group: 0  Sex: male  Room: 9654
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 349/349  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 1000  Gold: 1  Silver: 115  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d8  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 4
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mayor
Long  description: The Mayor of New Thalos stands here.

<<20>>
```

</details>

### Step 865: `Harnessimp: goto 9655`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Boyer/Fletcher's [Room 9655]
  The walls in this room are covered with pegs that hold various types of
bows.  There are few people working here, lending to the fact that
the skills are rare to come by in the general populous.  A few boys are
busy in the corner preparing feathers for the fine shafts used in making
arrows.  Some Elven craftsmen are carefuly inspecting each bow as it is
finished.
A vulture circles above you.

<<20>>
```

</details>

### Step 866: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Boyer/Fletcher's [Room 9655]
  The walls in this room are covered with pegs that hold various types of
bows.  There are few people working here, lending to the fact that
the skills are rare to come by in the general populous.  A few boys are
busy in the corner preparing feathers for the fine shafts used in making
arrows.  Some Elven craftsmen are carefuly inspecting each bow as it is
finished.
A vulture circles above you.

<<20>>
```

</details>

### Step 867: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9655:
East  - Guildsman's Row (room 9560)

<<20>>
```

</details>

### Step 868: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Boyer/Fletcher's'
Area: 'New Thalos'
Vnum: 9655  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The walls in this room are covered with pegs that hold various types of
bows.  There are few people working here, lending to the fact that
the skills are rare to come by in the general populous.  A few boys are
busy in the corner preparing feathers for the fine shafts used in making
arrows.  Some Elven craftsmen are carefuly inspecting each bow as it is
finished.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9560.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 869: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 870: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9655
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 29/29  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 871: `Harnessimp: goto 9656`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Mason's [Room 9656]
  There is no doubt that the Dwarves here know what they're doing.  They
have been invaluable in the building of this beautiful city.  Here they
are hard at work doing what they do best.  The hammers fly in a blur as
these talented craftsmen work the stone into ornate bricks, pillars, trim,
and many other forms.

<<20>>
```

</details>

### Step 872: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Mason's [Room 9656]
  There is no doubt that the Dwarves here know what they're doing.  They
have been invaluable in the building of this beautiful city.  Here they
are hard at work doing what they do best.  The hammers fly in a blur as
these talented craftsmen work the stone into ornate bricks, pillars, trim,
and many other forms.

<<20>>
```

</details>

### Step 873: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9656:
West  - Guildsman's Row (room 9560)

<<20>>
```

</details>

### Step 874: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Mason's'
Area: 'New Thalos'
Vnum: 9656  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
There is no doubt that the Dwarves here know what they're doing.  They
have been invaluable in the building of this beautiful city.  Here they
are hard at work doing what they do best.  The hammers fly in a blur as
these talented craftsmen work the stone into ornate bricks, pillars, trim,
and many other forms.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9560.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 875: `Harnessimp: goto 9657`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guard House [Room 9657]
  You stand inside the southern of the two main guard houses. The stone
interior has a spartan look to it, only the bare neccesities. A few
weapons are mounted on the walls in case they might be needed.

<<20>>
```

</details>

### Step 876: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guard House [Room 9657]
  You stand inside the southern of the two main guard houses. The stone
interior has a spartan look to it, only the bare neccesities. A few
weapons are mounted on the walls in case they might be needed.

<<20>>
```

</details>

### Step 877: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9657:
North - The Grand Entrance (room 9650)

<<20>>
```

</details>

### Step 878: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Guard House'
Area: 'New Thalos'
Vnum: 9657  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand inside the southern of the two main guard houses. The stone
interior has a spartan look to it, only the bare neccesities. A few
weapons are mounted on the walls in case they might be needed.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9650.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 879: `Harnessimp: goto 9658`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Palace Gate [Room 9658]
  You stand before a magnificantly crafted gate wrought in solid gold. You
gape in awe at the splendor of the spiraling towers beyond the portal. The
ruler of all the eastern lands resides in this fine palace, and he is not
a poor man. The grand entrance lies byond the gate, and Sultan's walk is
to the east.

<<20>>
```

</details>

### Step 880: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Palace Gate [Room 9658]
  You stand before a magnificantly crafted gate wrought in solid gold. You
gape in awe at the splendor of the spiraling towers beyond the portal. The
ruler of all the eastern lands resides in this fine palace, and he is not
a poor man. The grand entrance lies byond the gate, and Sultan's walk is
to the east.

<<20>>
```

</details>

### Step 881: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9658:
East  - Sultan's Walk (room 9520)
West  - The Grand Entrance (room 9650)

<<20>>
```

</details>

### Step 882: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Palace Gate'
Area: 'New Thalos'
Vnum: 9658  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand before a magnificantly crafted gate wrought in solid gold. You
gape in awe at the splendor of the spiraling towers beyond the portal. The
ruler of all the eastern lands resides in this fine palace, and he is not
a poor man. The grand entrance lies byond the gate, and Sultan's walk is
to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9650.  Key: 9500.  Exit flags: 33.
Keyword: 'gate'.  Description: (none).

<<20>>
```

</details>

### Step 883: `Harnessimp: goto 9659`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North-West Tower [Room 9659]
  You stand on one of the four towers guarding the city. The view from here
is great! To the west you see the tall mountains that make up the divide
between here an Midgaard. The Ishtar river slowly flows from that direction.
South you can see the entire city of New Thalos and the Sands of Sorrow
to the south.

<<20>>
```

</details>

### Step 884: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North-West Tower [Room 9659]
  You stand on one of the four towers guarding the city. The view from here
is great! To the west you see the tall mountains that make up the divide
between here an Midgaard. The Ishtar river slowly flows from that direction.
South you can see the entire city of New Thalos and the Sands of Sorrow
to the south.

<<20>>
```

</details>

### Step 885: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9659:
Down  - West Casbah (room 9544)

<<20>>
```

</details>

### Step 886: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'North-West Tower'
Area: 'New Thalos'
Vnum: 9659  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand on one of the four towers guarding the city. The view from here
is great! To the west you see the tall mountains that make up the divide
between here an Midgaard. The Ishtar river slowly flows from that direction.
South you can see the entire city of New Thalos and the Sands of Sorrow
to the south.
Characters: harnessimp.
Objects:   .
Door: 5.  To: 9544.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 887: `Harnessimp: goto 9660`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guard House [Room 9660]
  You stand inside the northern of the two main guard houses. Strong
guards are seated here, playing cards. The stone interior is clean
but bare walled save the weapons and armor mounted in the walls.
The only exit is south.

<<20>>
```

</details>

### Step 888: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guard House [Room 9660]
  You stand inside the northern of the two main guard houses. Strong
guards are seated here, playing cards. The stone interior is clean
but bare walled save the weapons and armor mounted in the walls.
The only exit is south.

<<20>>
```

</details>

### Step 889: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9660:
South - The Grand Entrance (room 9650)

<<20>>
```

</details>

### Step 890: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Guard House'
Area: 'New Thalos'
Vnum: 9660  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand inside the northern of the two main guard houses. Strong
guards are seated here, playing cards. The stone interior is clean
but bare walled save the weapons and armor mounted in the walls.
The only exit is south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9650.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 891: `Harnessimp: goto 9661`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Kitchen [Room 9661]
  Your footsteps echo off the stone tiles of the kitchen. On the south wall
you see the large fireplace and a huge copper pot bubbling merrily. The
chef is busy chopping up greens and other vegetables at the wooden table
for tonight's meal. Servants scurry about grabbing utensils and preparing
fresh hares. A small door leads out into the hall northward and the door
to the dining hall is west.
The chef stands here making dinner.
A servant boy is here running errands.
A servant boy is here running errands.

<<20>>
```

</details>

### Step 892: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Kitchen [Room 9661]
  Your footsteps echo off the stone tiles of the kitchen. On the south wall
you see the large fireplace and a huge copper pot bubbling merrily. The
chef is busy chopping up greens and other vegetables at the wooden table
for tonight's meal. Servants scurry about grabbing utensils and preparing
fresh hares. A small door leads out into the hall northward and the door
to the dining hall is west.
The chef stands here making dinner.
A servant boy is here running errands.
A servant boy is here running errands.

<<20>>
```

</details>

### Step 893: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9661:
West  - Grand Dining Hall (room 9671)

<<20>>
```

</details>

### Step 894: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Kitchen'
Area: 'New Thalos'
Vnum: 9661  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Your footsteps echo off the stone tiles of the kitchen. On the south wall
you see the large fireplace and a huge copper pot bubbling merrily. The
chef is busy chopping up greens and other vegetables at the wooden table
for tonight's meal. Servants scurry about grabbing utensils and preparing
fresh hares. A small door leads out into the hall northward and the door
to the dining hall is west.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9663.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 9671.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 895: `Harnessimp: look servant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small boy running around the halls of the palace.
A servant boy is in excellent condition.

<<20>>
```

</details>

### Step 896: `Harnessimp: stat mob servant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle servant boy
Vnum: 9560  Format: new  Race: human  Group: 0  Sex: male  Room: 9661
Count: 2  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: 0  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a servant boy
Long  description: A servant boy is here running errands.

<<20>>
```

</details>

### Step 897: `Harnessimp: look chef`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a very large human who seems to taste everything he makes.
The chef is in excellent condition.

<<20>>
```

</details>

### Step 898: `Harnessimp: stat mob chef`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle chef
Vnum: 9590  Format: new  Race: human  Group: 0  Sex: male  Room: 9661
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 350/350  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 400  Gold: 3  Silver: 176  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the chef
Long  description: The chef stands here making dinner.

<<20>>
```

</details>

### Step 899: `Harnessimp: goto 9662`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
North-East Tower [Room 9662]
  You stand on one of the four towers guarding the city. To the north you
see the wide plains and then the forest. South of here you see the city
and the great eastern desert beyond.

<<20>>
```

</details>

### Step 900: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
North-East Tower [Room 9662]
  You stand on one of the four towers guarding the city. To the north you
see the wide plains and then the forest. South of here you see the city
and the great eastern desert beyond.

<<20>>
```

</details>

### Step 901: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9662:
Down  - The Casbah (room 9554)

<<20>>
```

</details>

### Step 902: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'North-East Tower'
Area: 'New Thalos'
Vnum: 9662  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand on one of the four towers guarding the city. To the north you
see the wide plains and then the forest. South of here you see the city
and the great eastern desert beyond.
Characters: harnessimp.
Objects:   .
Door: 5.  To: 9554.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 903: `Harnessimp: goto 9663`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9663]
  You are at the eastern end of the southern hallway. A small servants'
entrance give access to the kitchen and the hall continues west.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 904: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9663]
  You are at the eastern end of the southern hallway. A small servants'
entrance give access to the kitchen and the hall continues west.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 905: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9663:
West  - Hall (room 9672)

<<20>>
```

</details>

### Step 906: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9663  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are at the eastern end of the southern hallway. A small servants'
entrance give access to the kitchen and the hall continues west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9661.  Key: -1.  Exit flags: 3.
Keyword: 'door small'.  Description: (none).
Door: 3.  To: 9672.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 907: `Harnessimp: goto 9664`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Tanner's Guild [Room 9664]
  You first notice the pungent smell of freshly tanned leather goods as
you enter this strange place.  The next thing that grabs your attention
is the many colors that these people have transformed the beautiful
skins into.  The people are stretching the leather and cutting it into
the shapes they need.  You notice a small message on a wall.

<<20>>
```

</details>

### Step 908: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Tanner's Guild [Room 9664]
  You first notice the pungent smell of freshly tanned leather goods as
you enter this strange place.  The next thing that grabs your attention
is the many colors that these people have transformed the beautiful
skins into.  The people are stretching the leather and cutting it into
the shapes they need.  You notice a small message on a wall.

<<20>>
```

</details>

### Step 909: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9664:
East  - Guildsman's Row (room 9562)

<<20>>
```

</details>

### Step 910: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Tanner's Guild'
Area: 'New Thalos'
Vnum: 9664  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You first notice the pungent smell of freshly tanned leather goods as
you enter this strange place.  The next thing that grabs your attention
is the many colors that these people have transformed the beautiful
skins into.  The people are stretching the leather and cutting it into
the shapes they need.  You notice a small message on a wall.
Extra description keywords: 'message'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9562.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 911: `Harnessimp: goto 9665`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9665]
  You have come to the eastern end of the northern hallway. The only exit
is west except for the simple wooden door to the north. There is a
golden plaque above the door.

<<20>>
```

</details>

### Step 912: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9665]
  You have come to the eastern end of the northern hallway. The only exit
is west except for the simple wooden door to the north. There is a
golden plaque above the door.

<<20>>
```

</details>

### Step 913: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9665:
North - Shrine of Allah (room 9666)
West  - Hall (room 9674)

<<20>>
```

</details>

### Step 914: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9665  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have come to the eastern end of the northern hallway. The only exit
is west except for the simple wooden door to the north. There is a
golden plaque above the door.
Extra description keywords: 'plaque'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9666.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 9674.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 915: `Harnessimp: goto 9666`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Shrine of Allah [Room 9666]
  As you step into this room you seem to leave the material plane. The
walls here are decorated with beautiful, multi-colored tiles. There
is a strange stillness about the air. You sense the presence of an
almighty being.
(Translucent) (White Aura) Allah is here.

<<20>>
```

</details>

### Step 916: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Shrine of Allah [Room 9666]
  As you step into this room you seem to leave the material plane. The
walls here are decorated with beautiful, multi-colored tiles. There
is a strange stillness about the air. You sense the presence of an
almighty being.
(Translucent) (White Aura) Allah is here.

<<20>>
```

</details>

### Step 917: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9666:
South - Hall (room 9665)

<<20>>
```

</details>

### Step 918: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Shrine of Allah'
Area: 'New Thalos'
Vnum: 9666  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
As you step into this room you seem to leave the material plane. The
walls here are decorated with beautiful, multi-colored tiles. There
is a strange stillness about the air. You sense the presence of an
almighty being.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9665.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 919: `Harnessimp: look allah`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see the all-knowing Allah.
Allah is in excellent condition.

<<20>>
```

</details>

### Step 920: `Harnessimp: stat mob allah`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle allah
Vnum: 9555  Format: new  Race: human  Group: 0  Sex: none  Room: 9666
Count: 1  Killed: 0
Str: 20(20)  Int: 21(21)  Wis: 22(22)  Dex: 19(19)  Con: 20(20)
Hp: 1062/1062  Mana: 275/275  Move: 100/100  Practices: 0
Lv: 32  Class: mobile  Align: 1000  Gold: 10  Silver: 751  Exp: 0
Armor: pierce: -140  bash: -140  slash: -140  magic: 0
Hit: 3  Dam: 14  Saves: 0  Size: tiny  Position: resting  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 7
Act: npc sentinel cleric mage warrior no_align
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis sanctuary pass_door
Master: (none)  Leader: (none)  Pet: (none)
Short description: Allah
Long  description: Allah is here.
Mobile has special procedure spec_cast_cleric.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 32.

<<20>>
```

</details>

### Step 921: `Harnessimp: goto 9667`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside the Northern Gate of New Thalos [Room 9667]
  You stand outside the gate of New Thalos. The city lies to the south, and
wilderness to the north.  The Sands of Sorrow continues to the east
and west.
A vulture circles above you.

<<20>>
```

</details>

### Step 922: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside the Northern Gate of New Thalos [Room 9667]
  You stand outside the gate of New Thalos. The city lies to the south, and
wilderness to the north.  The Sands of Sorrow continues to the east
and west.
A vulture circles above you.

<<20>>
```

</details>

### Step 923: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9667:
North - Too dark to tell (room 9781)
South - Inside the Northern Gate of New Thalos (room 9522)

<<20>>
```

</details>

### Step 924: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Outside the Northern Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9667  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand outside the gate of New Thalos. The city lies to the south, and
wilderness to the north.  The Sands of Sorrow continues to the east
and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9781.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9522.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 925: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look up at this bird, you see the only thing it wants is a corpse.
The vulture is in excellent condition.

<<20>>
```

</details>

### Step 926: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9667
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 29/29  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 927: `Harnessimp: goto 9668`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the Eastern Gate of New Thalos [Room 9668]
  You stand outside the protective walls of the city. The massive iron gate
sits to the west and the unknown awaits you eastward.
A bodyguard stands here.

<<20>>
```

</details>

### Step 928: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the Eastern Gate of New Thalos [Room 9668]
  You stand outside the protective walls of the city. The massive iron gate
sits to the west and the unknown awaits you eastward.
A bodyguard stands here.

<<20>>
```

</details>

### Step 929: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9668:
East  - On a road (room 9790)
South - Too dark to tell (room 9670)
West  - Inside the Eastern Gate of New Thalos (room 9531)

<<20>>
```

</details>

### Step 930: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Outside the Eastern Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9668  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand outside the protective walls of the city. The massive iron gate
sits to the west and the unknown awaits you eastward.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9790.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9670.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9531.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 931: `Harnessimp: look vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 932: `Harnessimp: stat mob vulture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle vulture
Vnum: 9544  Format: new  Race: human  Group: 0  Sex: male  Room: 9790
Count: 13  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 26/26  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vulture
Long  description: A vulture circles above you.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 933: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

<<20>>
```

</details>

### Step 934: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard bodyguard
Vnum: 9592  Format: new  Race: human  Group: 0  Sex: male  Room: 9668
Count: 9  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 144/144  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 25  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the bodyguard
Long  description: A bodyguard stands here.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 935: `Harnessimp: goto 9669`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the West Gate of New Thalos [Room 9669]
  You stand outside the city walls, the iron gate to the east. The city lies
in that direction and the road to Midgaard lies west.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 936: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the West Gate of New Thalos [Room 9669]
  You stand outside the city walls, the iron gate to the east. The city lies
in that direction and the road to Midgaard lies west.
A small harmless feline searches for food.

<<20>>
```

</details>

### Step 937: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9669:
East  - Inside the West Gate of New Thalos (room 9523)
West  - Too dark to tell (room 3532)

<<20>>
```

</details>

### Step 938: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Outside the West Gate of New Thalos'
Area: 'New Thalos'
Vnum: 9669  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand outside the city walls, the iron gate to the east. The city lies
in that direction and the road to Midgaard lies west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9523.  Key: 9501.  Exit flags: 1.
Keyword: 'gate'.  Description: (none).
Door: 3.  To: 3532.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 939: `Harnessimp: look alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small starved cat.
The alley cat is in excellent condition.

<<20>>
```

</details>

### Step 940: `Harnessimp: stat mob alley`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle alley cat feline
Vnum: 9543  Format: new  Race: human  Group: 0  Sex: male  Room: 9669
Count: 6  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 30/30  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -10  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the alley cat
Long  description: A small harmless feline searches for food.

<<20>>
```

</details>

### Step 941: `Harnessimp: goto 9670`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the wall [Room 9670]
  You are in a small clearing outside the east wall of the city. The
ground seems well trodden but you can see no apparent exit save that
north.

<<20>>
```

</details>

### Step 942: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the wall [Room 9670]
  You are in a small clearing outside the east wall of the city. The
ground seems well trodden but you can see no apparent exit save that
north.

<<20>>
```

</details>

### Step 943: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9670:
North - Outside the Eastern Gate of New Thalos (room 9668)

<<20>>
```

</details>

### Step 944: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Outside the wall'
Area: 'New Thalos'
Vnum: 9670  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a small clearing outside the east wall of the city. The
ground seems well trodden but you can see no apparent exit save that
north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9668.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 945: `Harnessimp: goto 9671`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Grand Dining Hall [Room 9671]
  A long oaken table, coverd with silverware, plates, and a tablecloth
with gold trim, dominates the room. Although no diners occupy the room
as of yet, servants sprint about setting the table and placing condiments.
The kitchen entrance is to the east, and two huge double doors open into
the hallway north.

<<20>>
```

</details>

### Step 946: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Grand Dining Hall [Room 9671]
  A long oaken table, coverd with silverware, plates, and a tablecloth
with gold trim, dominates the room. Although no diners occupy the room
as of yet, servants sprint about setting the table and placing condiments.
The kitchen entrance is to the east, and two huge double doors open into
the hallway north.

<<20>>
```

</details>

### Step 947: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9671:
North - Hall (room 9672)
East  - Kitchen (room 9661)

<<20>>
```

</details>

### Step 948: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Grand Dining Hall'
Area: 'New Thalos'
Vnum: 9671  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A long oaken table, coverd with silverware, plates, and a tablecloth
with gold trim, dominates the room. Although no diners occupy the room
as of yet, servants sprint about setting the table and placing condiments.
The kitchen entrance is to the east, and two huge double doors open into
the hallway north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9672.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9661.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 949: `Harnessimp: goto 9672`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9672]
  You stand at a T-crossing in the long hallways. There are two
large double doors to the south.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 950: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9672]
  You stand at a T-crossing in the long hallways. There are two
large double doors to the south.
A nomad merchant looks you over.

<<20>>
```

</details>

### Step 951: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9672:
North - Hall (room 9673)
East  - Hall (room 9663)
South - Grand Dining Hall (room 9671)
West  - Hall (room 9677)

<<20>>
```

</details>

### Step 952: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9672  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand at a T-crossing in the long hallways. There are two
large double doors to the south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9673.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9663.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9671.  Key: -1.  Exit flags: 1.
Keyword: 'double doors'.  Description: (none).
Door: 3.  To: 9677.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 953: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 954: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9689
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 40  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 955: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

<<20>>
```

</details>

### Step 956: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad merchant
Vnum: 9533  Format: new  Race: human  Group: 0  Sex: male  Room: 9672
Count: 6  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 128/128  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -100  Gold: 0  Silver: 59  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: A nomad merchant
Long  description: A nomad merchant looks you over.

<<20>>
```

</details>

### Step 957: `Harnessimp: goto 9673`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9673]
  You stand at an intersection of the hallways. Wooden corridors lead off in
all directions except west; the garden of the palace can be entered there.

<<20>>
```

</details>

### Step 958: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9673]
  You stand at an intersection of the hallways. Wooden corridors lead off in
all directions except west; the garden of the palace can be entered there.

<<20>>
```

</details>

### Step 959: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9673:
North - Hall (room 9674)
East  - Hall (room 9705)
South - Hall (room 9672)
West  - Too dark to tell (room 9678)

<<20>>
```

</details>

### Step 960: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9673  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand at an intersection of the hallways. Wooden corridors lead off in
all directions except west; the garden of the palace can be entered there.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9674.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9705.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9672.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9678.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 961: `Harnessimp: goto 9674`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9674]
  You have come to a T-crossing on the hallways. The wooden corridors
continue east, west and south. There is a large iron door to the north.

<<20>>
```

</details>

### Step 962: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9674]
  You have come to a T-crossing on the hallways. The wooden corridors
continue east, west and south. There is a large iron door to the north.

<<20>>
```

</details>

### Step 963: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9674:
North - Entrance to the Dungeon (room 9675)
East  - Hall (room 9665)
South - Hall (room 9673)
West  - Hall (room 9679)

<<20>>
```

</details>

### Step 964: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9674  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have come to a T-crossing on the hallways. The wooden corridors
continue east, west and south. There is a large iron door to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9675.  Key: -1.  Exit flags: 1.
Keyword: 'iron heavy'.  Description: (none).
Door: 1.  To: 9665.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9673.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9679.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 965: `Harnessimp: goto 9675`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Dungeon [Room 9675]
  You enter a cold damp room with bare, roughly hewn stone walls. This
room seems very out of place compared to the splender of the rest of the
palace. A large steel grating leads down into darkness, and an iron door
returns you to the hallway.

<<20>>
```

</details>

### Step 966: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Dungeon [Room 9675]
  You enter a cold damp room with bare, roughly hewn stone walls. This
room seems very out of place compared to the splender of the rest of the
palace. A large steel grating leads down into darkness, and an iron door
returns you to the hallway.

<<20>>
```

</details>

### Step 967: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9675:
South - Hall (room 9674)

<<20>>
```

</details>

### Step 968: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Dungeon'
Area: 'New Thalos'
Vnum: 9675  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You enter a cold damp room with bare, roughly hewn stone walls. This
room seems very out of place compared to the splender of the rest of the
palace. A large steel grating leads down into darkness, and an iron door
returns you to the hallway.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9674.  Key: -1.  Exit flags: 1.
Keyword: 'iron'.  Description: (none).
Door: 5.  To: 9691.  Key: -1.  Exit flags: 3.
Keyword: 'steel'.  Description: (none).

<<20>>
```

</details>

### Step 969: `Harnessimp: goto 9676`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Guest Room [Room 9676]
  This is a simple room used for visiting noblemen. A small dresser stands
on the east wall with a mirror hung right above it. A queen sized bed made
up in satin sheets stands in the middle of the room against the south
wall under a window. The only obvious exit is north back out into the
hallway.

<<20>>
```

</details>

### Step 970: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Guest Room [Room 9676]
  This is a simple room used for visiting noblemen. A small dresser stands
on the east wall with a mirror hung right above it. A queen sized bed made
up in satin sheets stands in the middle of the room against the south
wall under a window. The only obvious exit is north back out into the
hallway.

<<20>>
```

</details>

### Step 971: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9676:
North - Hall (room 9677)

<<20>>
```

</details>

### Step 972: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Guest Room'
Area: 'New Thalos'
Vnum: 9676  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a simple room used for visiting noblemen. A small dresser stands
on the east wall with a mirror hung right above it. A queen sized bed made
up in satin sheets stands in the middle of the room against the south
wall under a window. The only obvious exit is north back out into the
hallway.
Extra description keywords: 'mirror window'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9677.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 973: `Harnessimp: goto 9677`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9677]
  The long hall continues here with a wooden door in the south wall. On the
north wall hangs the picture of some forgotten nobleman who once ruled
the land.

<<20>>
```

</details>

### Step 974: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9677]
  The long hall continues here with a wooden door in the south wall. On the
north wall hangs the picture of some forgotten nobleman who once ruled
the land.

<<20>>
```

</details>

### Step 975: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9677:
East  - Hall (room 9672)
South - Guest Room (room 9676)
West  - Hall (room 9682)

<<20>>
```

</details>

### Step 976: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9677  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The long hall continues here with a wooden door in the south wall. On the
north wall hangs the picture of some forgotten nobleman who once ruled
the land.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9672.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9676.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 9682.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 977: `Harnessimp: goto 9678`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Garden [Room 9678]
  You have entered the Sultan's private gardens. A light sweat breaks out
on your skin from the humidity here. All around you are thousands of
exotic plants and flowers. The sweet smell of jasmine and honeysuckle
reminds you of happier days at home. Off to the north, through the palm
trees, you see a delicate white gazebo. To your right stands a gold sign.
A path leads out into the hallway and west towards the gazebo.
A small elf stands here tending the garden.

<<20>>
```

</details>

### Step 978: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Garden [Room 9678]
  You have entered the Sultan's private gardens. A light sweat breaks out
on your skin from the humidity here. All around you are thousands of
exotic plants and flowers. The sweet smell of jasmine and honeysuckle
reminds you of happier days at home. Off to the north, through the palm
trees, you see a delicate white gazebo. To your right stands a gold sign.
A path leads out into the hallway and west towards the gazebo.
A small elf stands here tending the garden.

<<20>>
```

</details>

### Step 979: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9678:
East  - Hall (room 9673)
West  - Garden Gazebo (room 9683)

<<20>>
```

</details>

### Step 980: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Garden'
Area: 'New Thalos'
Vnum: 9678  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have entered the Sultan's private gardens. A light sweat breaks out
on your skin from the humidity here. All around you are thousands of
exotic plants and flowers. The sweet smell of jasmine and honeysuckle
reminds you of happier days at home. Off to the north, through the palm
trees, you see a delicate white gazebo. To your right stands a gold sign.
A path leads out into the hallway and west towards the gazebo.
Extra description keywords: 'sign'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9673.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9683.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 981: `Harnessimp: look gardener`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A young elf stands here in dirt covered overalls. He seems to be weeding
his garden.
The gardener is in excellent condition.

<<20>>
```

</details>

### Step 982: `Harnessimp: stat mob gardener`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle gardener small elf
Vnum: 9585  Format: new  Race: human  Group: 0  Sex: male  Room: 9678
Count: 1  Killed: 0
Str: 14(14)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 15(15)
Hp: 344/344  Mana: 141/141  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 0  Gold: 1  Silver: 224  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 0  Dam: 6  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the gardener
Long  description: A small elf stands here tending the garden.

<<20>>
```

</details>

### Step 983: `Harnessimp: goto 9679`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hall [Room 9679]
  The long stretch of hallway continues east and west from here. The small
red carpet covering the centerline is always underfoot and an occasional
bench or potted plant lines the wall. There is a door here to the north
with a plaque mounted over it.

<<20>>
```

</details>

### Step 984: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hall [Room 9679]
  The long stretch of hallway continues east and west from here. The small
red carpet covering the centerline is always underfoot and an occasional
bench or potted plant lines the wall. There is a door here to the north
with a plaque mounted over it.

<<20>>
```

</details>

### Step 985: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9679:
North - Art Exhibit (room 9680)
East  - Hall (room 9674)
West  - Hall (room 9684)

<<20>>
```

</details>

### Step 986: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9679  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The long stretch of hallway continues east and west from here. The small
red carpet covering the centerline is always underfoot and an occasional
bench or potted plant lines the wall. There is a door here to the north
with a plaque mounted over it.
Extra description keywords: 'plaque'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9680.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).
Door: 1.  To: 9674.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9684.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 987: `Harnessimp: goto 9680`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Art Exhibit [Room 9680]
  You are standing in the Sultan's tribute to the finer virtues. Large
paintings hang from the walls displaying nature scenes, nudes, and
glorious victories in battle. Strange scupltures rest on pedestals
at each corner of the room and mirrors are placed in strategic
locations so the viewer may see an entire sculpture at a glance. Your
eyes, however, are pulled towards a painting that dominates the far wall.
You see an incredibly life-like painting of the Sultan's mother.

<<20>>
```

</details>

### Step 988: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Art Exhibit [Room 9680]
  You are standing in the Sultan's tribute to the finer virtues. Large
paintings hang from the walls displaying nature scenes, nudes, and
glorious victories in battle. Strange scupltures rest on pedestals
at each corner of the room and mirrors are placed in strategic
locations so the viewer may see an entire sculpture at a glance. Your
eyes, however, are pulled towards a painting that dominates the far wall.
You see an incredibly life-like painting of the Sultan's mother.

<<20>>
```

</details>

### Step 989: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9680:
South - Hall (room 9679)

<<20>>
```

</details>

### Step 990: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Art Exhibit'
Area: 'New Thalos'
Vnum: 9680  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in the Sultan's tribute to the finer virtues. Large
paintings hang from the walls displaying nature scenes, nudes, and
glorious victories in battle. Strange scupltures rest on pedestals
at each corner of the room and mirrors are placed in strategic
locations so the viewer may see an entire sculpture at a glance. Your
eyes, however, are pulled towards a painting that dominates the far wall.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9679.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 991: `Harnessimp: look mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Boy is she ugly.
The mimic is in excellent condition.

<<20>>
```

</details>

### Step 992: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic painting
Vnum: 9588  Format: new  Race: human  Group: 0  Sex: male  Room: 9680
Count: 1  Killed: 0
Str: 10(10)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 12(12)
Hp: 131/131  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 67  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel mage
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mimic
Long  description: You see an incredibly life-like painting of the Sultan's mother.

<<20>>
```

</details>

### Step 993: `Harnessimp: goto 9681`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guest Room [Room 9681]
  This is another room made up for visiting nobles. There is a dresser up
against the eastern wall with a mirror above it and a queen sized bed,
made up in satin sheets, against the south wall.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 994: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guest Room [Room 9681]
  This is another room made up for visiting nobles. There is a dresser up
against the eastern wall with a mirror above it and a queen sized bed,
made up in satin sheets, against the south wall.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 995: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9681:
North - Hall (room 9682)

<<20>>
```

</details>

### Step 996: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Guest Room'
Area: 'New Thalos'
Vnum: 9681  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is another room made up for visiting nobles. There is a dresser up
against the eastern wall with a mirror above it and a queen sized bed,
made up in satin sheets, against the south wall.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9682.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 997: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 998: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9681
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 143/143  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 51  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 999: `Harnessimp: goto 9682`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9682]
  You have reached the western end of the southern hallway. The only exit
is east except for the doors in the southern and western walls.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 1000: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9682]
  You have reached the western end of the southern hallway. The only exit
is east except for the doors in the southern and western walls.
A guard stands here, protecting the innocent.

<<20>>
```

</details>

### Step 1001: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9682:
East  - Hall (room 9677)
South - Guest Room (room 9681)
West  - Harem (room 9687)

<<20>>
```

</details>

### Step 1002: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9682  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have reached the western end of the southern hallway. The only exit
is east except for the doors in the southern and western walls.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9677.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9681.  Key: -1.  Exit flags: 1.
Keyword: 'door south'.  Description: (none).
Door: 3.  To: 9687.  Key: 9601.  Exit flags: 33.
Keyword: 'door west'.  Description: (none).

<<20>>
```

</details>

### Step 1003: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 1004: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9682
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 140/140  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 65  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 1005: `Harnessimp: goto 9683`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Garden Gazebo [Room 9683]
  Walking through the gardens you come across a small white wooden structure.
The sounds of birds, the smell of flowers, ahhh paradise. You believe
you have never been in a more peaceful setting.
The pegasus stands here, flexing its wings.
(Invis) (Translucent) A large horse, black as night, stands here.

<<20>>
```

</details>

### Step 1006: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Garden Gazebo [Room 9683]
  Walking through the gardens you come across a small white wooden structure.
The sounds of birds, the smell of flowers, ahhh paradise. You believe
you have never been in a more peaceful setting.
The pegasus stands here, flexing its wings.
(Invis) (Translucent) A large horse, black as night, stands here.

<<20>>
```

</details>

### Step 1007: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9683:
East  - Too dark to tell (room 9678)

<<20>>
```

</details>

### Step 1008: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Garden Gazebo'
Area: 'New Thalos'
Vnum: 9683  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Walking through the gardens you come across a small white wooden structure.
The sounds of birds, the smell of flowers, ahhh paradise. You believe
you have never been in a more peaceful setting.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9678.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1009: `Harnessimp: look nightmare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see the largest horse you have ever seen before. Standing 10' at the
shoulder he breathes flame from his nostrils and leaps to protect
his love.
The nightmare is in excellent condition.

<<20>>
```

</details>

### Step 1010: `Harnessimp: stat mob nightmare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle nightmare demon horse
Vnum: 9586  Format: new  Race: human  Group: 0  Sex: female  Room: 9683
Count: 1  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 155/155  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 1000  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area warrior no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by invisible detect_invis pass_door
Master: (none)  Leader: (none)  Pet: (none)
Short description: the nightmare
Long  description: A large horse, black as night, stands here.

<<20>>
```

</details>

### Step 1011: `Harnessimp: look pegasus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A magnificant winged steed, this horse looks much like the arabian
thoroughbred you've seen in the stables.
The pegasus is in excellent condition.

<<20>>
```

</details>

### Step 1012: `Harnessimp: stat mob pegasus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle pegasus
Vnum: 9578  Format: new  Race: human  Group: 0  Sex: male  Room: 9683
Count: 1  Killed: 0
Str: 11(11)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 12(12)
Hp: 133/133  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 22  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pegasus
Long  description: The pegasus stands here, flexing its wings.

<<20>>
```

</details>

### Step 1013: `Harnessimp: goto 9684`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9684]
  This is the western end of the northern hallway. Two doors are set in the
walls here, one to the north, another to the west.

<<20>>
```

</details>

### Step 1014: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hall [Room 9684]
  This is the western end of the northern hallway. Two doors are set in the
walls here, one to the north, another to the west.

<<20>>
```

</details>

### Step 1015: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9684:
North - Guard Room (room 9685)
East  - Hall (room 9679)
West  - Throne Room (room 9689)

<<20>>
```

</details>

### Step 1016: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9684  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the western end of the northern hallway. Two doors are set in the
walls here, one to the north, another to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9685.  Key: -1.  Exit flags: 1.
Keyword: 'door north'.  Description: (none).
Door: 1.  To: 9679.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9689.  Key: -1.  Exit flags: 1.
Keyword: 'door west'.  Description: (none).

<<20>>
```

</details>

### Step 1017: `Harnessimp: goto 9685`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guard Room [Room 9685]
  You stand in a barren chamber lined with nothing but cots and footlockers.
The guards come here when off duty to sleep, for they may only leave the
palace grounds with special permission. The only exit is to the south.

<<20>>
```

</details>

### Step 1018: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Guard Room [Room 9685]
  You stand in a barren chamber lined with nothing but cots and footlockers.
The guards come here when off duty to sleep, for they may only leave the
palace grounds with special permission. The only exit is to the south.

<<20>>
```

</details>

### Step 1019: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9685:
South - Hall (room 9684)

<<20>>
```

</details>

### Step 1020: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Guard Room'
Area: 'New Thalos'
Vnum: 9685  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in a barren chamber lined with nothing but cots and footlockers.
The guards come here when off duty to sleep, for they may only leave the
palace grounds with special permission. The only exit is to the south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9684.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 1021: `Harnessimp: goto 9686`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guard Room [Room 9686]
  This is living quarters for the guards of the palace. Barren compared to
the rest of the palace, you see only cots and footlockers here. On the
walls you see pictures of well known knights who have given a proud name
to the Sultan's Guard.

<<20>>
```

</details>

### Step 1022: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Guard Room [Room 9686]
  This is living quarters for the guards of the palace. Barren compared to
the rest of the palace, you see only cots and footlockers here. On the
walls you see pictures of well known knights who have given a proud name
to the Sultan's Guard.

<<20>>
```

</details>

### Step 1023: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9686:
North - Harem (room 9687)

<<20>>
```

</details>

### Step 1024: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Guard Room'
Area: 'New Thalos'
Vnum: 9686  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is living quarters for the guards of the palace. Barren compared to
the rest of the palace, you see only cots and footlockers here. On the
walls you see pictures of well known knights who have given a proud name
to the Sultan's Guard.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9687.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1025: `Harnessimp: goto 9687`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Harem [Room 9687]
  This is the room where the Sultan keeps the beautiful women of his palace.
There are ten girls here lying about the room dressed in silks you can
almost see through. In the western end of the room stands a large mound
of pillows and a beautiful young maiden sits perched atop. It is
unfortunate for you that only the Sultan is allowed in here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
Nichole, the sultan's favorite girl rests on a mound of pillows.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.

<<20>>
```

</details>

### Step 1026: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Harem [Room 9687]
  This is the room where the Sultan keeps the beautiful women of his palace.
There are ten girls here lying about the room dressed in silks you can
almost see through. In the western end of the room stands a large mound
of pillows and a beautiful young maiden sits perched atop. It is
unfortunate for you that only the Sultan is allowed in here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
A lovely, veiled harem girl stands here.
Nichole, the sultan's favorite girl rests on a mound of pillows.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.
A eunuch stands here watching over the girls.

<<20>>
```

</details>

### Step 1027: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9687:
North - Small room (room 9688)
East  - Hall (room 9682)
South - Guard Room (room 9686)

<<20>>
```

</details>

### Step 1028: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Harem'
Area: 'New Thalos'
Vnum: 9687  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the room where the Sultan keeps the beautiful women of his palace.
There are ten girls here lying about the room dressed in silks you can
almost see through. In the western end of the room stands a large mound
of pillows and a beautiful young maiden sits perched atop. It is
unfortunate for you that only the Sultan is allowed in here.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9688.  Key: -1.  Exit flags: 1.
Keyword: 'secret door'.  Description: (none).
Door: 1.  To: 9682.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9686.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1029: `Harnessimp: look eunuch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a large man whose only duty is to protect the harem. He has been
castrated for the ladies' safety.
A eunuch is in excellent condition.

<<20>>
```

</details>

### Step 1030: `Harnessimp: stat mob eunuch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle eunuch
Vnum: 9553  Format: new  Race: human  Group: 0  Sex: none  Room: 9687
Count: 4  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 229/229  Mana: 133/133  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 0  Gold: 0  Silver: 120  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel aggressive warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: a eunuch
Long  description: A eunuch stands here watching over the girls.

<<20>>
```

</details>

### Step 1031: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see the most beautiful arabian girl that has ever met your eyes. Too
bad she's about to kill you.
Nichole, the sultan's favorite is in excellent condition.

<<20>>
```

</details>

### Step 1032: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans favorite girl nichole
Vnum: 9554  Format: new  Race: human  Group: 0  Sex: female  Room: 9687
Count: 1  Killed: 0
Str: 17(17)  Int: 15(15)  Wis: 16(16)  Dex: 16(16)  Con: 17(17)
Hp: 348/348  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 100  Gold: 2  Silver: 290  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 2  Dam: 8  Saves: 0  Size: tiny  Position: resting  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Nichole, the sultan's favorite
Long  description: Nichole, the sultan's favorite girl rests on a mound of pillows.

<<20>>
```

</details>

### Step 1033: `Harnessimp: look harem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a dark skinned beauty, wearing almost transparent silks and
light blue viel. Her loyalty to the sultan is unwavering.
A harem girl is in excellent condition.

<<20>>
```

</details>

### Step 1034: `Harnessimp: stat mob harem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle harem girl
Vnum: 9551  Format: new  Race: human  Group: 0  Sex: female  Room: 9687
Count: 8  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 40/40  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 0  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: a harem girl
Long  description: A lovely, veiled harem girl stands here.

<<20>>
```

</details>

### Step 1035: `Harnessimp: goto 9688`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Small room [Room 9688]
  This is secret chamber allowing the Sultan direct access to his harem
at any time he chooses.

<<20>>
```

</details>

### Step 1036: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Small room [Room 9688]
  This is secret chamber allowing the Sultan direct access to his harem
at any time he chooses.

<<20>>
```

</details>

### Step 1037: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9688:
North - Throne Room (room 9689)
South - Harem (room 9687)

<<20>>
```

</details>

### Step 1038: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Small room'
Area: 'New Thalos'
Vnum: 9688  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is secret chamber allowing the Sultan direct access to his harem
at any time he chooses.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9689.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9687.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1039: `Harnessimp: look sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1040: `Harnessimp: stat mob sultans`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9689
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 40  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 1041: `Harnessimp: goto 9689`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Throne Room [Room 9689]
  You stand in the throne room of the mighty Sultan of New Thalos. Guards
stand at attention near his side ready to make the ultimate sacrifice for
their beloved leader. The gold inlaid throne studded with jewels stands
upon a mable dias. The Sultan is not a man to be trifled with.
A guard stands here, protecting the innocent.
The Sultan rests here on his throne.

<<20>>
```

</details>

### Step 1042: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Throne Room [Room 9689]
  You stand in the throne room of the mighty Sultan of New Thalos. Guards
stand at attention near his side ready to make the ultimate sacrifice for
their beloved leader. The gold inlaid throne studded with jewels stands
upon a mable dias. The Sultan is not a man to be trifled with.
A guard stands here, protecting the innocent.
The Sultan rests here on his throne.

<<20>>
```

</details>

### Step 1043: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9689:
North - Treasure Room (room 9690)
East  - Hall (room 9684)
South - Small room (room 9688)

<<20>>
```

</details>

### Step 1044: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Throne Room'
Area: 'New Thalos'
Vnum: 9689  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in the throne room of the mighty Sultan of New Thalos. Guards
stand at attention near his side ready to make the ultimate sacrifice for
their beloved leader. The gold inlaid throne studded with jewels stands
upon a mable dias. The Sultan is not a man to be trifled with.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9690.  Key: 9600.  Exit flags: 33.
Keyword: 'secret throne'.  Description: (none).
Door: 1.  To: 9684.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: (none).
Door: 2.  To: 9688.  Key: -1.  Exit flags: 1.
Keyword: 'secret door
'.  Description: (none).

<<20>>
```

</details>

### Step 1045: `Harnessimp: look sultan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to help those in need.
The sultan's guard is in excellent condition.

<<20>>
```

</details>

### Step 1046: `Harnessimp: stat mob sultan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle sultans guard
Vnum: 9561  Format: new  Race: human  Group: 0  Sex: male  Room: 9689
Count: 12  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 146/146  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 40  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the sultan's guard
Long  description: A guard stands here, protecting the innocent.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 1047: `Harnessimp: goto 9690`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Treasure Room [Room 9690]
  You have somhow managed to gain access to the treaure vault of the Sultan.
The alarm sounding in the background tells you that you must have
tripped off some kind of alarm system. It might be adviseable to grab
as much stuff as you possibly can and run for the door.

<<20>>
```

</details>

### Step 1048: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Treasure Room [Room 9690]
  You have somhow managed to gain access to the treaure vault of the Sultan.
The alarm sounding in the background tells you that you must have
tripped off some kind of alarm system. It might be adviseable to grab
as much stuff as you possibly can and run for the door.

<<20>>
```

</details>

### Step 1049: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9690:
East  - Guard Room (room 9685)
South - Throne Room (room 9689)

<<20>>
```

</details>

### Step 1050: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Treasure Room'
Area: 'New Thalos'
Vnum: 9690  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have somhow managed to gain access to the treaure vault of the Sultan.
The alarm sounding in the background tells you that you must have
tripped off some kind of alarm system. It might be adviseable to grab
as much stuff as you possibly can and run for the door.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9685.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9689.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1051: `Harnessimp: goto 9691`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Jailer's Room [Room 9691]
  Climbing down the old wooden ladder you enter a small cave-like
room. There is a small bench with some old magazines and a low
burning candle sitting off to one side. A door is set into the
stone on the east wall, and the steel grating opens up above.
The Jailer sleeps here, snoring loudly.

<<20>>
```

</details>

### Step 1052: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Jailer's Room [Room 9691]
  Climbing down the old wooden ladder you enter a small cave-like
room. There is a small bench with some old magazines and a low
burning candle sitting off to one side. A door is set into the
stone on the east wall, and the steel grating opens up above.
The Jailer sleeps here, snoring loudly.

<<20>>
```

</details>

### Step 1053: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9691:
None.

<<20>>
```

</details>

### Step 1054: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Jailer's Room'
Area: 'New Thalos'
Vnum: 9691  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
Climbing down the old wooden ladder you enter a small cave-like
room. There is a small bench with some old magazines and a low
burning candle sitting off to one side. A door is set into the
stone on the east wall, and the steel grating opens up above.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9692.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: (none).
Door: 4.  To: 9675.  Key: -1.  Exit flags: 3.
Keyword: 'steel'.  Description: (none).

<<20>>
```

</details>

### Step 1055: `Harnessimp: look jailer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a pathetic soul lying here. Some ex-nobleman that has fallen
out of grace with the Sultan.
The jailer is in excellent condition.

<<20>>
```

</details>

### Step 1056: `Harnessimp: stat mob jailer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle jailer
Vnum: 9552  Format: new  Race: human  Group: 0  Sex: male  Room: 9691
Count: 1  Killed: 0
Str: 16(16)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 16(16)
Hp: 297/297  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: -100  Gold: 0  Silver: 175  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 70
Hit: 1  Dam: 6  Saves: 0  Size: tiny  Position: sleeping  Wimpy: 0
Damage: 2d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 4
Act: npc sentinel scavenger wimpy warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the jailer
Long  description: The Jailer sleeps here, snoring loudly.

<<20>>
```

</details>

### Step 1057: `Harnessimp: goto 9692`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9692]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east.

<<20>>
```

</details>

### Step 1058: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9692]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east.

<<20>>
```

</details>

### Step 1059: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9692:
East  - Too dark to tell (room 9693)

<<20>>
```

</details>

### Step 1060: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Tunnel in the Dungeon'
Area: 'New Thalos'
Vnum: 9692  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9697.  Key: 9593.  Exit flags: 39.
Keyword: 'cell north'.  Description: (none).
Door: 1.  To: 9693.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9701.  Key: 9593.  Exit flags: 39.
Keyword: 'cell south'.  Description: (none).
Door: 3.  To: 9691.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 1061: `Harnessimp: goto 9693`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9693]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.

<<20>>
```

</details>

### Step 1062: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9693]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.

<<20>>
```

</details>

### Step 1063: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9693:
East  - Too dark to tell (room 9694)
West  - Too dark to tell (room 9692)

<<20>>
```

</details>

### Step 1064: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Tunnel in the Dungeon'
Area: 'New Thalos'
Vnum: 9693  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9698.  Key: 9593.  Exit flags: 39.
Keyword: 'cell north'.  Description: (none).
Door: 1.  To: 9694.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9702.  Key: 9593.  Exit flags: 39.
Keyword: 'cell south'.  Description: (none).
Door: 3.  To: 9692.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1065: `Harnessimp: goto 9694`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9694]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.

<<20>>
```

</details>

### Step 1066: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9694]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.

<<20>>
```

</details>

### Step 1067: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9694:
East  - Too dark to tell (room 9695)
West  - Too dark to tell (room 9693)

<<20>>
```

</details>

### Step 1068: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Tunnel in the Dungeon'
Area: 'New Thalos'
Vnum: 9694  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues east and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9699.  Key: 9593.  Exit flags: 39.
Keyword: 'cell north'.  Description: (none).
Door: 1.  To: 9695.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9703.  Key: 9593.  Exit flags: 39.
Keyword: 'cell south'.  Description: (none).
Door: 3.  To: 9693.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1069: `Harnessimp: goto 9695`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9695]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues west and you notice a small crack in the
stone to the east.

<<20>>
```

</details>

### Step 1070: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Tunnel in the Dungeon [Room 9695]
  You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues west and you notice a small crack in the
stone to the east.

<<20>>
```

</details>

### Step 1071: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9695:
West  - Too dark to tell (room 9694)

<<20>>
```

</details>

### Step 1072: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Tunnel in the Dungeon'
Area: 'New Thalos'
Vnum: 9695  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in a roughly hewn stone tunnel with cells to the north and
south. The tunnel continues west and you notice a small crack in the
stone to the east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9700.  Key: 9593.  Exit flags: 39.
Keyword: 'cell north'.  Description: (none).
Door: 1.  To: 9696.  Key: 9500.  Exit flags: 3.
Keyword: 'crack'.  Description: (none).
Door: 2.  To: 9704.  Key: 9593.  Exit flags: 39.
Keyword: 'cell south'.  Description: (none).
Door: 3.  To: 9694.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1073: `Harnessimp: goto 9696`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Secret Cell [Room 9696]
  This room seems more like a lair than a cell. Small bits of hay lie
strewn about the floor covering bones of unkown origin. Spatterd blood
and tufts of grey hair lie matted in one corner. As you turn to leave
you notice a pair of small red eyes peering at you from the darkness.
A large wolf like creature leaps out from the darkness.

<<20>>
```

</details>

### Step 1074: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Secret Cell [Room 9696]
  This room seems more like a lair than a cell. Small bits of hay lie
strewn about the floor covering bones of unkown origin. Spatterd blood
and tufts of grey hair lie matted in one corner. As you turn to leave
you notice a pair of small red eyes peering at you from the darkness.
A large wolf like creature leaps out from the darkness.

<<20>>
```

</details>

### Step 1075: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9696:
None.

<<20>>
```

</details>

### Step 1076: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Secret Cell'
Area: 'New Thalos'
Vnum: 9696  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This room seems more like a lair than a cell. Small bits of hay lie
strewn about the floor covering bones of unkown origin. Spatterd blood
and tufts of grey hair lie matted in one corner. As you turn to leave
you notice a pair of small red eyes peering at you from the darkness.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9695.  Key: 9500.  Exit flags: 35.
Keyword: 'crack'.  Description: (none).

<<20>>
```

</details>

### Step 1077: `Harnessimp: look wolverine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a half wolf- half human beast wearing a glove with long thin
blades on it.
The wolverine is in excellent condition.

The wolverine is using:
<wielded>           (Humming) the wolverine claw

<<20>>
```

</details>

### Step 1078: `Harnessimp: stat mob wolverine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wolverine
Vnum: 9587  Format: new  Race: human  Group: 0  Sex: female  Room: 9696
Count: 1  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 154/154  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 85  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 20
Act: npc sentinel warrior no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wolverine
Long  description: A large wolf like creature leaps out from the darkness.

<<20>>
```

</details>

### Step 1079: `Harnessimp: goto 9697`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9697]
  You are in a cold, cramped chamber with only one exit.
A creature with three heads: lion, goat, and dragon stands here.

<<20>>
```

</details>

### Step 1080: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9697]
  You are in a cold, cramped chamber with only one exit.
A creature with three heads: lion, goat, and dragon stands here.

<<20>>
```

</details>

### Step 1081: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9697:
None.

<<20>>
```

</details>

### Step 1082: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9697  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9692.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1083: `Harnessimp: look chimera`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The chimera is still a mystery, better left unexplored. This creature has
the hindquarters of a goat, the forepaws of a lion and the body of a red
dragon.
The chimera is in excellent condition.

<<20>>
```

</details>

### Step 1084: `Harnessimp: stat mob chimera`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle chimera
Vnum: 9575  Format: new  Race: human  Group: 0  Sex: male  Room: 9697
Count: 1  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 112/112  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -500  Gold: 0  Silver: 16  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the chimera
Long  description: A creature with three heads: lion, goat, and dragon stands here.
Mobile has special procedure spec_breath_fire.

<<20>>
```

</details>

### Step 1085: `Harnessimp: goto 9698`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9698]
  You are in a cold, cramped chamber with only one exit.
A behir slithers on the ground.

<<20>>
```

</details>

### Step 1086: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9698]
  You are in a cold, cramped chamber with only one exit.
A behir slithers on the ground.

<<20>>
```

</details>

### Step 1087: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9698:
None.

<<20>>
```

</details>

### Step 1088: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9698  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9693.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1089: `Harnessimp: look behir`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a large snake like reptile with more than a dozen legs.
The behir is in excellent condition.

<<20>>
```

</details>

### Step 1090: `Harnessimp: stat mob behir`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle behir
Vnum: 9574  Format: new  Race: human  Group: 0  Sex: male  Room: 9698
Count: 1  Killed: 0
Str: 15(15)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 15(15)
Hp: 163/163  Mana: 129/129  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: -300  Gold: 0  Silver: 47  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the behir
Long  description: A behir slithers on the ground.
Mobile has special procedure spec_breath_lightning.

<<20>>
```

</details>

### Step 1091: `Harnessimp: goto 9699`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Cell [Room 9699]
  You are in a cold, cramped chamber with only one exit.
The death dog stands here.
The death dog stands here.
The death dog stands here.
The death dog stands here.
The death dog stands here.

<<20>>
```

</details>

### Step 1092: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Cell [Room 9699]
  You are in a cold, cramped chamber with only one exit.
The death dog stands here.
The death dog stands here.
The death dog stands here.
The death dog stands here.
The death dog stands here.

<<20>>
```

</details>

### Step 1093: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9699:
None.

<<20>>
```

</details>

### Step 1094: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9699  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9694.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1095: `Harnessimp: look dog`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A large two-headed hound barks at you viciously.
The death dog is in excellent condition.

<<20>>
```

</details>

### Step 1096: `Harnessimp: stat mob dog`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dog death
Vnum: 9572  Format: new  Race: dog  Group: 0  Sex: none  Room: 9699
Count: 5  Killed: 0
Str: 11(11)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 12(12)
Hp: 106/106  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 12  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes claws fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: the death dog
Long  description: The death dog stands here.

<<20>>
```

</details>

### Step 1097: `Harnessimp: goto 9700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9700]
  You are in a cold, cramped chamber with only one exit.
The cryohydra stands here.

<<20>>
```

</details>

### Step 1098: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9700]
  You are in a cold, cramped chamber with only one exit.
The cryohydra stands here.

<<20>>
```

</details>

### Step 1099: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9700:
None.

<<20>>
```

</details>

### Step 1100: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9700  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9695.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1101: `Harnessimp: look cryohydra`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A grey-brown reptillian creature with amber eyes stands before you.
The cryohydra is in excellent condition.

<<20>>
```

</details>

### Step 1102: `Harnessimp: stat mob cryohydra`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cryohydra
Vnum: 9570  Format: new  Race: human  Group: 0  Sex: none  Room: 9700
Count: 1  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 102/102  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 14  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cryohydra
Long  description: The cryohydra stands here.
Mobile has special procedure spec_breath_frost.

<<20>>
```

</details>

### Step 1103: `Harnessimp: goto 9701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9701]
  You are in a cold, cramped chamber with only one exit.
The giant hornet hovers here.

<<20>>
```

</details>

### Step 1104: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9701]
  You are in a cold, cramped chamber with only one exit.
The giant hornet hovers here.

<<20>>
```

</details>

### Step 1105: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9701:
None.

<<20>>
```

</details>

### Step 1106: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9701  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9692.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1107: `Harnessimp: look giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The giant hornet hits you very hard!
You wish you wounds would stop BLEEDING so much!
The giant hornet is in excellent condition.

<<20>>
```

</details>

### Step 1108: `Harnessimp: stat mob giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle giant hornet
Vnum: 9577  Format: new  Race: giant  Group: 0  Sex: male  Room: 9701
Count: 1  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 11(11)
Hp: 66/66  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: fire cold
Vulnerable: lightning mental
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant hornet
Long  description: The giant hornet hovers here.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1109: `Harnessimp: goto 9702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9702]
  You are in a cold, cramped chamber with only one exit.
(Invis) A couatl hovers here.

<<20>>
```

</details>

### Step 1110: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9702]
  You are in a cold, cramped chamber with only one exit.
(Invis) A couatl hovers here.

<<20>>
```

</details>

### Step 1111: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9702:
None.

<<20>>
```

</details>

### Step 1112: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9702  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9693.  Key: 9593.  Exit flags: 39.
Keyword: 'cell'.  Description: (none).

<<20>>
```

</details>

### Step 1113: `Harnessimp: look couatl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A beautiful creature with the body of a serpent and feathered wings the
color of the rainbow.
The couatl is in excellent condition.

<<20>>
```

</details>

### Step 1114: `Harnessimp: stat mob couatl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle couatl
Vnum: 9576  Format: new  Race: human  Group: 0  Sex: male  Room: 9702
Count: 1  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 17(17)  Dex: 13(13)  Con: 13(13)
Hp: 218/218  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 300  Gold: 0  Silver: 187  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel cleric no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by invisible
Master: (none)  Leader: (none)  Pet: (none)
Short description: the couatl
Long  description: A couatl hovers here.

<<20>>
```

</details>

### Step 1115: `Harnessimp: goto 9703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9703]
  You are in a cold, cramped chamber with only one exit.
The spotted lion stands here.

<<20>>
```

</details>

### Step 1116: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9703]
  You are in a cold, cramped chamber with only one exit.
The spotted lion stands here.

<<20>>
```

</details>

### Step 1117: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9703:
None.

<<20>>
```

</details>

### Step 1118: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9703  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9694.  Key: 9593.  Exit flags: 39.
Keyword: 'cell
cell'.  Description: (none).

<<20>>
```

</details>

### Step 1119: `Harnessimp: look lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A large fierce dapple skinned lion glares at you.
The spotted lion is in excellent condition.

<<20>>
```

</details>

### Step 1120: `Harnessimp: stat mob lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lion spotted
Vnum: 9573  Format: new  Race: human  Group: 0  Sex: none  Room: 9703
Count: 1  Killed: 0
Str: 11(11)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 12(12)
Hp: 103/103  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 10  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area no_align
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Master: (none)  Leader: (none)  Pet: (none)
Short description: the spotted lion
Long  description: The spotted lion stands here.

<<20>>
```

</details>

### Step 1121: `Harnessimp: goto 9704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9704]
  You are in a cold, cramped chamber with only one exit.
The minotaur lizard stands here.

<<20>>
```

</details>

### Step 1122: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cell [Room 9704]
  You are in a cold, cramped chamber with only one exit.
The minotaur lizard stands here.

<<20>>
```

</details>

### Step 1123: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9704:
None.

<<20>>
```

</details>

### Step 1124: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Cell'
Area: 'New Thalos'
Vnum: 9704  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a cold, cramped chamber with only one exit.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9695.  Key: 9593.  Exit flags: 39.
Keyword: 'cell
cell'.  Description: (none).

<<20>>
```

</details>

### Step 1125: `Harnessimp: look giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A huge lizard like reptile with horns like a minotaur.
The minotaur lizard is in excellent condition.

<<20>>
```

</details>

### Step 1126: `Harnessimp: stat mob giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle giant minotaur lizard
Vnum: 9571  Format: new  Race: giant  Group: 0  Sex: none  Room: 9704
Count: 1  Killed: 0
Str: 14(14)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 14(14)
Hp: 98/98  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 27  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 3  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: fire cold
Vulnerable: lightning mental
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the minotaur lizard
Long  description: The minotaur lizard stands here.

<<20>>
```

</details>

### Step 1127: `Harnessimp: goto 9705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9705]
  You stand in a large cedar wood hall leading east and west. On the floor
lies a thin and narrow purple rug. The hall leads west inside the palace
and east to the Grand Entrance.

<<20>>
```

</details>

### Step 1128: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hall [Room 9705]
  You stand in a large cedar wood hall leading east and west. On the floor
lies a thin and narrow purple rug. The hall leads west inside the palace
and east to the Grand Entrance.

<<20>>
```

</details>

### Step 1129: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9705:
East  - The Grand Entrance (room 9650)
West  - Hall (room 9673)

<<20>>
```

</details>

### Step 1130: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Hall'
Area: 'New Thalos'
Vnum: 9705  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in a large cedar wood hall leading east and west. On the floor
lies a thin and narrow purple rug. The hall leads west inside the palace
and east to the Grand Entrance.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9650.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9673.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1131: `Harnessimp: goto 9706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Nabil's Back Room [Room 9706]
  Nabil's pets are kept here.
A loyal eagle circles overhead.
A large, faithful lion is here.
A great, loyal tiger is here.

<<20>>
```

</details>

### Step 1132: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Nabil's Back Room [Room 9706]
  Nabil's pets are kept here.
A loyal eagle circles overhead.
A large, faithful lion is here.
A great, loyal tiger is here.

<<20>>
```

</details>

### Step 1133: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9706:
None.

<<20>>
```

</details>

### Step 1134: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Name: 'Nabil's Back Room'
Area: 'New Thalos'
Vnum: 9706  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
Nabil's pets are kept here.
Characters: harnessimp eagle lion tiger.
Objects:   .

<<20>>
```

</details>

### Step 1135: `Harnessimp: look tiger`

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

### Step 1136: `Harnessimp: stat mob tiger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: tiger pet
Vnum: 3097  Format: new  Race: cat  Group: 0  Sex: male  Room: 9706
Count: 1  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 18(18)  Con: 16(16)
Hp: 344/344  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -70  bash: -70  slash: -70  magic: 30
Hit: 4  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast tail trip
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes tail claws fangs
Affected by detect_hidden dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the tiger
Long  description: A great, loyal tiger is here.

<<20>>
```

</details>

### Step 1137: `Harnessimp: look lion`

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

### Step 1138: `Harnessimp: stat mob lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: lion pet
Vnum: 3096  Format: new  Race: cat  Group: 0  Sex: female  Room: 9706
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 16(16)  Con: 14(14)
Hp: 227/227  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -35  bash: -35  slash: -35  magic: 55
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  chomp
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: bash dodge fast
Resist: magic
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes tail claws fangs
Affected by detect_hidden dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the lion
Long  description: A large, faithful lion is here.

<<20>>
```

</details>

### Step 1139: `Harnessimp: look eagle`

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

### Step 1140: `Harnessimp: stat mob eagle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: eagle bird pet
Vnum: 3095  Format: new  Race: song bird  Group: 0  Sex: male  Room: 9706
Count: 1  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 14(14)  Dex: 16(16)  Con: 14(14)
Hp: 158/158  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -15  bash: -15  slash: -15  magic: 65
Hit: 3  Dam: 3  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 2d5  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel pet no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast trip
Resist: magic
Form: edible animal bird
Parts: head legs heart brains guts feet eyes wings claws
Affected by detect_hidden flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the eagle
Long  description: A loyal eagle circles overhead.

<<20>>
```

</details>

### Step 1141: `Harnessimp: goto 9710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Saska's Library [Room 9710]
  Fine, golden dust swirls and then settles as you enter Saska's
library. Leatherbound volumes of Shakespeare rest next to paperbacks by
Tom Robbins, and Toni Morrison's _Sula_ is open on the striking table: an
antique birdbath of polished blond wood, with glass set over the waterwell
to give the appearance of a perfectly still pool.  Trinkets, lightly
lifted from the mantles of the wealthy whose chimneys she cleaned, line
the windowsills and create space between the different sections of books.
A crystal oil lamp seems to float on the table; a piece of paper on the
wall, written in Saska's own lingering script, reads: "For what is your friend
that you would seek him with hours to kill?  Seek him always with hours to
live.  --Kahlil Gibran."
    A cat purrs somewhere, though you cannot see the source, and you feel
yourself tugged into the softened space. Have a seat in one of the enormous
papasan chairs, and choose a title that strikes you.

<<20>>
```

</details>

### Step 1142: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Saska's Library [Room 9710]
  Fine, golden dust swirls and then settles as you enter Saska's
library. Leatherbound volumes of Shakespeare rest next to paperbacks by
Tom Robbins, and Toni Morrison's _Sula_ is open on the striking table: an
antique birdbath of polished blond wood, with glass set over the waterwell
to give the appearance of a perfectly still pool.  Trinkets, lightly
lifted from the mantles of the wealthy whose chimneys she cleaned, line
the windowsills and create space between the different sections of books.
A crystal oil lamp seems to float on the table; a piece of paper on the
wall, written in Saska's own lingering script, reads: "For what is your friend
that you would seek him with hours to kill?  Seek him always with hours to
live.  --Kahlil Gibran."
    A cat purrs somewhere, though you cannot see the source, and you feel
yourself tugged into the softened space. Have a seat in one of the enormous
papasan chairs, and choose a title that strikes you.

<<20>>
```

</details>

### Step 1143: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9710:
South - Naazgul's Room (room 9597)

<<20>>
```

</details>

### Step 1144: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'Saska's Library'
Area: 'New Thalos'
Vnum: 9710  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 12.
Description:
Fine, golden dust swirls and then settles as you enter Saska's
library. Leatherbound volumes of Shakespeare rest next to paperbacks by
Tom Robbins, and Toni Morrison's _Sula_ is open on the striking table: an
antique birdbath of polished blond wood, with glass set over the waterwell
to give the appearance of a perfectly still pool.  Trinkets, lightly
lifted from the mantles of the wealthy whose chimneys she cleaned, line
the windowsills and create space between the different sections of books.
A crystal oil lamp seems to float on the table; a piece of paper on the
wall, written in Saska's own lingering script, reads: "For what is your friend
that you would seek him with hours to kill?  Seek him always with hours to
live.  --Kahlil Gibran."
    A cat purrs somewhere, though you cannot see the source, and you feel
yourself tugged into the softened space. Have a seat in one of the enormous
papasan chairs, and choose a title that strikes you.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9597.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1145: `Harnessimp: goto 9719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Headwaters of the River of Lost Souls [Room 9719]
  The waters of the swamp pool in this low area and begin to flow southward.

<<20>>
```

</details>

### Step 1146: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Headwaters of the River of Lost Souls [Room 9719]
  The waters of the swamp pool in this low area and begin to flow southward.

<<20>>
```

</details>

### Step 1147: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9719:
South - Too dark to tell (room 9734)

<<20>>
```

</details>

### Step 1148: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Headwaters of the River of Lost Souls'
Area: 'New Thalos'
Vnum: 9719  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The waters of the swamp pool in this low area and begin to flow southward.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1149: `Harnessimp: goto 9720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9720]
  The river calms a bit after being thrashed in the interior of
the mountain. Although still deep within the rocks you can see
faint traces of green to the east.

<<20>>
```

</details>

### Step 1150: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9720]
  The river calms a bit after being thrashed in the interior of
the mountain. Although still deep within the rocks you can see
faint traces of green to the east.

<<20>>
```

</details>

### Step 1151: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9720:
East  - Too dark to tell (room 9721)
West  - Too dark to tell (room 9739)

<<20>>
```

</details>

### Step 1152: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9720  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river calms a bit after being thrashed in the interior of
the mountain. Although still deep within the rocks you can see
faint traces of green to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9739.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1153: `Harnessimp: goto 9721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9721]
  The river flows east and west through the hills. To the north you can
see a large volcano.

<<20>>
```

</details>

### Step 1154: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9721]
  The river flows east and west through the hills. To the north you can
see a large volcano.

<<20>>
```

</details>

### Step 1155: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9721:
East  - Too dark to tell (room 9722)
West  - Too dark to tell (room 9720)

<<20>>
```

</details>

### Step 1156: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9721  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows east and west through the hills. To the north you can
see a large volcano.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1157: `Harnessimp: goto 9722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9722]
  The river begins its decent out of the mountains now and continues
its flow to the east.

<<20>>
```

</details>

### Step 1158: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9722]
  The river begins its decent out of the mountains now and continues
its flow to the east.

<<20>>
```

</details>

### Step 1159: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9722:
East  - Too dark to tell (room 9744)
West  - Too dark to tell (room 9721)

<<20>>
```

</details>

### Step 1160: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9722  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river begins its decent out of the mountains now and continues
its flow to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9744.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1161: `Harnessimp: goto 9723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9723]
  The river flows under the wall of the city to the east and stretches
off towards high snow capped mountains far far to the west.

<<20>>
```

</details>

### Step 1162: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9723]
  The river flows under the wall of the city to the east and stretches
off towards high snow capped mountains far far to the west.

<<20>>
```

</details>

### Step 1163: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9723:
East  - Too dark to tell (room 9587)
West  - Too dark to tell (room 9749)

<<20>>
```

</details>

### Step 1164: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9723  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows under the wall of the city to the east and stretches
off towards high snow capped mountains far far to the west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9587.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1165: `Harnessimp: goto 9724`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9724]
  The river flows out from the city down a long winding gully towards
the Sea of Dragons. To the south of you lies the great eastern desert
and north a wide open expanse of grass. You can just barely make out
a road that seems to be traveling alongside the river but the banks are
too steep for you to see very far.

<<20>>
```

</details>

### Step 1166: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9724]
  The river flows out from the city down a long winding gully towards
the Sea of Dragons. To the south of you lies the great eastern desert
and north a wide open expanse of grass. You can just barely make out
a road that seems to be traveling alongside the river but the banks are
too steep for you to see very far.

<<20>>
```

</details>

### Step 1167: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9724:
East  - Too dark to tell (room 9725)
West  - Too dark to tell (room 9583)

<<20>>
```

</details>

### Step 1168: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9724  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows out from the city down a long winding gully towards
the Sea of Dragons. To the south of you lies the great eastern desert
and north a wide open expanse of grass. You can just barely make out
a road that seems to be traveling alongside the river but the banks are
too steep for you to see very far.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9583.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1169: `Harnessimp: goto 9725`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9725]
  The river continues its descent down the lowlands flowing
ever so gently south. It's hard to believe this is the same river that
came cascading down the mountainside.

<<20>>
```

</details>

### Step 1170: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9725]
  The river continues its descent down the lowlands flowing
ever so gently south. It's hard to believe this is the same river that
came cascading down the mountainside.

<<20>>
```

</details>

### Step 1171: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9725:
East  - Too dark to tell (room 9726)
West  - Too dark to tell (room 9724)

<<20>>
```

</details>

### Step 1172: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9725  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues its descent down the lowlands flowing
ever so gently south. It's hard to believe this is the same river that
came cascading down the mountainside.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1173: `Harnessimp: goto 9726`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9726]
  Small animals and herd animals can be heard in the distance, though
you don't actually see any near the river. Perhaps the steep slopes
pervent them from using the river.

<<20>>
```

</details>

### Step 1174: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9726]
  Small animals and herd animals can be heard in the distance, though
you don't actually see any near the river. Perhaps the steep slopes
pervent them from using the river.

<<20>>
```

</details>

### Step 1175: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9726:
East  - Too dark to tell (room 9784)
West  - Too dark to tell (room 9725)

<<20>>
```

</details>

### Step 1176: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9726  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Small animals and herd animals can be heard in the distance, though
you don't actually see any near the river. Perhaps the steep slopes
pervent them from using the river.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9784.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1177: `Harnessimp: goto 9734`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9734]
  The river flows south through a valley in the mountains. You can see a
small village to the west.

<<20>>
```

</details>

### Step 1178: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9734]
  The river flows south through a valley in the mountains. You can see a
small village to the west.

<<20>>
```

</details>

### Step 1179: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9734:
North - Too dark to tell (room 9719)
South - Too dark to tell (room 9735)

<<20>>
```

</details>

### Step 1180: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9734  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows south through a valley in the mountains. You can see a
small village to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1181: `Harnessimp: goto 9735`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9735]
  The river flows south in the southern end of this wide valley. The walls
of the valley close in to the south.

<<20>>
```

</details>

### Step 1182: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9735]
  The river flows south in the southern end of this wide valley. The walls
of the valley close in to the south.

<<20>>
```

</details>

### Step 1183: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9735:
North - Too dark to tell (room 9734)
South - Too dark to tell (room 9736)
The rain stopped.

<<20>>
```

</details>

### Step 1184: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9735  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows south in the southern end of this wide valley. The walls
of the valley close in to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9736.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1185: `Harnessimp: goto 9736`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9736]
  The river begins to speed up as it cascades down this mountain
crevase. High above you a small rope bridge sways in the wind.

<<20>>
```

</details>

### Step 1186: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9736]
  The river begins to speed up as it cascades down this mountain
crevase. High above you a small rope bridge sways in the wind.

<<20>>
```

</details>

### Step 1187: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9736:
South - Too dark to tell (room 9737)

<<20>>
```

</details>

### Step 1188: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9736  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river begins to speed up as it cascades down this mountain
crevase. High above you a small rope bridge sways in the wind.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9737.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1189: `Harnessimp: goto 9737`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9737]
  The river rapidly flows down this crack in the side of the mountain
to the south. Hopefully you will hear any aproaching rapids.

<<20>>
```

</details>

### Step 1190: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9737]
  The river rapidly flows down this crack in the side of the mountain
to the south. Hopefully you will hear any aproaching rapids.

<<20>>
```

</details>

### Step 1191: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9737:
North - Too dark to tell (room 9736)
South - Too dark to tell (room 9738)

<<20>>
```

</details>

### Step 1192: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9737  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river rapidly flows down this crack in the side of the mountain
to the south. Hopefully you will hear any aproaching rapids.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9736.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9738.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1193: `Harnessimp: goto 9738`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9738]
  The river seems to calm a bit as the crevase widens lessens its
stranglehold on the waters. The river continues to the north
through a crack and flows to the south.

<<20>>
```

</details>

### Step 1194: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9738]
  The river seems to calm a bit as the crevase widens lessens its
stranglehold on the waters. The river continues to the north
through a crack and flows to the south.

<<20>>
```

</details>

### Step 1195: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9738:
North - Too dark to tell (room 9737)
South - Too dark to tell (room 9739)

<<20>>
```

</details>

### Step 1196: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9738  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river seems to calm a bit as the crevase widens lessens its
stranglehold on the waters. The river continues to the north
through a crack and flows to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9737.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9739.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1197: `Harnessimp: goto 9739`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Split in the River [Room 9739]
  The waters of the river crash down upon a rock and split into
two bodies of water. The river you are on continues its southern
course and the new river heads off to the east. To the west you notice
a flat area in the sheer rock where it would be possible to shore your
craft. The River of lost souls also continues to the north.

<<20>>
```

</details>

### Step 1198: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Split in the River [Room 9739]
  The waters of the river crash down upon a rock and split into
two bodies of water. The river you are on continues its southern
course and the new river heads off to the east. To the west you notice
a flat area in the sheer rock where it would be possible to shore your
craft. The River of lost souls also continues to the north.

<<20>>
```

</details>

### Step 1199: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9739:
North - Too dark to tell (room 9738)
East  - Too dark to tell (room 9720)
South - Too dark to tell (room 9740)

<<20>>
```

</details>

### Step 1200: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A Split in the River'
Area: 'New Thalos'
Vnum: 9739  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The waters of the river crash down upon a rock and split into
two bodies of water. The river you are on continues its southern
course and the new river heads off to the east. To the west you notice
a flat area in the sheer rock where it would be possible to shore your
craft. The River of lost souls also continues to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9738.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9740.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1201: `Harnessimp: goto 9740`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9740]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1202: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9740]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1203: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9740:
North - Too dark to tell (room 9739)
South - Too dark to tell (room 9741)

<<20>>
```

</details>

### Step 1204: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9740  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues north and south from here through a water
eroded valley.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9739.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9741.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1205: `Harnessimp: goto 9741`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9741]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1206: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9741]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1207: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9741:
North - Too dark to tell (room 9740)
South - Too dark to tell (room 9742)

<<20>>
```

</details>

### Step 1208: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9741  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues north and south from here through a water
eroded valley.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9740.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9742.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1209: `Harnessimp: goto 9742`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9742]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1210: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9742]
  The river continues north and south from here through a water
eroded valley.

<<20>>
```

</details>

### Step 1211: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9742:
North - Too dark to tell (room 9741)
South - Too dark to tell (room 9743)

<<20>>
```

</details>

### Step 1212: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9742  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues north and south from here through a water
eroded valley.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9741.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9743.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1213: `Harnessimp: goto 9743`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9743]
  The river makes a sharp bend here and heads east towards a large
mountain and north through a valley.

<<20>>
```

</details>

### Step 1214: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The River of Lost Souls [Room 9743]
  The river makes a sharp bend here and heads east towards a large
mountain and north through a valley.

<<20>>
```

</details>

### Step 1215: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9743:
North - Too dark to tell (room 9742)

<<20>>
```

</details>

### Step 1216: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The River of Lost Souls'
Area: 'New Thalos'
Vnum: 9743  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river makes a sharp bend here and heads east towards a large
mountain and north through a valley.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9742.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1217: `Harnessimp: goto 9744`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9744]
  The river widens here, no longer bounded by rock, and flows east
towards a plain.

<<20>>
```

</details>

### Step 1218: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9744]
  The river widens here, no longer bounded by rock, and flows east
towards a plain.

<<20>>
```

</details>

### Step 1219: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9744:
East  - Too dark to tell (room 9745)
West  - Too dark to tell (room 9722)

<<20>>
```

</details>

### Step 1220: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9744  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river widens here, no longer bounded by rock, and flows east
towards a plain.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1221: `Harnessimp: goto 9745`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9745]
  The river continues here east to west.  There is a landing area to the
north where you can gain access to the shore.

<<20>>
```

</details>

### Step 1222: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9745]
  The river continues here east to west.  There is a landing area to the
north where you can gain access to the shore.

<<20>>
```

</details>

### Step 1223: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9745:
East  - Too dark to tell (room 9746)
West  - Too dark to tell (room 9744)

<<20>>
```

</details>

### Step 1224: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9745  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues here east to west.  There is a landing area to the
north where you can gain access to the shore.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9744.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1225: `Harnessimp: goto 9746`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9746]
  The river meanders through the foothills of the eastern mountains.
The air is dryer on this side of the continental divide and it seems
a bit warmer.

<<20>>
```

</details>

### Step 1226: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9746]
  The river meanders through the foothills of the eastern mountains.
The air is dryer on this side of the continental divide and it seems
a bit warmer.

<<20>>
```

</details>

### Step 1227: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9746:
East  - Too dark to tell (room 9747)
West  - Too dark to tell (room 9745)

<<20>>
```

</details>

### Step 1228: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9746  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river meanders through the foothills of the eastern mountains.
The air is dryer on this side of the continental divide and it seems
a bit warmer.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1229: `Harnessimp: goto 9747`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9747]
  The river continues its journey eastward flowing through the
plains. To the west you see the peaks of large snow capped
mountains and to the east you see the outline of a large city.

<<20>>
```

</details>

### Step 1230: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9747]
  The river continues its journey eastward flowing through the
plains. To the west you see the peaks of large snow capped
mountains and to the east you see the outline of a large city.

<<20>>
```

</details>

### Step 1231: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9747:
East  - Too dark to tell (room 9748)
West  - Too dark to tell (room 9746)

<<20>>
```

</details>

### Step 1232: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9747  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river continues its journey eastward flowing through the
plains. To the west you see the peaks of large snow capped
mountains and to the east you see the outline of a large city.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1233: `Harnessimp: goto 9748`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9748]
  The river flows east and west from here.

<<20>>
```

</details>

### Step 1234: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9748]
  The river flows east and west from here.

<<20>>
```

</details>

### Step 1235: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9748:
East  - Too dark to tell (room 9749)
West  - Too dark to tell (room 9747)

<<20>>
```

</details>

### Step 1236: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9748  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows east and west from here.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1237: `Harnessimp: goto 9749`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9749]
  The river slows as it widens and meanders through the lowlands. A
small dock give access to the north shore.

<<20>>
```

</details>

### Step 1238: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9749]
  The river slows as it widens and meanders through the lowlands. A
small dock give access to the north shore.

<<20>>
```

</details>

### Step 1239: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9749:
East  - Too dark to tell (room 9723)
West  - Too dark to tell (room 9748)

<<20>>
```

</details>

### Step 1240: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9749  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river slows as it widens and meanders through the lowlands. A
small dock give access to the north shore.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1241: `Harnessimp: goto 9750`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Igor's Secret Chamber [Room 9750]
       (Humming) A glove with blades mounted on it lies here

<<20>>
```

</details>

### Step 1242: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Igor's Secret Chamber [Room 9750]
       (Humming) A glove with blades mounted on it lies here

<<20>>
```

</details>

### Step 1243: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9750:
None.

<<20>>
```

</details>

### Step 1244: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Name: 'Igor's Secret Chamber'
Area: 'New Thalos'
Vnum: 9750  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Characters: harnessimp.
Objects:    daemon.
Door: 4.  To: 9636.  Key: 9591.  Exit flags: 39.
Keyword: 'secret sesame'.  Description: (none).

<<20>>
```

</details>

### Step 1245: `Harnessimp: goto 9772`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9772]
  The river flows to the east under the walls of Midgaard and west
snaking through a dark forest.

<<20>>
```

</details>

### Step 1246: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9772]
  The river flows to the east under the walls of Midgaard and west
snaking through a dark forest.

<<20>>
```

</details>

### Step 1247: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9772:
East  - Too dark to tell (room 3200)
West  - Too dark to tell (room 9773)

<<20>>
```

</details>

### Step 1248: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'On the Dark River'
Area: 'New Thalos'
Vnum: 9772  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river flows to the east under the walls of Midgaard and west
snaking through a dark forest.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 3200.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9773.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1249: `Harnessimp: goto 9773`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9773]
  The river continues east and west meandering through the woods.

<<20>>
```

</details>

### Step 1250: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9773]
  The river continues east and west meandering through the woods.

<<20>>
```

</details>

### Step 1251: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9773:
East  - Too dark to tell (room 9772)
West  - Too dark to tell (room 9774)

<<20>>
```

</details>

### Step 1252: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'On the Dark River'
Area: 'New Thalos'
Vnum: 9773  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
The river continues east and west meandering through the woods.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9772.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9774.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1253: `Harnessimp: goto 9774`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9774]
  The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.

<<20>>
```

</details>

### Step 1254: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9774]
  The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.

<<20>>
```

</details>

### Step 1255: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9774:
North - Too dark to tell (room 6123)
East  - Too dark to tell (room 9773)
West  - Too dark to tell (room 9775)

<<20>>
```

</details>

### Step 1256: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the Dark River'
Area: 'New Thalos'
Vnum: 9774  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6123.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9773.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9775.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1257: `Harnessimp: goto 9775`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9775]
  The river continues east meandering through the woods.

<<20>>
```

</details>

### Step 1258: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the Dark River [Room 9775]
  The river continues east meandering through the woods.

<<20>>
```

</details>

### Step 1259: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9775:
East  - Too dark to tell (room 9774)

<<20>>
```

</details>

### Step 1260: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'On the Dark River'
Area: 'New Thalos'
Vnum: 9775  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
The river continues east meandering through the woods.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9774.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1261: `Harnessimp: goto 9778`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Freefall [Room 9778]
  As your fingers slowly slip from the handguides you feel a sudden
euphoria as you freefall the 200 + feet to your death.

<<20>>
```

</details>

### Step 1262: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Freefall [Room 9778]
  As your fingers slowly slip from the handguides you feel a sudden
euphoria as you freefall the 200 + feet to your death.

<<20>>
```

</details>

### Step 1263: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9778:
None.

<<20>>
```

</details>

### Step 1264: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Name: 'Freefall'
Area: 'New Thalos'
Vnum: 9778  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 6.
Description:
As your fingers slowly slip from the handguides you feel a sudden
euphoria as you freefall the 200 + feet to your death.
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 1265: `Harnessimp: goto 9781`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On the Plains [Room 9781]
  You stand on an open expanse of grass extending in all directions. To
the south of you stand the might northern gates of New Thalos. East
and west of you the grassy fields continue and north, in the distance,
you see a line of trees.

<<20>>
```

</details>

### Step 1266: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On the Plains [Room 9781]
  You stand on an open expanse of grass extending in all directions. To
the south of you stand the might northern gates of New Thalos. East
and west of you the grassy fields continue and north, in the distance,
you see a line of trees.

<<20>>
```

</details>

### Step 1267: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9781:
North - Too dark to tell (room 9782)
East  - On the Plains (room 9781)
South - Outside the Northern Gate of New Thalos (room 9667)
West  - On the Plains (room 9781)

<<20>>
```

</details>

### Step 1268: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'On the Plains'
Area: 'New Thalos'
Vnum: 9781  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand on an open expanse of grass extending in all directions. To
the south of you stand the might northern gates of New Thalos. East
and west of you the grassy fields continue and north, in the distance,
you see a line of trees.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9782.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9781.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9667.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9781.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1269: `Harnessimp: goto 9782`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Plains [Room 9782]
  You stand on an open field of grass. The forest to the north is
closer but still a good distance away. To the south a small dirt
path has been trodden into the ground heading towards New Thalos.

<<20>>
```

</details>

### Step 1270: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Plains [Room 9782]
  You stand on an open field of grass. The forest to the north is
closer but still a good distance away. To the south a small dirt
path has been trodden into the ground heading towards New Thalos.

<<20>>
```

</details>

### Step 1271: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9782:
North - Too dark to tell (room 9783)
East  - On the Plains (room 9782)
South - Too dark to tell (room 9781)
West  - On the Plains (room 9782)

<<20>>
```

</details>

### Step 1272: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'On the Plains'
Area: 'New Thalos'
Vnum: 9782  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand on an open field of grass. The forest to the north is
closer but still a good distance away. To the south a small dirt
path has been trodden into the ground heading towards New Thalos.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9783.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9782.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9781.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9782.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1273: `Harnessimp: goto 9783`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Edge of the forest [Room 9783]
  You stand at the edge of a huge forest. The line of trees
continues as far as the eye can see to the east and west. A large
expanse of grass spreads out to the south.

<<20>>
```

</details>

### Step 1274: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Edge of the forest [Room 9783]
  You stand at the edge of a huge forest. The line of trees
continues as far as the eye can see to the east and west. A large
expanse of grass spreads out to the south.

<<20>>
```

</details>

### Step 1275: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9783:
East  - Edge of the forest (room 9783)
South - Too dark to tell (room 9782)
West  - Edge of the forest (room 9783)

<<20>>
```

</details>

### Step 1276: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Edge of the forest'
Area: 'New Thalos'
Vnum: 9783  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the edge of a huge forest. The line of trees
continues as far as the eye can see to the east and west. A large
expanse of grass spreads out to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9783.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9782.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9783.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1277: `Harnessimp: goto 9784`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9784]
  The river broadens even more here and the waters become murky. The
smell of saltwater has reached you from the east. The Dragon Sea
cannot be far away. To the east you can see the faint outline
of a city and to the north you see a large expanse of grass.

<<20>>
```

</details>

### Step 1278: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Ishtar River [Room 9784]
  The river broadens even more here and the waters become murky. The
smell of saltwater has reached you from the east. The Dragon Sea
cannot be far away. To the east you can see the faint outline
of a city and to the north you see a large expanse of grass.

<<20>>
```

</details>

### Step 1279: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9784:
East  - Too dark to tell (room 9785)
West  - Too dark to tell (room 9726)

<<20>>
```

</details>

### Step 1280: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Ishtar River'
Area: 'New Thalos'
Vnum: 9784  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The river broadens even more here and the waters become murky. The
smell of saltwater has reached you from the east. The Dragon Sea
cannot be far away. To the east you can see the faint outline
of a city and to the north you see a large expanse of grass.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9785.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1281: `Harnessimp: goto 9785`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The river delta [Room 9785]
  This is where the river empties out into the Dragon Sea. The backrush
of water has kicked up a lot of sand and the blue sea is stained where
the river empties. Looking east, all you can see is water....all the way
to the horizon. North of here is a small dock you think you should be
able to reach with out too much trouble. The river stretches off to
the west back towards New Thalos.

<<20>>
```

</details>

### Step 1282: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The river delta [Room 9785]
  This is where the river empties out into the Dragon Sea. The backrush
of water has kicked up a lot of sand and the blue sea is stained where
the river empties. Looking east, all you can see is water....all the way
to the horizon. North of here is a small dock you think you should be
able to reach with out too much trouble. The river stretches off to
the west back towards New Thalos.

<<20>>
```

</details>

### Step 1283: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9785:
East  - Too dark to tell (room 9786)
West  - Too dark to tell (room 9784)

<<20>>
```

</details>

### Step 1284: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The river delta'
Area: 'New Thalos'
Vnum: 9785  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is where the river empties out into the Dragon Sea. The backrush
of water has kicked up a lot of sand and the blue sea is stained where
the river empties. Looking east, all you can see is water....all the way
to the horizon. North of here is a small dock you think you should be
able to reach with out too much trouble. The river stretches off to
the west back towards New Thalos.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9786.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9784.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1285: `Harnessimp: goto 9786`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9786]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the north.

<<20>>
```

</details>

### Step 1286: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9786]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the north.

<<20>>
```

</details>

### Step 1287: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9786:
North - Too dark to tell (room 9787)
West  - Too dark to tell (room 9785)

<<20>>
```

</details>

### Step 1288: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9786  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9787.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9785.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1289: `Harnessimp: goto 9787`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9787]
  The Dragon Sea comes up along the shore here, the deep blue waters
rolling in and crashing against the beach. To the north you see a
small dock jutting out into the surf.

<<20>>
```

</details>

### Step 1290: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9787]
  The Dragon Sea comes up along the shore here, the deep blue waters
rolling in and crashing against the beach. To the north you see a
small dock jutting out into the surf.

<<20>>
```

</details>

### Step 1291: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9787:
North - On a dock (room 9795)
East  - Too dark to tell (room 9796)
South - Too dark to tell (room 9786)

<<20>>
```

</details>

### Step 1292: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9787  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The Dragon Sea comes up along the shore here, the deep blue waters
rolling in and crashing against the beach. To the north you see a
small dock jutting out into the surf.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9795.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9796.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9786.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1293: `Harnessimp: goto 9788`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9788]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the south.

<<20>>
```

</details>

### Step 1294: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9788]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the south.

<<20>>
```

</details>

### Step 1295: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9788:
East  - Too dark to tell (room 9797)
South - On a dock (room 9795)

<<20>>
```

</details>

### Step 1296: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9788  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9797.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9795.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1297: `Harnessimp: goto 9789`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9789]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.

<<20>>
```

</details>

### Step 1298: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9789]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.

<<20>>
```

</details>

### Step 1299: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9789:
South - Too dark to tell (room 9796)
West  - On a dock (room 9795)
Down  - Too dark to tell (room 9798)

<<20>>
```

</details>

### Step 1300: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9789  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9796.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9795.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9798.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1301: `Harnessimp: goto 9790`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
On a road [Room 9790]
  The people of New Thalos take great pride in the services their
city may provide. One of these services is the construction crews
that go to great lengths to keep all the roads in order. Although
the taxes in New Thalos are higher than other cities in the realm
most of the money is used for the good of the people.
A vulture circles above you.

<<20>>
```

</details>

### Step 1302: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
On a road [Room 9790]
  The people of New Thalos take great pride in the services their
city may provide. One of these services is the construction crews
that go to great lengths to keep all the roads in order. Although
the taxes in New Thalos are higher than other cities in the realm
most of the money is used for the good of the people.
A vulture circles above you.

<<20>>
```

</details>

### Step 1303: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9790:
East  - On a road (room 9791)
West  - Outside the Eastern Gate of New Thalos (room 9668)

<<20>>
```

</details>

### Step 1304: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'On a road'
Area: 'New Thalos'
Vnum: 9790  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The people of New Thalos take great pride in the services their
city may provide. One of these services is the construction crews
that go to great lengths to keep all the roads in order. Although
the taxes in New Thalos are higher than other cities in the realm
most of the money is used for the good of the people.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9791.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9668.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1305: `Harnessimp: goto 9791`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On a road [Room 9791]
  You walk along a well used road with beautiful scenery. To the north
tall pine trees form a wall that goes on for miles. Between the road
and the trees lies a great expanse of grassy plains. South of here,
beyond the river, lie the Sands of Sorrow. The road continues
east and west.

<<20>>
```

</details>

### Step 1306: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On a road [Room 9791]
  You walk along a well used road with beautiful scenery. To the north
tall pine trees form a wall that goes on for miles. Between the road
and the trees lies a great expanse of grassy plains. South of here,
beyond the river, lie the Sands of Sorrow. The road continues
east and west.

<<20>>
```

</details>

### Step 1307: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9791:
East  - On a road (room 9792)
West  - On a road (room 9790)

<<20>>
```

</details>

### Step 1308: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'On a road'
Area: 'New Thalos'
Vnum: 9791  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk along a well used road with beautiful scenery. To the north
tall pine trees form a wall that goes on for miles. Between the road
and the trees lies a great expanse of grassy plains. South of here,
beyond the river, lie the Sands of Sorrow. The road continues
east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9792.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9790.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1309: `Harnessimp: goto 9792`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On a road [Room 9792]
  The Dragon Sea can be seen to the east now spreading out to unkown
lands. The road continues east and west. To the south you hear the
sounds of boats traveling the Ishtar delivering goods.

<<20>>
```

</details>

### Step 1310: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On a road [Room 9792]
  The Dragon Sea can be seen to the east now spreading out to unkown
lands. The road continues east and west. To the south you hear the
sounds of boats traveling the Ishtar delivering goods.

<<20>>
```

</details>

### Step 1311: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9792:
East  - On a road (room 9793)
West  - On a road (room 9791)

<<20>>
```

</details>

### Step 1312: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On a road'
Area: 'New Thalos'
Vnum: 9792  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The Dragon Sea can be seen to the east now spreading out to unkown
lands. The road continues east and west. To the south you hear the
sounds of boats traveling the Ishtar delivering goods.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9793.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9791.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1313: `Harnessimp: goto 9793`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On a road [Room 9793]
  This is the main land route through the land. Merchants can bring their goods
to the coastline and have them ferried onto ships for export. Travel
by foot west will take you through New Thalos up and over the Eastern
Mountains and down into Midgaard.

<<20>>
```

</details>

### Step 1314: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On a road [Room 9793]
  This is the main land route through the land. Merchants can bring their goods
to the coastline and have them ferried onto ships for export. Travel
by foot west will take you through New Thalos up and over the Eastern
Mountains and down into Midgaard.

<<20>>
```

</details>

### Step 1315: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9793:
East  - Near the shore (room 9794)
West  - On a road (room 9792)

<<20>>
```

</details>

### Step 1316: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On a road'
Area: 'New Thalos'
Vnum: 9793  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the main land route through the land. Merchants can bring their goods
to the coastline and have them ferried onto ships for export. Travel
by foot west will take you through New Thalos up and over the Eastern
Mountains and down into Midgaard.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9794.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9792.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1317: `Harnessimp: goto 9794`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Near the shore [Room 9794]
  The road ends here turning into a small dirt path leading down the
beach and onto a dock. To the north and south you see the coastline
stretching out before you. West of here the lowlands roll up into
huge snow capped mountains.

<<20>>
```

</details>

### Step 1318: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Near the shore [Room 9794]
  The road ends here turning into a small dirt path leading down the
beach and onto a dock. To the north and south you see the coastline
stretching out before you. West of here the lowlands roll up into
huge snow capped mountains.

<<20>>
```

</details>

### Step 1319: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9794:
East  - On a dock (room 9795)
West  - On a road (room 9793)

<<20>>
```

</details>

### Step 1320: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Near the shore'
Area: 'New Thalos'
Vnum: 9794  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The road ends here turning into a small dirt path leading down the
beach and onto a dock. To the north and south you see the coastline
stretching out before you. West of here the lowlands roll up into
huge snow capped mountains.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9795.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9793.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1321: `Harnessimp: goto 9795`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On a dock [Room 9795]
  You stand on a simple wooden dock that acts as an extension of the road
to the west. The dock seems to have been here for quite a long time
but is still sturdy. A small ladder has been built on the eastern end
to allow easy access to and from ships.

<<20>>
```

</details>

### Step 1322: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On a dock [Room 9795]
  You stand on a simple wooden dock that acts as an extension of the road
to the west. The dock seems to have been here for quite a long time
but is still sturdy. A small ladder has been built on the eastern end
to allow easy access to and from ships.

<<20>>
```

</details>

### Step 1323: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9795:
North - Too dark to tell (room 9788)
East  - Too dark to tell (room 9789)
South - Too dark to tell (room 9787)
West  - Near the shore (room 9794)

<<20>>
```

</details>

### Step 1324: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'On a dock'
Area: 'New Thalos'
Vnum: 9795  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand on a simple wooden dock that acts as an extension of the road
to the west. The dock seems to have been here for quite a long time
but is still sturdy. A small ladder has been built on the eastern end
to allow easy access to and from ships.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9788.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9789.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9787.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9794.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1325: `Harnessimp: goto 9796`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9796]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.

<<20>>
```

</details>

### Step 1326: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9796]
  You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.

<<20>>
```

</details>

### Step 1327: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9796:
North - Too dark to tell (room 9789)
West  - Too dark to tell (room 9787)

<<20>>
```

</details>

### Step 1328: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9796  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on the clear blue seas of the Dragon Sea.
 Water extends in all directions as far as the eye
 can see. Off in the distance you think you might
 see a small dock to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9789.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9787.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1329: `Harnessimp: goto 9797`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9797]
  The ocean spreads out in all directions rolling gently. In the distance
you can see an island on the horizon. To the west you see the mainland.

<<20>>
```

</details>

### Step 1330: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Dragon Sea [Room 9797]
  The ocean spreads out in all directions rolling gently. In the distance
you can see an island on the horizon. To the west you see the mainland.

<<20>>
```

</details>

### Step 1331: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9797:
South - Too dark to tell (room 9789)
West  - Too dark to tell (room 9788)

<<20>>
```

</details>

### Step 1332: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Dragon Sea'
Area: 'New Thalos'
Vnum: 9797  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ocean spreads out in all directions rolling gently. In the distance
you can see an island on the horizon. To the west you see the mainland.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9789.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9788.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1333: `Harnessimp: goto 9798`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Under the dock [Room 9798]
  You are swimming underneath the dock. You can see the four wooden
pylons that support the structure. The murky water clouds your vision
as you gaze westward, but you think you can make out an iron grating in
that direction.

<<20>>
```

</details>

### Step 1334: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Under the dock [Room 9798]
  You are swimming underneath the dock. You can see the four wooden
pylons that support the structure. The murky water clouds your vision
as you gaze westward, but you think you can make out an iron grating in
that direction.

<<20>>
```

</details>

### Step 1335: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9798:
West  - Too dark to tell (room 9799)
Up    - Too dark to tell (room 9789)

<<20>>
```

</details>

### Step 1336: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under the dock'
Area: 'New Thalos'
Vnum: 9798  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are swimming underneath the dock. You can see the four wooden
pylons that support the structure. The murky water clouds your vision
as you gaze westward, but you think you can make out an iron grating in
that direction.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9799.  Key: 1.  Exit flags: 1.
Keyword: 'grate'.  Description: (none).
Door: 4.  To: 9789.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1337: `Harnessimp: goto 9799`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Lair of the Ixitxachitl [Room 9799]
  Blood swirls around in the water as the Ixitxachitl devours the
last of its meal. Swirling around quickly as you intrude upon
its meal the large sting ray attacks!
A very large ray with a wicked looking tail swims here.

<<20>>
```

</details>

### Step 1338: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Lair of the Ixitxachitl [Room 9799]
  Blood swirls around in the water as the Ixitxachitl devours the
last of its meal. Swirling around quickly as you intrude upon
its meal the large sting ray attacks!
A very large ray with a wicked looking tail swims here.

<<20>>
```

</details>

### Step 1339: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9799:
East  - Too dark to tell (room 9798)

<<20>>
```

</details>

### Step 1340: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Lair of the Ixitxachitl'
Area: 'New Thalos'
Vnum: 9799  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Blood swirls around in the water as the Ixitxachitl devours the
last of its meal. Swirling around quickly as you intrude upon
its meal the large sting ray attacks!
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9798.  Key: -1.  Exit flags: 1.
Keyword: 'grate'.  Description: (none).

<<20>>
```

</details>

### Step 1341: `Harnessimp: look ixitxachitl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a large ray with sharp fangs and a barbed tail.
The Ixitxachitl is in excellent condition.

<<20>>
```

</details>

### Step 1342: `Harnessimp: stat mob ixitxachitl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle ixitxachitl
Vnum: 9591  Format: new  Race: human  Group: 0  Sex: none  Room: 9799
Count: 1  Killed: 0
Str: 20(20)  Int: 17(17)  Wis: 21(21)  Dex: 17(17)  Con: 19(19)
Hp: 902/902  Mana: 176/176  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -500  Gold: 15  Silver: 58  Exp: 0
Armor: pierce: -110  bash: -110  slash: -110  magic: 40
Hit: 3  Dam: 13  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel cleric warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Ixitxachitl
Long  description: A very large ray with a wicked looking tail swims here.

<<20>>
```

</details>

### Step 1343: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13697, port 13697.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1344: `final drain`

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

- **No DRIFT START.** 2 rngcheck steps, and stock and port agree in every one.
- **Coverage.** 257 rooms in 1 areas (newthalos.are), in area.lst order, with a reseed before each area: goto, look, exits, stat room. Then each mob that an 'M' reset puts in the room gets `look` (its 'E' equipment) and `stat mob` (its rolled stats, carry count and weight); a shop keeper's room gets `list` (its 'G' wares); a container that an 'O' reset puts there gets `look in`. The rngcheck after each area counts every draw of the visit, ticks and area resets included.
- A reset mob that has wandered off, or died, gives the same "not here" line on both servers (4 such lines per server).
- **Fixed on the first run (commit 520bb6c).** `stat room` in rooms 9689, 9703 and 9704 showed an extra blank line in an exit keyword ("secret door", "cell cell"). Same bare-CR cause as the black gyvel in census_rooms_02. Now the same on both.
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** The run uses the round-4 runner (bd43239). It compares every pass that brought output and the pass at which each socket closed, for every player and step. The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches. On the round-3 runner (42f63a0) the report was the same apart from its Port line.
- 1344 steps, 1421 passes on each server.
