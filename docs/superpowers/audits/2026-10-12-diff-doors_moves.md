# Differential run: `doors_moves`

| | |
|---|---|
| Scenario | `doors_moves` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 89447c0 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing), 4 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8, 10 |
| Steps | 837, 1200 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Walker | 13 / 13 |  | telnet |
| 7 | Walker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Doorman | 13 / 13 |  | telnet |
| 9 | Doorman: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | login Onlooka | 13 / 13 |  | telnet |
| 11 | Onlooka: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: rngseed 153000 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Walker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Doorman: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Onlooka: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: advance Walker 51 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: advance Doorman 30 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: set skill Doorman 'pick lock' 100 | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 316 / 316 | same |
| 21 | Harnessimp: rngseed 153001 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: transfer Walker 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: transfer Doorman 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: transfer Onlooka 3111 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: goto 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Walker: open | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Walker: close | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Walker: lock | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Walker: unlock | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Walker: open nothing | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Walker: close nothing | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Walker: lock nothing | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Walker: unlock nothing | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Walker: open east | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Walker: close east | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Walker: close east | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Walker: lock east | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Walker: unlock east | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Walker: open door | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Walker: open door | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Walker: open west | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Walker: lock west | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Walker: unlock west | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Walker: close w | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Walker: open e | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Doorman: pick | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Doorman: pick nothing | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 54 | Doorman: pick east | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 56 | Walker: close east | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Doorman: pick east | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 59 | Doorman: pick west | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 61 | Doorman: pick west | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 63 | Walker: open west | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 66 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 665 / 665 | same |
| 67 | Harnessimp: rngseed 153002 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: goto 3142 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load obj 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: give key Walker | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: transfer Onlooka 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Walker: close east | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Walker: lock east | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Walker: lock east | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Walker: unlock east | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Walker: unlock east | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Walker: lock east | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Walker: open east | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Walker: unlock east | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Walker: open east | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Walker: open south | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Walker: unlock south | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: load obj 3137 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: give steel Walker | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Walker: unlock south | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Walker: open south | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 91 | Walker: close north | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Walker: lock north | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Walker: unlock north | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Walker: open north | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 97 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 306 / 306 | same |
| 98 | Harnessimp: rngseed 153003 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: goto 3110 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 102 | Walker: close west | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Walker: lock west | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: set char beggar level 36 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Doorman: pick west | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 108 | Harnessimp: force beggar sleep | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Doorman: pick west | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 111 | Harnessimp: purge beggar | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 198 / 198 | same |
| 113 | Harnessimp: rngseed 153004 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: transfer Walker 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: transfer Doorman 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: goto 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Doorman: pick north | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 119 | Walker: unlock north | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: set skill Harnessimp 'pick lock' 100 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: pick north | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 123 | Walker: open north | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: transfer Onlooka 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: goto 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: goto 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 131 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 133 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 279 / 279 | same |
| 134 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: rngseed 153005 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: set char Walker move 200 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: rngseed 153100 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: transfer Walker 1212 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 146 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: transfer Walker 1213 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 151 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: transfer Walker 616 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 156 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: transfer Walker 1652 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 161 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: transfer Walker 6540 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 166 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: transfer Walker 9110 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 171 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: transfer Walker 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: transfer Walker 8747 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 181 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: rngseed 153108 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: transfer Walker 1215 | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 189 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: transfer Walker 1215 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 194 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: transfer Walker 611 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 199 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: transfer Walker 1103 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 204 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: transfer Walker 1122 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 209 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: transfer Walker 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 214 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: transfer Walker 3113 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 219 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: transfer Walker 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: rngseed 153116 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: transfer Walker 3529 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 237 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: transfer Walker 612 | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 242 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: transfer Walker 612 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 247 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: transfer Walker 612 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 252 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: transfer Walker 312 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 257 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: transfer Walker 1128 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 262 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: transfer Walker 6500 | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 267 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: rngseed 153124 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: transfer Walker 1517 | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: transfer Walker 5056 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 280 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: transfer Walker 1651 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 285 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: transfer Walker 1102 | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 290 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: transfer Walker 1100 | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 295 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: transfer Walker 1100 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 300 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: transfer Walker 9217 | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 305 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: transfer Walker 9207 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 310 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: rngseed 153132 | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: transfer Walker 9228 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 318 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: transfer Walker 6503 | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 323 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: transfer Walker 1126 | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 328 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: transfer Walker 1126 | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 333 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: transfer Walker 9248 | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 338 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: transfer Walker 315 | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 343 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: transfer Walker 324 | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 348 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: transfer Walker 9251 | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 353 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: rngseed 153140 | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: transfer Walker 9111 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 361 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: transfer Walker 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 366 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: transfer Walker 6562 | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 371 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: transfer Walker 9206 | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 376 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: transfer Walker 6502 | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 381 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: transfer Walker 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 386 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: transfer Walker 901 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: transfer Walker 5062 | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 396 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: rngseed 153148 | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: transfer Walker 3114 | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 404 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: transfer Walker 9229 | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 409 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: transfer Walker 9252 | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 414 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: transfer Walker 9229 | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 419 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: transfer Walker 3203 | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: transfer Walker 3203 | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: transfer Walker 1520 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: transfer Walker 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: rngseed 153156 | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: transfer Walker 3057 | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: transfer Walker 902 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: transfer Walker 3057 | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: transfer Walker 8753 | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 462 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: transfer Walker 3530 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 467 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: transfer Walker 5025 | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 472 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: transfer Walker 5029 | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 477 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: transfer Walker 5024 | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 482 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: rngseed 153164 | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: transfer Walker 6123 | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: transfer Walker 9774 | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: transfer Walker 5014 | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 500 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: transfer Walker 5015 | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 505 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: transfer Walker 5006 | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: transfer Walker 5002 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1184 / 1184 | same |
| 517 | Harnessimp: rngseed 153012 | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: transfer Walker 1220 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 522 | Walker: report | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 523 | Harnessimp: transfer Walker 1221 | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Walker: down | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 527 | Walker: report | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 528 | Harnessimp: transfer Walker 7427 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 532 | Walker: report | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 533 | Harnessimp: transfer Walker 7426 | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 537 | Walker: report | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 538 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 723 / 723 | same |
| 539 | Harnessimp: rngseed 153013 | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: load obj 3051 | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: give canoe Walker | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: transfer Walker 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 548 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: transfer Walker 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 553 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: transfer Walker 1517 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 558 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: transfer Walker 6123 | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 563 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: transfer Walker 5006 | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Walker: west | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 568 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: transfer Walker 3203 | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 573 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: transfer Walker 3203 | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 578 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: transfer Walker 1520 | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 583 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: transfer Walker 9774 | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 588 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: transfer Walker 5002 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 593 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: transfer Walker 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 598 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Walker: drop canoe | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3580 / 3580 | same |
| 603 | Harnessimp: rngseed 153006 | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: transfer Walker 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: goto 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: load obj 3051 | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: give canoe Walker | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: transfer Walker 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 616 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: goto 3203 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Walker: drop canoe | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: set char Walker move 1 | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 627 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: set char Walker move 200 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: transfer Walker 3017 | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Walker: rest | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Walker: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Walker: wake | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Walker: stand | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Walker: east | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Walker: north | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 650 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2094 / 2094 | same |
| 652 | Harnessimp: rngseed 153007 | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: goto 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: load obj 3091 | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: give potion Walker | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Walker: quaff potion | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 666 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: transfer Walker 3057 | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 671 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: transfer Walker 3049 | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 676 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: transfer Walker 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Walker: up | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 681 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1417 / 1417 | same |
| 683 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: rngseed 153008 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: set char Walker move 200 | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: transfer Walker 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: restore Walker | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Walker: recall | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: transfer Walker 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Walker: / | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Walker: report | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Walker: recall | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: transfer Walker 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Walker: recall | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: goto 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: force beggar recall | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: purge beggar | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: transfer Walker 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1492 / 1492 | same |
| 708 | Walker: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Onlooka: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: rngseed 153009 | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: set char Walker move 200 | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: transfer Walker 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: transfer Doorman 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Doorman: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Walker: enter | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Walker: enter nothing | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Walker: enter bag | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: set obj gate v0 3 | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Walker: south | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Walker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 732 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Walker: look | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Doorman: look | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1502 / 1502 | same |
| 738 | Harnessimp: rngseed 153010 | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Doorman: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: transfer Walker 2 | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: transfer Doorman 2 | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: set obj gate v1 3 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: set obj gate v4 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Walker: open gate | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Walker: open gate | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Walker: close gate | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Walker: lock gate | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Walker: unlock gate | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Walker: lock gate | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Doorman: pick gate | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 758 | Doorman: pick gate | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 760 | Walker: open gate | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: set obj gate v1 1 | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: set obj gate v4 -1 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Walker: close gate | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Walker: lock gate | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Doorman: pick gate | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 767 | Harnessimp: set obj gate v1 33 | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: set obj gate v4 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Walker: close gate | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Walker: lock gate | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Doorman: pick gate | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 773 | Walker: unlock gate | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Walker: close gate | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Doorman: pick gate | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Doorman: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 778 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4547 / 4547 | same |
| 779 | Harnessimp: rngseed 153011 | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: transfer Walker 1 | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: transfer Doorman 1 | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Doorman: follow Walker | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: set obj gate v2 1 | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: transfer Walker 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: transfer Doorman 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: set obj gate v2 4 | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Doorman: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Doorman: look | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Doorman: follow self | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: transfer Walker 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: goto 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: set obj gate v2 16 | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: set obj gate v3 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1529 / 1529 | same |
| 815 | Harnessimp: transfer Walker 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: set obj gate v3 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: transfer Walker 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: goto 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: set obj gate v0 0 | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: set obj gate v1 0 | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: set obj gate v2 0 | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: set obj gate v3 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: set obj gate v4 0 | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: set obj gate v2 2 | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Walker: enter gate | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3115 / 3115 | same |
| 837 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Walker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Walker: stock WILL ECHO after 'Give me a password for Walker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Walker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Walker (Y/N)? New character.
Give me a password for Walker:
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

### Step 7: `Walker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Doorman`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Doorman: stock WILL ECHO after 'Give me a password for Doorman: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Doorman: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman has entered the game.

<<20>>
```

</details>

#### Doorman

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Doorman (Y/N)? New character.
Give me a password for Doorman:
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
Walker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Doorman: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `login Onlooka`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Onlooka: stock WILL ECHO after 'Give me a password for Onlooka: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Onlooka: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka has entered the game.

<<20>>
```

</details>

#### Onlooka

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Onlooka (Y/N)? New character.
Give me a password for Onlooka:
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
Doorman the Pilferer is here.
Walker the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 11: `Onlooka: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `Harnessimp: rngseed 153000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 13: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 14: `Walker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 15: `Doorman: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Onlooka: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 17: `Harnessimp: advance Walker 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<20>>
```

</details>

### Step 18: `Harnessimp: advance Doorman 30`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Doorman

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 30.

<<20>>
```

</details>

### Step 19: `Harnessimp: set skill Doorman 'pick lock' 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: rngstat`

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

### Step 21: `Harnessimp: rngseed 153001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Harnessimp: transfer Walker 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 23: `Harnessimp: transfer Doorman 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Doorman disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<20>>
```

</details>

#### Doorman

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 24: `Harnessimp: transfer Onlooka 3111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Onlooka disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Onlooka

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Road
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

### Step 25: `Harnessimp: goto 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Doorman the Master of Touch is here.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 26: `Walker: open`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Open what?

<<20>>
```

</details>

### Step 27: `Walker: close`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Close what?

<<20>>
```

</details>

### Step 28: `Walker: lock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Lock what?

<<20>>
```

</details>

### Step 29: `Walker: unlock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Unlock what?

<<20>>
```

</details>

### Step 30: `Walker: open nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 31: `Walker: close nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 32: `Walker: lock nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 33: `Walker: unlock nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 34: `Walker: open east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<20>>
```

</details>

### Step 35: `Walker: close east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

### Step 36: `Walker: close east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already closed.

<<20>>
```

</details>

### Step 37: `Walker: lock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be locked.

<<20>>
```

</details>

### Step 38: `Walker: unlock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be unlocked.

<<20>>
```

</details>

### Step 39: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is closed.

<<20>>
```

</details>

### Step 40: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Walker: open door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door opens.

<<20>>
```

</details>

### Step 42: `Walker: open door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<20>>
```

</details>

### Step 43: `Walker: open west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's locked.

<<20>>
```

</details>

### Step 44: `Walker: lock west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lack the key.

<<20>>
```

</details>

### Step 45: `Walker: unlock west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lack the key.

<<20>>
```

</details>

### Step 46: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is closed.

<<20>>
```

</details>

### Step 47: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 48: `Walker: close w`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
That's not a container.

<<20>>
```

</details>

### Step 49: `Walker: open e`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<20>>
```

</details>

### Step 50: `Doorman: pick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
Pick what?

<<20>>
```

</details>

### Step 51: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 52: `Doorman: pick nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
I see no nothing here.

<<20>>
```

</details>

### Step 53: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 54: `Doorman: pick east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
It's not closed.

<<20>>
```

</details>

### Step 55: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 56: `Walker: close east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

### Step 57: `Doorman: pick east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be picked.

<<20>>
```

</details>

### Step 58: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `Doorman: pick west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the door.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the door.

<<20>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 60: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 61: `Doorman: pick west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already unlocked.

<<20>>
```

</details>

### Step 62: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 63: `Walker: open west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

### Step 64: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves west.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
Captain's Office
  You are in the Office of the Captain of the Guard.  The Midgaard Coat of
Arms is hanging on the north wall and a heavy steel door is to the south.
     A safe is placed in a dark corner of the room.
     A desk is set against the western wall.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
The captain of the guard is looking very upset.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves west.

<<20>>
```

</details>

### Step 65: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 665, port 665.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 67: `Harnessimp: rngseed 153002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 68: `Harnessimp: goto 3142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Captain's Office
  You are in the Office of the Captain of the Guard.  The Midgaard Coat of
Arms is hanging on the north wall and a heavy steel door is to the south.
     A safe is placed in a dark corner of the room.
     A desk is set against the western wall.
Walker the Knight Hero is here.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
The captain of the guard is looking very upset.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 69: `Harnessimp: load obj 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a key!

<<20>>
```

</details>

### Step 70: `Harnessimp: give key Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a key to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a key.

<<20>>
```

</details>

### Step 71: `Harnessimp: transfer Onlooka 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Onlooka arrives from a puff of smoke.

<<20>>
```

</details>

#### Onlooka

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Doorman the Master of Touch is here.

<<20>>
```

</details>

### Step 72: `Walker: close east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker closes the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

### Step 73: `Walker: lock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 74: `Walker: lock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already locked.

<<20>>
```

</details>

### Step 75: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is closed.

<<20>>
```

</details>

### Step 76: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 77: `Walker: unlock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 78: `Walker: unlock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already unlocked.

<<20>>
```

</details>

### Step 79: `Walker: lock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 80: `Walker: open east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's locked.

<<20>>
```

</details>

### Step 81: `Walker: unlock east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 82: `Walker: open east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

The door opens.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The door opens.

<<20>>
```

</details>

### Step 83: `Walker: open south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's locked.

<<20>>
```

</details>

### Step 84: `Walker: unlock south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lack the key.

<<20>>
```

</details>

### Step 85: `Harnessimp: load obj 3137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a steel key!

<<20>>
```

</details>

### Step 86: `Harnessimp: give steel Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a steel key to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a steel key.

<<20>>
```

</details>

### Step 87: `Walker: unlock south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker unlocks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 88: `Walker: open south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 89: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves south.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
The Jail
  You are in a dark and humid jail.  The dark stone walls are hard and cold
to the touch.  A heavy steel door is to the north.

<<20>>
```

</details>

### Step 90: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 91: `Walker: close north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The door closes.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 92: `Walker: lock north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 93: `Walker: unlock north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

### Step 94: `Walker: open north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The door opens.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 95: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (13 lines).

<details><summary>output</summary>

```text
Captain's Office
  You are in the Office of the Captain of the Guard.  The Midgaard Coat of
Arms is hanging on the north wall and a heavy steel door is to the south.
     A safe is placed in a dark corner of the room.
     A desk is set against the western wall.
Harnessimp the Swordpupil is here.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
A cityguard stands here, looking very upset.
The captain of the guard is looking very upset.

<<20>>
```

</details>

### Step 96: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 97: `Harnessimp: rngstat`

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

### Step 98: `Harnessimp: rngseed 153003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `Harnessimp: goto 3110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Onlooka the Swordpupil is here.
Doorman the Master of Touch is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 100: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Cityguard Head Quarters
  You are inside a tidy office.  A big desk made from dark wood is standing
in the centre of the room.
Harnessimp the Swordpupil is here.
Onlooka the Swordpupil is here.
Doorman the Master of Touch is here.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 101: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 102: `Walker: close west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes the door.

<<20>>
```

</details>

### Step 103: `Walker: lock west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks the door.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks the door.

<<20>>
```

</details>

### Step 104: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 105: `Harnessimp: set char beggar level 36`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 106: `Doorman: pick west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
The beggar is standing too close to the lock.

<<20>>
```

</details>

### Step 107: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `Harnessimp: force beggar sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The beggar goes to sleep.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<20>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The beggar goes to sleep.

<<20>>
```

</details>

### Step 109: `Doorman: pick west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Doorman picks the door.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the door.

<<20>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the door.

<<20>>
```

</details>

### Step 110: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 111: `Harnessimp: purge beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<20>>
```

</details>

### Step 112: `Harnessimp: rngstat`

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

### Step 113: `Harnessimp: rngseed 153004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 114: `Harnessimp: transfer Walker 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (15 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Maps
  As you walk in, a sudden gust of wind enters the shop and sends several
scraps of paper fly around the room.  You blink as the dust you've stirred
up stings your eyes, and take a look around the shop.  This shop is cluttered
with old pieces of parchment, stacks of books, and odd scraps.  A desk with
slightly less clutter than the rest of the shop is in front of you.  A scroll
case full of scrolls is behind the desk.  A bookcase is to the right of you,
and to the left is a window overlooking the Common Square.  A small door,
half hidden by a stack of books, leads to a room in the back of the shop.
A green tree snake is sitting here on a pile of books.
Melancholy is here, digging through a pile of scrolls, papers, and maps.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 115: `Harnessimp: transfer Doorman 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Doorman disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<30>>
```

</details>

#### Doorman

Same on both (16 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Melancholy's Maps
  As you walk in, a sudden gust of wind enters the shop and sends several
scraps of paper fly around the room.  You blink as the dust you've stirred
up stings your eyes, and take a look around the shop.  This shop is cluttered
with old pieces of parchment, stacks of books, and odd scraps.  A desk with
slightly less clutter than the rest of the shop is in front of you.  A scroll
case full of scrolls is behind the desk.  A bookcase is to the right of you,
and to the left is a window overlooking the Common Square.  A small door,
half hidden by a stack of books, leads to a room in the back of the shop.
Walker the Knight Hero is here.
A green tree snake is sitting here on a pile of books.
Melancholy is here, digging through a pile of scrolls, papers, and maps.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 116: `Harnessimp: goto 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Melancholy's Maps
  As you walk in, a sudden gust of wind enters the shop and sends several
scraps of paper fly around the room.  You blink as the dust you've stirred
up stings your eyes, and take a look around the shop.  This shop is cluttered
with old pieces of parchment, stacks of books, and odd scraps.  A desk with
slightly less clutter than the rest of the shop is in front of you.  A scroll
case full of scrolls is behind the desk.  A bookcase is to the right of you,
and to the left is a window overlooking the Common Square.  A small door,
half hidden by a stack of books, leads to a room in the back of the shop.
Doorman the Master of Touch is here.
Walker the Knight Hero is here.
A green tree snake is sitting here on a pile of books.
Melancholy is here, digging through a pile of scrolls, papers, and maps.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 117: `Doorman: pick north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<27>>
```

</details>

### Step 118: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 119: `Walker: unlock north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lack the key.

<<30>>
```

</details>

### Step 120: `Harnessimp: set skill Harnessimp 'pick lock' 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 121: `Harnessimp: pick north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
*Click*

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp picks the door.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp picks the door.

<<27>>
```

</details>

### Step 122: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 123: `Walker: open north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker opens the door.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens the door.

<<27>>
```

</details>

### Step 124: `Harnessimp: transfer Onlooka 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Onlooka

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

### Step 125: `Harnessimp: goto 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Onlooka the Swordpupil is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 126: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
That room is private right now.

<<30>>
```

</details>

### Step 127: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 128: `Harnessimp: goto 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Melancholy's Maps
  As you walk in, a sudden gust of wind enters the shop and sends several
scraps of paper fly around the room.  You blink as the dust you've stirred
up stings your eyes, and take a look around the shop.  This shop is cluttered
with old pieces of parchment, stacks of books, and odd scraps.  A desk with
slightly less clutter than the rest of the shop is in front of you.  A scroll
case full of scrolls is behind the desk.  A bookcase is to the right of you,
and to the left is a window overlooking the Common Square.  A small door,
half hidden by a stack of books, leads to a room in the back of the shop.
Doorman the Master of Touch is here.
Walker the Knight Hero is here.
A green tree snake is sitting here on a pile of books.
Melancholy is here, digging through a pile of scrolls, papers, and maps.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 129: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker leaves north.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text
Melancholy's Room
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.
Onlooka the Swordpupil is here.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves north.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

### Step 130: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 131: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<20>>
```

</details>

#### Walker

Same on both (15 lines).

<details><summary>output</summary>

```text
Melancholy's Maps
  As you walk in, a sudden gust of wind enters the shop and sends several
scraps of paper fly around the room.  You blink as the dust you've stirred
up stings your eyes, and take a look around the shop.  This shop is cluttered
with old pieces of parchment, stacks of books, and odd scraps.  A desk with
slightly less clutter than the rest of the shop is in front of you.  A scroll
case full of scrolls is behind the desk.  A bookcase is to the right of you,
and to the left is a window overlooking the Common Square.  A small door,
half hidden by a stack of books, leads to a room in the back of the shop.
Harnessimp the Swordpupil is here.
Doorman the Master of Touch is here.
A green tree snake is sitting here on a pile of books.
Melancholy is here, digging through a pile of scrolls, papers, and maps.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived.

<<27>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker leaves south.

<<20>>
```

</details>

### Step 132: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 133: `Harnessimp: rngstat`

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

### Step 134: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 135: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 136: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 137: `Harnessimp: rngseed 153005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 138: `Harnessimp: set char Walker move 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 139: `Harnessimp: rngseed 153100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153100.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 141: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 142: `Harnessimp: transfer Walker 1212`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Realm of the Dead
  You are standing on an immense, grey stone floor that stretches as far as you
can see in all directions.  Rough winds plunging from the dark, starless sky
tear savagely at your fragile body.

<<30>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<27>>
```

</details>

### Step 143: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 144: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Realm of the Dead
  You are standing on an immense, grey stone floor that stretches as far as you
can see in all directions.  Rough winds plunging from the dark, starless sky
tear savagely at your fragile body.

<<562>>
```

</details>

### Step 145: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 146: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 147: `Harnessimp: transfer Walker 1213`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Asgard
  You stand on a huge expanse of glass.  Below you are clouds and the
pains of mortality.  As you stand in Asgard, home of the bravest of the
brave, you are frozen in awe of the power held within these walls.  A
huge mansion lies to the east beyond a set of magnificent golden doors.

<<562>>
```

</details>

### Step 148: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 149: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Head of the Rainbow Bridge
  Standing on the mortal end of the Rainbow Bridge, the bridge arches up
before you and seems to disappear into the clouds.  You wonder if it is
wise to venture upward into the realm of the gods.  But it seems so calm
and peaceful here that it would be a shame to leave...

<<562>>
```

</details>

### Step 150: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 151: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 152: `Harnessimp: transfer Walker 616`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Shed
  You are in the storage shed.  Bales of wheat, corn and hay are piled
against the wall, and some vegetables are in carts.  You see a small door
to the west.  The main exit is south.

<<562>>
```

</details>

### Step 153: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 154: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Fields
  You are in a corn field.  You can't see far, since the corn stalks are
taller than you are.  You remember that the end of Impy Way is east of here,
and you think you see a building to the north.  The field continues south and
west.

<<562>>
```

</details>

### Step 155: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 156: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 157: `Harnessimp: transfer Walker 1652`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Chamber
  You are in a small carpeted chamber. The chamber is empty except for a single
chair facing a mirror on the wall.

<<562>>
```

</details>

### Step 158: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 159: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
On the Other Side
  You are outdoors on a catwalk between the turrets of the Eastern and Western
towers.  There is no opening into the western tower of any kind.  You have a
fabulous view of your surroundings, a murky city partially obscured by strange
smoke that creeps along the ground instead of rising. The city stretches as far
as the eye can see under the conditions.

<<562>>
```

</details>

### Step 160: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 161: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 162: `Harnessimp: transfer Walker 6540`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Dark path
  This path is very well worn, and there is an entrance to the mines to the
east, while the path continues to the north and west.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<562>>
```

</details>

### Step 163: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 164: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Top of mountain
  You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
     There is a long, black stick here.
A dwarven mining worker is here.

<<562>>
```

</details>

### Step 165: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 166: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 167: `Harnessimp: transfer Walker 9110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
An ominous storm cloud.
  You find yourself in a storm.  Lightning flashes and thunder
crashes, making you wish you were dry and warm.

<<562>>
```

</details>

### Step 168: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 169: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
High and perilous cliff
  You are on a high and rocky cliff.  To the west you see a huge
ominous storm cloud moving this way.  You might want to take cover
before the storm hits.  You think that there is a narrow trail
leading to the south.

<<562>>
```

</details>

### Step 170: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 171: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 172: `Harnessimp: transfer Walker 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (20 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Kate's Diner
  The smells of baking bread and simmering stew lead you dancing through
the doorway of the diner.  No greasy spoons to be seen here-- the
booth walls are covered in casual paisleys; the chairs are carved wood,
rescued from garage sales.  Most tables have chess or backgammon boards
carved and painted on their fingertip-smooth tops.  The refrain of some
musical or other from the 1930's blends with the dusty golden light and the
wonderful smells to put you completely at ease.  A huge picture window
looks out over the Midgaard River, and a doorway leads north onto the dock
and the South Bank river landing, while the main entrance to the south
returns you to Austral Square.
On most days you will find Kate here, testing a batch of stew or brewing
a special pot of cinnamon coffee, eerily just in time for your arrival
Pull up a chair, perhaps play a game, and take time out to talk.
     A neon-lit juke box sits in the corner of the bar.
Esme the waitress hums to herself and wonders what you'd like to order.

<<562>>
```

</details>

### Step 173: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 174: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 175: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 176: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 177: `Harnessimp: transfer Walker 8747`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A Sandstone Crypt
  This small crypt is lit by a hole in the wall to the south, through
which sand pours from the desert outside.  A hot wind blows in from the
desert, drying your skin instantly.  To the east and north the arched
hallway continues.
A mighty androsphinx tosses its lion-like mane.

<<562>>
```

</details>

### Step 178: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 179: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
A Massive Sand Dune
  You stand now on a massive sand dune on the southern side of
the pyramid.  At the foot of the sand dune to the north you see a
small hole where the stones of the pyramid have collapsed.  Not
far to the south is a massive roiling sandstorm; the wind from the
storm howls and bites at your face even here.

<<562>>
```

</details>

### Step 180: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 181: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 182: `Harnessimp: rngseed 153108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153108.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 183: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 184: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 185: `Harnessimp: transfer Walker 1215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Head of the Rainbow Bridge
  Standing on the mortal end of the Rainbow Bridge, the bridge arches up
before you and seems to disappear into the clouds.  You wonder if it is
wise to venture upward into the realm of the gods.  But it seems so calm
and peaceful here that it would be a shame to leave...

<<562>>
```

</details>

### Step 186: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 187: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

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

<<562>>
```

</details>

### Step 188: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 189: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 190: `Harnessimp: transfer Walker 1215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Head of the Rainbow Bridge
  Standing on the mortal end of the Rainbow Bridge, the bridge arches up
before you and seems to disappear into the clouds.  You wonder if it is
wise to venture upward into the realm of the gods.  But it seems so calm
and peaceful here that it would be a shame to leave...

<<562>>
```

</details>

### Step 191: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 192: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow Bridge
  You have reached the center of the Rainbow Bridge.  Clouds and mist swirl
around your feet.  The view from here is incredible.  It is little wonder
that the heavens were saved for the gods personal pleasures.

<<562>>
```

</details>

### Step 193: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 194: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 195: `Harnessimp: transfer Walker 611`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The End of Impy Way
  You are at the end of Impy and of the city part of Ofcol.  To the east is
a dirt road leading toward the farm animals.  West from here are fields.  Impy
Way continues north.
A citizen is here, smiling at you.

<<562>>
```

</details>

### Step 196: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 197: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Dirt Road
  You are on a dirt road.  To the east is a large building with a bad smell
emanating from it.  To the west is the end of Impy Way, and this road continues
south.

<<562>>
```

</details>

### Step 198: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 199: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 200: `Harnessimp: transfer Walker 1103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to the Shire
  You stand at the entrance to the Shire.  You see halflings, no more than
wee tall, every which way you look. Bywater Road leads east and west.
     A sign demands your attention.

<<562>>
```

</details>

### Step 201: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 202: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
A dimly lit path
  You tread through the deep, dark forest on a dimly lit path.  The forest
here seems less dense than to the south.  Northward you see the faint outline
of a village.

<<562>>
```

</details>

### Step 203: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 204: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 205: `Harnessimp: transfer Walker 1122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Bywater Road
  You stand on Bywater Road, the busiest street in all of Shiredom.  The road
continues to the east.  A small hill lies to the west while you can see a
watermill to the far south.  You catch a glimpse of the Brandywine River to
the north.

<<562>>
```

</details>

### Step 206: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 207: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text
Took Hill
  You stand on top of Took Hill, named after the legendary Bandobras Took.
You feel honored to be standing on a hill named after your hero.  From this
vantage point you can see all of shiredom.  You get the feeling that with
one stomp you could eliminate their great city.  You can see the outline of
Midgaard to the far east.  Sounds of joyful celebration are heard from the
fields west of here.  The Brandywine flows by lazily nearby.

<<562>>
```

</details>

### Step 208: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 209: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 210: `Harnessimp: transfer Walker 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Road Crossing
  You are in the middle of the road cross.  Roads lead in all directions.
A huge black iron chain as thick as a tree trunk is fastened into the ground
at the centre of the road cross.  Its other end leads directly upwards towards
the sky.
A road sign is here.
A cityguard stands here.

<<562>>
```

</details>

### Step 211: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 212: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
On the Huge Chain
  This place has quite a good view over Midgaard. Your possibilities of movement
seems to extend only to up and down. Unless you want to let go of the secure
and seemingly unmoveable chain, then those are the directions you should take
from here.

<<562>>
```

</details>

### Step 213: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 214: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 215: `Harnessimp: transfer Walker 3113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A path in the park
  You are in the park.  The paths lead north and west.  Westwards is the
park entrance and to the east you see a small pond.
A duck is here, quacking happily.

<<562>>
```

</details>

### Step 216: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 217: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
The Pond
  You are swimming around in the pond, feeling rather stupid.  You can get
back on the path from the eastern and western end of the pond.
A duckling is swimming around in the pond.
A swan is swimming around in the pond.

<<562>>
```

</details>

### Step 218: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 219: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 220: `Harnessimp: transfer Walker 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 221: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 222: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 223: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 224: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 225: `Harnessimp: rngseed 153116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153116.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 226: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 227: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 228: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
A cityguard stands here.

<<562>>
```

</details>

### Step 229: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 230: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 231: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 232: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 233: `Harnessimp: transfer Walker 3529`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Along the Eastern Road
  The tempatures are climbing as you near the Sands of Sorrow, a barren
wasteland blasted by arcane powers.  Ahead of you, the road is partially
buried by the creeping sands, and the air grows even hotter.

<<562>>
```

</details>

### Step 234: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 235: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Near the Sands of Sorrow
  The eastern road is losing ground to the creeping desert here.  You stagger
in the growing heat, and wonder if you have enough water.  The endless waste
of the Sands of Sorrows is south, and the road continues east and west.  The
sun paints illusions at the edge of your vision, one of them looks like a far
off city...

<<562>>
```

</details>

### Step 236: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 237: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 238: `Harnessimp: transfer Walker 612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Fields
  You are in a corn field.  You can't see far, since the corn stalks are
taller than you are.  You remember that the end of Impy Way is east of here,
and you think you see a building to the north.  The field continues south and
west.

<<562>>
```

</details>

### Step 239: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 240: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Shed
  You are in the storage shed.  Bales of wheat, corn and hay are piled
against the wall, and some vegetables are in carts.  You see a small door
to the west.  The main exit is south.

<<562>>
```

</details>

### Step 241: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 242: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 243: `Harnessimp: transfer Walker 612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Fields
  You are in a corn field.  You can't see far, since the corn stalks are
taller than you are.  You remember that the end of Impy Way is east of here,
and you think you see a building to the north.  The field continues south and
west.

<<562>>
```

</details>

### Step 244: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 245: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
The End of Impy Way
  You are at the end of Impy and of the city part of Ofcol.  To the east is
a dirt road leading toward the farm animals.  West from here are fields.  Impy
Way continues north.
A citizen is here, smiling at you.

<<562>>
```

</details>

### Step 246: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 247: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 248: `Harnessimp: transfer Walker 612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Fields
  You are in a corn field.  You can't see far, since the corn stalks are
taller than you are.  You remember that the end of Impy Way is east of here,
and you think you see a building to the north.  The field continues south and
west.

<<562>>
```

</details>

### Step 249: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 250: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Fields
  You are among fruit trees in a field.  You see many apple and orange
trees.  You can make out the corn fields north and some vegetable patches west.
The sight of the fruit makes your mouth water.

<<562>>
```

</details>

### Step 251: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 252: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 253: `Harnessimp: transfer Walker 312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The path intersection
  You are standing on an intersection between 3 paths.
To the west you can follow a long, narrow path through the foothills.
To the north a wide path leads to the Village of Ofcol and an
ancient path leads towards the south.

<<562>>
```

</details>

### Step 254: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 255: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The ancient path
  You are moving on an ancient path. The path is slightly covered with
leaves and twitches.
To the north you can see the T-crossing and the path continues south.

<<562>>
```

</details>

### Step 256: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 257: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 258: `Harnessimp: transfer Walker 1128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A grassy field
  You stand in the center of a grassy field.  A great birthday party appears
to be taking place.  Great tables of food are spread out and a young halfling
beauty offers you welcome.  You are enticed by her generosity and suggestive
winks.
An Elven Wizard is here, creating fireworks for the festivities.
A halfling beauty stares dreamily into your eyes.

<<562>>
```

</details>

### Step 259: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 260: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text
Took Hill
  You stand on top of Took Hill, named after the legendary Bandobras Took.
You feel honored to be standing on a hill named after your hero.  From this
vantage point you can see all of shiredom.  You get the feeling that with
one stomp you could eliminate their great city.  You can see the outline of
Midgaard to the far east.  Sounds of joyful celebration are heard from the
fields west of here.  The Brandywine flows by lazily nearby.

<<562>>
```

</details>

### Step 261: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 262: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 263: `Harnessimp: transfer Walker 6500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Path to Dwarven Village
  All around you are the mountains of the southern range, home of dwarves and
giants.  You can climb back down the mountains to the west and leave these
realms, or seek riches in the northern mineshafts.  A dirt road leads south,
towards a small building.  You can hear crying and shrieking coming from it.

<<562>>
```

</details>

### Step 264: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 265: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
The mountains of the dwarven kingdom
  You are standing at the foot of the mountains of the dwarven kingdom, where
dwarves and giants toil endlessly to pry gems and mithril from the mother
earth.  Here lies the palace of the dwarven queen, and untold riches.
But beware, for the mines are said to be haunted by demon and spirit alike.
The dwarven kingdom lies to the east.

<<562>>
```

</details>

### Step 266: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 267: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 268: `Harnessimp: rngseed 153124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153124.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 269: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<27>>
```

</details>

### Step 270: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 271: `Harnessimp: transfer Walker 1517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Path by a Stream
  You are on a small path leading north and west, that is surrounded on the
other two sides by a small stream.  The water looks mighty cold.

<<562>>
```

</details>

### Step 272: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 273: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 274: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 275: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 276: `Harnessimp: transfer Walker 5056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A nomad camp
  This small group of desert nomads has stopped for the day to rest
and refresh themselves beside this beautiful oasis. Three tents and some
camels make up the party. From within two of the tents you hear muffled
voices, obviously surprised at your visit.

<<562>>
```

</details>

### Step 277: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 278: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<562>>
```

</details>

### Step 279: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 280: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 281: `Harnessimp: transfer Walker 1651`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Other Side
  You are outdoors on a catwalk between the turrets of the Eastern and Western
towers.  There is no opening into the western tower of any kind.  You have a
fabulous view of your surroundings, a murky city partially obscured by strange
smoke that creeps along the ground instead of rising. The city stretches as far
as the eye can see under the conditions.

<<562>>
```

</details>

### Step 282: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 283: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
The Chamber
  You are in a small carpeted chamber. The chamber is empty except for a single
chair facing a mirror on the wall.

<<562>>
```

</details>

### Step 284: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 285: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 286: `Harnessimp: transfer Walker 1102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A dimly lit path
  You tread through the deep, dark forest on a dimly lit path.  The forest
here seems less dense than to the south.  Northward you see the faint outline
of a village.

<<562>>
```

</details>

### Step 287: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 288: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Shire
  You stand at the entrance to the Shire.  You see halflings, no more than
wee tall, every which way you look. Bywater Road leads east and west.
     A sign demands your attention.

<<562>>
```

</details>

### Step 289: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 290: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 291: `Harnessimp: transfer Walker 1100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A dimly lit path
  You tread through the deep, dark forest on a dimly lit path.  Up ahead you
can hear the faint sounds of a village.

<<562>>
```

</details>

### Step 292: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 293: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The edge of the forest
  You are standing at the eastern edge of a big forest.  To the east is the West
Gate of Midgaard and to the west is a narrow trail, leading in through the
forest.  A dimly lit path leads north.

<<562>>
```

</details>

### Step 294: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 295: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 296: `Harnessimp: transfer Walker 1100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A dimly lit path
  You tread through the deep, dark forest on a dimly lit path.  Up ahead you
can hear the faint sounds of a village.

<<562>>
```

</details>

### Step 297: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 298: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
A dimly lit path
  You tread through the deep, dark forest on a dimly lit path.  Up ahead you
can hear the faint sounds of a village.

<<562>>
```

</details>

### Step 299: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 300: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 301: `Harnessimp: transfer Walker 9217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Floor of the Canyon
  Various elemental forms wander the floor of the canyon.  Some seem to be
going about their business, while others seem to have no business at
all.  In general, it is calm, yet there is always an incessant buzz of
things going on about. The canyon floor extends east and south.  You can
climb a rise in the canyon floor to the north.
A tiny elemental form wanders about.

<<562>>
```

</details>

### Step 302: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 303: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Mesa West
  An electric path starts to the west.  The mesa continues to the east.
Or you can climb down to the canyon floor to the south.
A sub-atomic particle is too small for you to see.
The illusionist seeks the aid of the elemental forces.

<<562>>
```

</details>

### Step 304: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 305: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 306: `Harnessimp: transfer Walker 9207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Elemental Canyon
  You are awed by the sounds and sights of great powers at works here.
Elemental servants bustle back and forth doing the biddings of the elemental
rulers.  You see a sort of cross roads to the north, and you can climb up to
the overlook here.
A small, rather non-descript elemental.

<<562>>
```

</details>

### Step 307: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 308: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Overlook
  You see various elemental servants wandering around the canyon.  The noise of
humming coming from the canyon gets louder.  The path makes a steep descent
into the canyon here.

<<562>>
```

</details>

### Step 309: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 310: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 311: `Harnessimp: rngseed 153132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153132.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 312: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 313: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 314: `Harnessimp: transfer Walker 9228`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
By the River
  The water in the river seems to bubble and froth with magic.  Though it
splashes playfully on you, it does not seem wet.  The path leads north closer
to the water. To the west you see a T-intersection.
A small blob of acid aimlessly eats away at the stone.

<<562>>
```

</details>

### Step 315: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 316: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
In the River
  To continue you had to walk right in the river.  Though you walk along in
water up to your knees, you do not seem to get wet.  A bay stretches out to
the north and the river goes south.
A small blob of acid aimlessly eats away at the stone.

<<562>>
```

</details>

### Step 317: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 318: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 319: `Harnessimp: transfer Walker 6503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Top of mountain
  You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
     There is a long, black stick here.
A dwarven mining worker is here.

<<562>>
```

</details>

### Step 320: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 321: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Dark path
  This path is very well worn, and there is an entrance to the mines to the
east, while the path continues to the north and west.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<562>>
```

</details>

### Step 322: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 323: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 324: `Harnessimp: transfer Walker 1126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Took Hill
  You stand on top of Took Hill, named after the legendary Bandobras Took.
You feel honored to be standing on a hill named after your hero.  From this
vantage point you can see all of shiredom.  You get the feeling that with
one stomp you could eliminate their great city.  You can see the outline of
Midgaard to the far east.  Sounds of joyful celebration are heard from the
fields west of here.  The Brandywine flows by lazily nearby.

<<562>>
```

</details>

### Step 325: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 326: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Bywater Road
  You stand on Bywater Road, the busiest street in all of Shiredom.  The road
continues to the east.  A small hill lies to the west while you can see a
watermill to the far south.  You catch a glimpse of the Brandywine River to
the north.

<<562>>
```

</details>

### Step 327: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 328: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 329: `Harnessimp: transfer Walker 1126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Took Hill
  You stand on top of Took Hill, named after the legendary Bandobras Took.
You feel honored to be standing on a hill named after your hero.  From this
vantage point you can see all of shiredom.  You get the feeling that with
one stomp you could eliminate their great city.  You can see the outline of
Midgaard to the far east.  Sounds of joyful celebration are heard from the
fields west of here.  The Brandywine flows by lazily nearby.

<<562>>
```

</details>

### Step 330: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 331: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text
A grassy field
  You stand in the center of a grassy field.  A great birthday party appears
to be taking place.  Great tables of food are spread out and a young halfling
beauty offers you welcome.  You are enticed by her generosity and suggestive
winks.
An Elven Wizard is here, creating fireworks for the festivities.
A halfling beauty stares dreamily into your eyes.

<<562>>
```

</details>

### Step 332: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 333: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 334: `Harnessimp: transfer Walker 9248`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Electric Playground
  Though there is a seemingly carefree atmosphere here, you sense that
something much more important takes place near by.  There is an electric
path heading away south.  The playground extends north and west.
A sub-atomic particle is too small for you to see.
A small spark of electricity fizzles here.

<<562>>
```

</details>

### Step 335: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 336: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text
Electric Pathway
  The pathway glows and hums because of the electricity pulsing through it.
It seems almost soothing to your weary feet.  To the north there is a
sunken-in area.  A path leads east also.
A small blob of acid aimlessly eats away at the stone.
A small spark of electricity fizzles here.
A medium-sized elemental.

<<562>>
```

</details>

### Step 337: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 338: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 339: `Harnessimp: transfer Walker 315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Gallow hill
  You walk in the grassy plains. On this little hill you can see
two gallows, with rotting human tissue hanging from the ropes.
There is a sign here.

<<562>>
```

</details>

### Step 340: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 341: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
Grassy plains
  You walk in some grassy plains. The wind is strong and rough. To the
north you can see the foothills and further on mountain peaks are visible.

<<562>>
```

</details>

### Step 342: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 343: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 344: `Harnessimp: transfer Walker 324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The steep foothills
  You are walking in the steep foothills. It is rather hard to move here.
To the north you can see the mountains towering over you.  Pine trees
grow here.
A cute rabbit is here.

<<562>>
```

</details>

### Step 345: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 346: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Mountain
  You are climbing a large mountain which towers over Ofcol.  The path
continues up the mountain, but part of it is gone.  There is no way to
continue by land.

<<562>>
```

</details>

### Step 347: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 348: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 195/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 349: `Harnessimp: transfer Walker 9251`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Lightning Causeway
  Up a set of stairs carved into the hill you see intermittent flashes of
lightning.  A continuous hum also comes form that direction.  To the west
is the electric playground.
A small spark of electricity fizzles here.
A small spark of electricity fizzles here.

<<562>>
```

</details>

### Step 350: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 351: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Lightning Chamber
  There is some sort of control panel here. Apparently the Lightning Ruler
observes and controls electric forces from here.  A set of steps carved into
the hill lead down to a causeway.
A small spark of electricity fizzles here.
(White Aura) The Ruler of the lightning elementals.

<<562>>
```

</details>

### Step 352: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 353: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 354: `Harnessimp: rngseed 153140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153140.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 355: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 356: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 357: `Harnessimp: transfer Walker 9111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
High and perilous cliff
  You are on a high and rocky cliff.  To the west you see a huge
ominous storm cloud moving this way.  You might want to take cover
before the storm hits.  You think that there is a narrow trail
leading to the south.
The screaming, filthy harpy claws madly at your face!

<<562>>
```

</details>

### Step 358: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 359: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
An ominous storm cloud.
  You find yourself in a storm.  Lightning flashes and thunder
crashes, making you wish you were dry and warm.

<<562>>
```

</details>

### Step 360: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 361: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 362: `Harnessimp: transfer Walker 7701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Rainbow
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you can barely make out the Temple
of Midgaard, which is now quite far away.

<<562>>
```

</details>

### Step 363: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 364: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Bottom of the Rainbow
  You are standing before a shimmering rainbow arching high up into the
sky.  You feel somehow separated from the natural world, even though the
temple spire is only a few meters below you.

<<562>>
```

</details>

### Step 365: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 366: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 367: `Harnessimp: transfer Walker 6562`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The mountains of the dwarven kingdom
  You are standing at the foot of the mountains of the dwarven kingdom, where
dwarves and giants toil endlessly to pry gems and mithril from the mother
earth.  Here lies the palace of the dwarven queen, and untold riches.
But beware, for the mines are said to be haunted by demon and spirit alike.
The dwarven kingdom lies to the east.

<<562>>
```

</details>

### Step 368: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 369: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Path to Dwarven Village
  All around you are the mountains of the southern range, home of dwarves and
giants.  You can climb back down the mountains to the west and leave these
realms, or seek riches in the northern mineshafts.  A dirt road leads south,
towards a small building.  You can hear crying and shrieking coming from it.

<<562>>
```

</details>

### Step 370: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 371: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 372: `Harnessimp: transfer Walker 9206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Overlook
  You see various elemental servants wandering around the canyon.  The noise of
humming coming from the canyon gets louder.  The path makes a steep descent
into the canyon here.

<<562>>
```

</details>

### Step 373: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 374: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Elemental Canyon
  You are awed by the sounds and sights of great powers at works here.
Elemental servants bustle back and forth doing the biddings of the elemental
rulers.  You see a sort of cross roads to the north, and you can climb up to
the overlook here.
A small, rather non-descript elemental.

<<562>>
```

</details>

### Step 375: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 376: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 377: `Harnessimp: transfer Walker 6502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Path, middle of mountain
  Standing on the middle of the mountain, you can easily see the turning
point to the south, and the top of the mountain is very near to the north.
A dwarven mining worker is here.

<<562>>
```

</details>

### Step 378: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 379: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Top of mountain
  You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
     There is a long, black stick here.
A dwarven mining worker is here.

<<562>>
```

</details>

### Step 380: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 381: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 195/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 382: `Harnessimp: transfer Walker 7701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Rainbow
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you can barely make out the Temple
of Midgaard, which is now quite far away.

<<562>>
```

</details>

### Step 383: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 384: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you see the City of Midgaard and the
land surrounding it.  It seems to be miles below you.

<<562>>
```

</details>

### Step 385: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 386: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 194/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 387: `Harnessimp: transfer Walker 901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Mountain
  You are climbing a large mountain which towers over Ofcol.  The path
continues up the mountain, but part of it is gone.  There is no way to
continue by land.

<<562>>
```

</details>

### Step 388: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 389: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 390: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 391: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 392: `Harnessimp: transfer Walker 5062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Strange Glowing Sand
  A vast desert stretches for miles, the sand constantly shifting around
you.  But this patch of desert looks different...the sand glows.  You see a
futuristic city to the south.

<<562>>
```

</details>

### Step 393: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 394: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<562>>
```

</details>

### Step 395: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 396: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 194/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 397: `Harnessimp: rngseed 153148`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153148.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 398: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 399: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 400: `Harnessimp: transfer Walker 3114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Pond
  You are swimming around in the pond, feeling rather stupid.  You can get
back on the path from the eastern and western end of the pond.
A duck is here, quacking happily.
A duckling is swimming around in the pond.
A swan is swimming around in the pond.

<<562>>
```

</details>

### Step 401: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 402: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
A path in the park
  You are in the park.  The paths lead north and east.  Eastwards is the
park entrance and to the west you see a small pond.

<<562>>
```

</details>

### Step 403: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 404: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 405: `Harnessimp: transfer Walker 9229`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
In the River
  To continue you had to walk right in the river.  Though you walk along in
water up to your knees, you do not seem to get wet.  A bay stretches out to
the north and the river goes south.
A small blob of acid aimlessly eats away at the stone.

<<562>>
```

</details>

### Step 406: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 407: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
By the River
  The water in the river seems to bubble and froth with magic.  Though it
splashes playfully on you, it does not seem wet.  The path leads north closer
to the water. To the west you see a T-intersection.
A small blob of acid aimlessly eats away at the stone.

<<562>>
```

</details>

### Step 408: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 409: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 410: `Harnessimp: transfer Walker 9252`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Lightning Chamber
  There is some sort of control panel here. Apparently the Lightning Ruler
observes and controls electric forces from here.  A set of steps carved into
the hill lead down to a causeway.
A small spark of electricity fizzles here.
A small spark of electricity fizzles here.
(White Aura) The Ruler of the lightning elementals.

<<562>>
```

</details>

### Step 411: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 412: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Lightning Causeway
  Up a set of stairs carved into the hill you see intermittent flashes of
lightning.  A continuous hum also comes form that direction.  To the west
is the electric playground.
A small spark of electricity fizzles here.

<<562>>
```

</details>

### Step 413: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 414: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 415: `Harnessimp: transfer Walker 9229`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
In the River
  To continue you had to walk right in the river.  Though you walk along in
water up to your knees, you do not seem to get wet.  A bay stretches out to
the north and the river goes south.
A small blob of acid aimlessly eats away at the stone.

<<562>>
```

</details>

### Step 416: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 417: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
Elemental Bay
  The water is crystal clear here and you can see the bottom of the bay 30 feet
below you.  Then you realize you are walking on the water itself.  Truly
magical water indeed.  Though you splash through the bay you do not get wet.
A small puddle of water elemental.
An alchemist wanders by in search of magical herbs.

<<562>>
```

</details>

### Step 418: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 419: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 420: `Harnessimp: transfer Walker 3203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 421: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 422: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 423: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 424: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 425: `Harnessimp: transfer Walker 3203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 426: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 427: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 428: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 429: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 430: `Harnessimp: transfer Walker 1520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Stream
  The stream is cold and frigid, yet it supports plenty of life beneath its
surface.  The current trickles west and there is a field to the south.

<<562>>
```

</details>

### Step 431: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 432: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 433: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 434: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 435: `Harnessimp: transfer Walker 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Under the Bridge
  The arch under the bridge is covered by seaweed for one foot above the
surface of the river.  The water gently flows through an opening in the lower
part of the city wall.

<<562>>
```

</details>

### Step 436: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 437: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 438: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 439: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 440: `Harnessimp: rngseed 153156`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153156.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 441: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 442: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 443: `Harnessimp: transfer Walker 3057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
In the air...
  WOW you can fly!  You are floating in the air above Temple Square of Midgaard.

<<562>>
```

</details>

### Step 444: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 445: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 446: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 447: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 448: `Harnessimp: transfer Walker 902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Mountain
  You are making your way up the mountain.  The rigorous climb has left you
tired, and you are ready to take a break.

<<562>>
```

</details>

### Step 449: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 450: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 451: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 452: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 453: `Harnessimp: transfer Walker 3057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
In the air...
  WOW you can fly!  You are floating in the air above Temple Square of Midgaard.

<<562>>
```

</details>

### Step 454: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 455: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 456: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 457: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 458: `Harnessimp: transfer Walker 8753`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A Massive Sand Dune
  You stand now on a massive sand dune on the southern side of
the pyramid.  At the foot of the sand dune to the north you see a
small hole where the stones of the pyramid have collapsed.  Not
far to the south is a massive roiling sandstorm; the wind from the
storm howls and bites at your face even here.

<<562>>
```

</details>

### Step 459: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 460: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text
A Sandstone Crypt
  This small crypt is lit by a hole in the wall to the south, through
which sand pours from the desert outside.  A hot wind blows in from the
desert, drying your skin instantly.  To the east and north the arched
hallway continues.
A mighty androsphinx tosses its lion-like mane.

<<562>>
```

</details>

### Step 461: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 462: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 463: `Harnessimp: transfer Walker 3530`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Near the Sands of Sorrow
  The eastern road is losing ground to the creeping desert here.  You stagger
in the growing heat, and wonder if you have enough water.  The endless waste
of the Sands of Sorrows is south, and the road continues east and west.  The
sun paints illusions at the edge of your vision, one of them looks like a far
off city...

<<562>>
```

</details>

### Step 464: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 465: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Along the Eastern Road
  The tempatures are climbing as you near the Sands of Sorrow, a barren
wasteland blasted by arcane powers.  Ahead of you, the road is partially
buried by the creeping sands, and the air grows even hotter.

<<562>>
```

</details>

### Step 466: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 467: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 468: `Harnessimp: transfer Walker 5025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<562>>
```

</details>

### Step 469: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 470: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
A nomad camp
  This small group of desert nomads has stopped for the day to rest
and refresh themselves beside this beautiful oasis. Three tents and some
camels make up the party. From within two of the tents you hear muffled
voices, obviously surprised at your visit.

<<562>>
```

</details>

### Step 471: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 472: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 196/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 473: `Harnessimp: transfer Walker 5029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<562>>
```

</details>

### Step 474: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 475: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
Strange Glowing Sand
  A vast desert stretches for miles, the sand constantly shifting around
you.  But this patch of desert looks different...the sand glows.  You see a
futuristic city to the south.

<<562>>
```

</details>

### Step 476: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 477: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 194/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 478: `Harnessimp: transfer Walker 5024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<562>>
```

</details>

### Step 479: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 480: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<562>>
```

</details>

### Step 481: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 482: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 194/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 483: `Harnessimp: rngseed 153164`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153164.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 484: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<34>>
```

</details>

### Step 485: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 486: `Harnessimp: transfer Walker 6123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A junction on the river bank in the deep, dark forest
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.

<<562>>
```

</details>

### Step 487: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 488: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 489: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 490: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 491: `Harnessimp: transfer Walker 9774`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Dark River
  The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.

<<562>>
```

</details>

### Step 492: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 493: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 494: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 495: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 496: `Harnessimp: transfer Walker 5014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Damp hallway
  The walls here are extremely damp, as well as the floor.
A duergar is here mining precious stones with his pick.

<<562>>
```

</details>

### Step 497: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 498: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground pool
  You are wading in a knee deep pool of lime-water.

<<562>>
```

</details>

### Step 499: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 500: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 195/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 501: `Harnessimp: transfer Walker 5015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Underground pool
  You are wading in a knee deep pool of lime-water.

<<562>>
```

</details>

### Step 502: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 503: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
Damp hallway
  The walls of the tunnel are extremely damp here. You hear the faint
sound of running water to the south.

<<562>>
```

</details>

### Step 504: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 505: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 195/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 506: `Harnessimp: transfer Walker 5006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A long narrow tunnel
  The tunnel rises sharply to the east.

<<562>>
```

</details>

### Step 507: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 508: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 509: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 510: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 511: `Harnessimp: transfer Walker 5002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A long tunnel
  The tunnel branches off north.

<<562>>
```

</details>

### Step 512: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 513: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 514: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 515: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 516: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1184, port 1184.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 517: `Harnessimp: rngseed 153012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 518: `Harnessimp: transfer Walker 1220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Rainbow Bridge
  You have reached the center of the Rainbow Bridge.  Clouds and mist swirl
around your feet.  The view from here is incredible.  It is little wonder
that the heavens were saved for the gods personal pleasures.

<<562>>
```

</details>

### Step 519: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 520: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
The End of the Rainbow Bridge
  You have reached the end of the Rainbow Bridge.  Asgard stretches out above
you.  Looking around, you search for the legendary guardian of Asgard.  The
clouds are far below you and a sense of beauty and peacefulness surrounds you.
Heimdall, guardian of Bifrost, stands guard over the Rainbow Bridge.

<<562>>
```

</details>

### Step 521: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 522: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td><td><pre>You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 522.1 (changed) allowed: STOCK-BUILD. Out-of-range sector: "the port treats a negative sector as SECT_INSIDE (move cost 1)". Stock move_char (act_move.c 168-169) reads movement_loss[-1] for immort.are 1221 and sewer.are 7426: -6 in this build. @@
-You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'
+You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'
```

### Step 523: `Harnessimp: transfer Walker 1221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The End of the Rainbow Bridge
  You have reached the end of the Rainbow Bridge.  Asgard stretches out above
you.  Looking around, you search for the legendary guardian of Asgard.  The
clouds are far below you and a sense of beauty and peacefulness surrounds you.
Heimdall, guardian of Bifrost, stands guard over the Rainbow Bridge.

<<562>>
```

</details>

### Step 524: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 525: `Walker: down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow Bridge
  You have reached the center of the Rainbow Bridge.  Clouds and mist swirl
around your feet.  The view from here is incredible.  It is little wonder
that the heavens were saved for the gods personal pleasures.

<<562>>
```

</details>

### Step 526: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 527: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td><td><pre>You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 527.1 (changed) allowed: STOCK-BUILD. Out-of-range sector: "the port treats a negative sector as SECT_INSIDE (move cost 1)". Stock move_char (act_move.c 168-169) reads movement_loss[-1] for immort.are 1221 and sewer.are 7426: -6 in this build. @@
-You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'
+You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'
```

### Step 528: `Harnessimp: transfer Walker 7427`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The L-shaped room
  You are standing in a L-shaped room. You can hear noises from the long
tunnel to the east. You can feel fear! A sign is hanging on the wall.

<<562>>
```

</details>

### Step 529: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 530: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
The crossing
  You are standing in a crossing of hallways. You can leave this place
in every direction, except up and down. In the dust you notice strange
footprints.

<<562>>
```

</details>

### Step 531: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 532: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td><td><pre>You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 532.1 (changed) allowed: STOCK-BUILD. Out-of-range sector: "the port treats a negative sector as SECT_INSIDE (move cost 1)". Stock move_char (act_move.c 168-169) reads movement_loss[-1] for immort.are 1221 and sewer.are 7426: -6 in this build. @@
-You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'
+You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'
```

### Step 533: `Harnessimp: transfer Walker 7426`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The crossing
  You are standing in a crossing of hallways. You can leave this place
in every direction, except up and down. In the dust you notice strange
footprints.

<<562>>
```

</details>

### Step 534: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 535: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
The L-shaped room
  You are standing in a L-shaped room. You can hear noises from the long
tunnel to the east. You can feel fear! A sign is hanging on the wall.

<<562>>
```

</details>

### Step 536: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 537: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td><td><pre>You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

&lt;&lt;562&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 537.1 (changed) allowed: STOCK-BUILD. Out-of-range sector: "the port treats a negative sector as SECT_INSIDE (move cost 1)". Stock move_char (act_move.c 168-169) reads movement_loss[-1] for immort.are 1221 and sewer.are 7426: -6 in this build. @@
-You say 'I have 562/562 hp 200/200 mana 202/200 mv 51000 xp.'
+You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'
```

### Step 538: `Harnessimp: rngstat`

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

### Step 539: `Harnessimp: rngseed 153013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 540: `Harnessimp: goto 2`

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

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<41>>
```

</details>

### Step 541: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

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

<<562>>
```

</details>

### Step 542: `Harnessimp: load obj 3051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a canoe!

<<562>>
```

</details>

### Step 543: `Harnessimp: give canoe Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a canoe to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a canoe.

<<562>>
```

</details>

### Step 544: `Harnessimp: transfer Walker 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (20 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Kate's Diner
  The smells of baking bread and simmering stew lead you dancing through
the doorway of the diner.  No greasy spoons to be seen here-- the
booth walls are covered in casual paisleys; the chairs are carved wood,
rescued from garage sales.  Most tables have chess or backgammon boards
carved and painted on their fingertip-smooth tops.  The refrain of some
musical or other from the 1930's blends with the dusty golden light and the
wonderful smells to put you completely at ease.  A huge picture window
looks out over the Midgaard River, and a doorway leads north onto the dock
and the South Bank river landing, while the main entrance to the south
returns you to Austral Square.
On most days you will find Kate here, testing a batch of stew or brewing
a special pot of cinnamon coffee, eerily just in time for your arrival
Pull up a chair, perhaps play a game, and take time out to talk.
     A neon-lit juke box sits in the corner of the bar.
Esme the waitress hums to herself and wonders what you'd like to order.

<<562>>
```

</details>

### Step 545: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 546: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 547: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 548: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 549: `Harnessimp: transfer Walker 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 550: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 551: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 552: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 553: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 554: `Harnessimp: transfer Walker 1517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Path by a Stream
  You are on a small path leading north and west, that is surrounded on the
other two sides by a small stream.  The water looks mighty cold.

<<562>>
```

</details>

### Step 555: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 556: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Stream
  The stream is cold and frigid, yet it supports plenty of life beneath its
surface.  The current trickles west and there is a field to the south.

<<562>>
```

</details>

### Step 557: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 558: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 559: `Harnessimp: transfer Walker 6123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A junction on the river bank in the deep, dark forest
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.

<<562>>
```

</details>

### Step 560: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 561: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Dark River
  The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.

<<562>>
```

</details>

### Step 562: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 563: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 564: `Harnessimp: transfer Walker 5006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A long narrow tunnel
  The tunnel rises sharply to the east.

<<562>>
```

</details>

### Step 565: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 566: `Walker: west`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
An underground lake
  You are floating on a jet-black underground lake fed by dripping
water and lime from above. The tunnel continues to the east and the river
leads back west. To the north is a roughly-hewn hallway. There is also
a tunnel south.

<<562>>
```

</details>

### Step 567: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 568: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 569: `Harnessimp: transfer Walker 3203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 570: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 571: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (18 lines).

<details><summary>output</summary>

```text
Kate's Diner
  The smells of baking bread and simmering stew lead you dancing through
the doorway of the diner.  No greasy spoons to be seen here-- the
booth walls are covered in casual paisleys; the chairs are carved wood,
rescued from garage sales.  Most tables have chess or backgammon boards
carved and painted on their fingertip-smooth tops.  The refrain of some
musical or other from the 1930's blends with the dusty golden light and the
wonderful smells to put you completely at ease.  A huge picture window
looks out over the Midgaard River, and a doorway leads north onto the dock
and the South Bank river landing, while the main entrance to the south
returns you to Austral Square.
On most days you will find Kate here, testing a batch of stew or brewing
a special pot of cinnamon coffee, eerily just in time for your arrival
Pull up a chair, perhaps play a game, and take time out to talk.
     A neon-lit juke box sits in the corner of the bar.
Esme the waitress hums to herself and wonders what you'd like to order.

<<562>>
```

</details>

### Step 572: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 573: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 574: `Harnessimp: transfer Walker 3203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 575: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 576: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 577: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 578: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 579: `Harnessimp: transfer Walker 1520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Stream
  The stream is cold and frigid, yet it supports plenty of life beneath its
surface.  The current trickles west and there is a field to the south.

<<562>>
```

</details>

### Step 580: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 581: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
Path by a Stream
  You are on a small path leading north and west, that is surrounded on the
other two sides by a small stream.  The water looks mighty cold.

<<562>>
```

</details>

### Step 582: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 583: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 584: `Harnessimp: transfer Walker 9774`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
On the Dark River
  The river continues east and west meandering through the woods. You
hear the sounds of chopping wood far off in the distance.

<<562>>
```

</details>

### Step 585: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 586: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
A junction on the river bank in the deep, dark forest
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.

<<562>>
```

</details>

### Step 587: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 588: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 589: `Harnessimp: transfer Walker 5002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
A long tunnel
  The tunnel branches off north.

<<562>>
```

</details>

### Step 590: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 591: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
Cave-in
  You stand at the edge of a large pile of rubble created from the last
rockslide.

<<562>>
```

</details>

### Step 592: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 593: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 594: `Harnessimp: transfer Walker 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Under the Bridge
  The arch under the bridge is covered by seaweed for one foot above the
surface of the river.  The water gently flows through an opening in the lower
part of the city wall.

<<562>>
```

</details>

### Step 595: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 596: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the River
  North of here you see the miserable buildings of the poor alley.  The
river flows west towards the bridge.  The riverbanks are too steep to climb.

<<562>>
```

</details>

### Step 597: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 598: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 599: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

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

<<562>>
```

</details>

### Step 600: `Walker: drop canoe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker drops a canoe.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a canoe.

<<562>>
```

</details>

### Step 601: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<562>>
```

</details>

### Step 602: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3580, port 3580.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 603: `Harnessimp: rngseed 153006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 604: `Harnessimp: transfer Walker 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 605: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 606: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 607: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 608: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 609: `Harnessimp: goto 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
Walker the Knight Hero is here.
A retired captain stands here, selling boats.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 610: `Harnessimp: load obj 3051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a canoe!

<<562>>
```

</details>

### Step 611: `Harnessimp: give canoe Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a canoe to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a canoe.

<<562>>
```

</details>

### Step 612: `Harnessimp: transfer Walker 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
Harnessimp the Swordpupil is here.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 613: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 614: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker leaves south.

<<20>>
```

</details>

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 615: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 616: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 617: `Harnessimp: goto 3203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 618: `Walker: drop canoe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker drops a canoe.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a canoe.

<<562>>
```

</details>

### Step 619: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You need a boat to go there.

<<562>>
```

</details>

### Step 620: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 621: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<562>>
```

</details>

### Step 622: `Harnessimp: set char Walker move 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 623: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
A cityguard stands here.

<<562>>
```

</details>

### Step 624: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 625: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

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

<<562>>
```

</details>

### Step 626: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 627: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 0/1 mv 51000 xp.'

<<562>>
```

</details>

### Step 628: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
A cityguard stands here.

<<562>>
```

</details>

### Step 629: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 630: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are too exhausted.

<<562>>
```

</details>

### Step 631: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 632: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 1/1 mv 51000 xp.'

<<562>>
```

</details>

### Step 633: `Harnessimp: set char Walker move 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 634: `Harnessimp: transfer Walker 3017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to Mage's Guild
  The entrance hall is a small, poor lighted room.
A cityguard stands here.

<<562>>
```

</details>

### Step 635: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 636: `Walker: rest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You rest.

<<562>>
```

</details>

### Step 637: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Nah... You feel too relaxed...

<<562>>
```

</details>

### Step 638: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 639: `Walker: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<562>>
```

</details>

### Step 640: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
In your dreams, or what?

<<562>>
```

</details>

### Step 641: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 642: `Walker: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Entrance to Mage's Guild
  The entrance hall is a small, poor lighted room.
A cityguard stands here.

<<562>>
```

</details>

### Step 643: `Walker: stand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are already standing.

<<562>>
```

</details>

### Step 644: `Walker: east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, you cannot go that way.

<<562>>
```

</details>

### Step 645: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 646: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You aren't allowed in there.

<<562>>
```

</details>

### Step 647: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 648: `Walker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
Main Street
  You are at the end of the main street of Midgaard.  South of here is the
entrance to the Guild of Magic Users.  The street continues east towards the
market square.  The magic shop is to the north and to the west is the city
gate.

<<562>>
```

</details>

### Step 649: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 650: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 651: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2094, port 2094.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 652: `Harnessimp: rngseed 153007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 653: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
A cityguard stands here.

<<562>>
```

</details>

### Step 654: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 655: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't fly.

<<562>>
```

</details>

### Step 656: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 657: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 658: `Harnessimp: goto 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Walker the Knight Hero is here.
A cityguard stands here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 659: `Harnessimp: load obj 3091`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of flying!

<<562>>
```

</details>

### Step 660: `Harnessimp: give potion Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of flying to Walker.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of flying.

<<562>>
```

</details>

### Step 661: `Walker: quaff potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker quaffs a potion of flying.
Walker's feet rise off the ground.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text
You quaff a potion of flying.
Your feet rise off the ground.

<<562>>
```

</details>

### Step 662: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Walker arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Harnessimp the Swordpupil is here.
A cityguard stands here.

<<562>>
```

</details>

### Step 663: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 664: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker leaves up.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text
In the air...
  WOW you can fly!  You are floating in the air above Temple Square of Midgaard.

<<562>>
```

</details>

### Step 665: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 666: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 197/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 667: `Harnessimp: transfer Walker 3057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
In the air...
  WOW you can fly!  You are floating in the air above Temple Square of Midgaard.

<<562>>
```

</details>

### Step 668: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 669: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ...
  You are flying!
Currently you are about 40 meters above the Temple Square.
It seems like you can see forever!

<<562>>
```

</details>

### Step 670: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 671: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 195/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 672: `Harnessimp: transfer Walker 3049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Levee
  You are at the levee.  South of here you see the river gently flowing west.
The river bank is very low making it possible to enter the river.  Directly
across the river you can see a small boat landing built off of Kate's Diner.
A retired captain stands here, selling boats.

<<562>>
```

</details>

### Step 673: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 674: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (5 lines).

<details><summary>output</summary>

```text
On the River
  The levee is directly north of here, and a small boat landing for Kate's
Diner is to the south.  The river flows in an east west direction.

<<562>>
```

</details>

### Step 675: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 676: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 200/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 677: `Harnessimp: transfer Walker 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Road Crossing
  You are in the middle of the road cross.  Roads lead in all directions.
A huge black iron chain as thick as a tree trunk is fastened into the ground
at the centre of the road cross.  Its other end leads directly upwards towards
the sky.
A road sign is here.
A cityguard stands here.

<<562>>
```

</details>

### Step 678: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 679: `Walker: up`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (7 lines).

<details><summary>output</summary>

```text
On the Huge Chain
  This place has quite a good view over Midgaard. Your possibilities of movement
seems to extend only to up and down. Unless you want to let go of the secure
and seemingly unmoveable chain, then those are the directions you should take
from here.

<<562>>
```

</details>

### Step 680: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 681: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 198/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 682: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1417, port 1417.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 683: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 684: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<41>>
```

</details>

### Step 685: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 686: `Harnessimp: rngseed 153008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 687: `Harnessimp: set char Walker move 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 688: `Harnessimp: transfer Walker 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Road Crossing
  You are in the middle of the road cross.  Roads lead in all directions.
A huge black iron chain as thick as a tree trunk is fastened into the ground
at the centre of the road cross.  Its other end leads directly upwards towards
the sky.
A road sign is here.
A cityguard stands here.

<<562>>
```

</details>

### Step 689: `Harnessimp: restore Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has restored you.

<<562>>
```

</details>

### Step 690: `Walker: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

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

<<562>>
```

</details>

### Step 691: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 692: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 100/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 693: `Harnessimp: transfer Walker 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Road Crossing
  You are in the middle of the road cross.  Roads lead in all directions.
A huge black iron chain as thick as a tree trunk is fastened into the ground
at the centre of the road cross.  Its other end leads directly upwards towards
the sky.
A road sign is here.
A cityguard stands here.

<<562>>
```

</details>

### Step 694: `Walker: /`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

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

<<562>>
```

</details>

### Step 695: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 696: `Walker: report`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'I have 562/562 hp 200/200 mana 50/200 mv 51000 xp.'

<<562>>
```

</details>

### Step 697: `Walker: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 698: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 699: `Harnessimp: transfer Walker 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to the Lower Chambers
  You can tell that this area wasn't a part of the original construction.
The walls have been hewn by a mighty force look as though they were CLAWED.
The passage slopes upward here and also continues to the north.

<<562>>
```

</details>

### Step 700: `Walker: recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Mota has forsaken you.

<<562>>
```

</details>

### Step 701: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 702: `Harnessimp: goto 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Lower Chambers
  You can tell that this area wasn't a part of the original construction.
The walls have been hewn by a mighty force look as though they were CLAWED.
The passage slopes upward here and also continues to the north.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 703: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<562>>
```

</details>

### Step 704: `Harnessimp: force beggar recall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 705: `Harnessimp: purge beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the beggar.

<<562>>
```

</details>

### Step 706: `Harnessimp: transfer Walker 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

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
Hassan is here, waiting to dispense some justice.

<<562>>
```

</details>

### Step 707: `Harnessimp: rngstat`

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

### Step 708: `Walker: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 709: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<41>>
```

</details>

### Step 710: `Onlooka: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Onlooka

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 711: `Harnessimp: rngseed 153009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 712: `Harnessimp: set char Walker move 200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 713: `Harnessimp: transfer Walker 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (14 lines).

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
Hassan is here, waiting to dispense some justice.

<<562>>
```

</details>

### Step 714: `Harnessimp: transfer Doorman 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<562>>
```

</details>

#### Doorman

Same on both (15 lines).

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
Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<41>>
```

</details>

### Step 715: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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
Doorman the Master of Touch is here.
Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<41>>
```

</details>

### Step 716: `Doorman: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman now follows you.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<41>>
```

</details>

### Step 717: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<41>>
```

</details>

### Step 718: `Harnessimp: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<48>>
```

</details>

#### Onlooka

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

### Step 719: `Walker: enter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Nope, can't do it.

<<562>>
```

</details>

### Step 720: `Walker: enter nothing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't see that here.

<<562>>
```

</details>

### Step 721: `Walker: enter bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't seem to find a way in.

<<562>>
```

</details>

### Step 722: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<48>>
```

</details>

### Step 723: `Harnessimp: set obj gate v0 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 724: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 725: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 726: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 727: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 728: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Doorman steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Doorman has arrived through a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<48>>
```

</details>

### Step 729: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 730: `Walker: south`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker has arrived.
Doorman has arrived.

<<20>>
```

</details>

#### Walker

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
     A shimmering black gate rises from the ground, leading to parts unknown.
     A small bag.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.
Doorman has arrived.

<<562>>
```

</details>

#### Doorman

Same on both (19 lines).

<details><summary>output</summary>

```text

Walker leaves south.
You follow Walker.
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
     A shimmering black gate rises from the ground, leading to parts unknown.
     A small bag.
Walker the Knight Hero is here.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<48>>
```

</details>

### Step 731: `Walker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Walker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<562>>
```

</details>

### Step 732: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 733: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
A shimmering gate fades out of existence.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
A shimmering gate fades out of existence.

<<562>>
```

</details>

#### Doorman

Same on both (5 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
A shimmering gate fades out of existence.

<<48>>
```

</details>

### Step 734: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 735: `Walker: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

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

<<562>>
```

</details>

### Step 736: `Doorman: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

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
     A small bag.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<48>>
```

</details>

### Step 737: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1502, port 1502.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 738: `Harnessimp: rngseed 153010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 739: `Doorman: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman stops following you.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<48>>
```

</details>

### Step 740: `Harnessimp: transfer Walker 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<562>>
```

</details>

### Step 741: `Harnessimp: transfer Doorman 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Doorman disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<562>>
```

</details>

#### Doorman

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Walker the Knight Hero is here.

<<48>>
```

</details>

### Step 742: `Harnessimp: goto 2`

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
Doorman the Master of Touch is here.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<48>>
```

</details>

### Step 743: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<48>>
```

</details>

### Step 744: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 745: `Harnessimp: set obj gate v1 3`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 746: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 747: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 748: `Harnessimp: set obj gate v4 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 749: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't seem to find a way in.

<<562>>
```

</details>

### Step 750: `Walker: open gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You open a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens a shimmering gate.

<<48>>
```

</details>

### Step 751: `Walker: open gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It's already open.

<<562>>
```

</details>

### Step 752: `Walker: close gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You close a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes a shimmering gate.

<<48>>
```

</details>

### Step 753: `Walker: lock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lock a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<48>>
```

</details>

### Step 754: `Walker: unlock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You unlock a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks a shimmering gate.

<<48>>
```

</details>

### Step 755: `Walker: lock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lock a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<48>>
```

</details>

### Step 756: `Doorman: pick gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the lock on a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Doorman picks the lock on a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on a shimmering gate.

<<48>>
```

</details>

### Step 757: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 758: `Doorman: pick gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the lock on a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman picks the lock on a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You pick the lock on a shimmering gate.

<<48>>
```

</details>

### Step 759: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 760: `Walker: open gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You open a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker opens a shimmering gate.

<<48>>
```

</details>

### Step 761: `Harnessimp: set obj gate v1 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 762: `Harnessimp: set obj gate v4 -1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 763: `Walker: close gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker closes a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You close a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes a shimmering gate.

<<48>>
```

</details>

### Step 764: `Walker: lock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be locked.

<<562>>
```

</details>

### Step 765: `Doorman: pick gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
It can't be unlocked.

<<48>>
```

</details>

### Step 766: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 767: `Harnessimp: set obj gate v1 33`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 768: `Harnessimp: set obj gate v4 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 769: `Walker: close gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker closes a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You close a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker closes a shimmering gate.

<<48>>
```

</details>

### Step 770: `Walker: lock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You lock a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker locks a shimmering gate.

<<48>>
```

</details>

### Step 771: `Doorman: pick gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You failed.

<<48>>
```

</details>

### Step 772: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 773: `Walker: unlock gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You unlock a shimmering gate.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker unlocks a shimmering gate.

<<48>>
```

</details>

### Step 774: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 775: `Walker: close gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<562>>
```

</details>

### Step 776: `Doorman: pick gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't do that.

<<48>>
```

</details>

### Step 777: `Doorman: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 778: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4547, port 4547.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 779: `Harnessimp: rngseed 153011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 153011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 780: `Harnessimp: transfer Walker 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Void
  You are floating in nothing.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<48>>
```

</details>

### Step 781: `Harnessimp: transfer Doorman 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Doorman disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<562>>
```

</details>

#### Doorman

Same on both (7 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Void
  You are floating in nothing.
Walker the Knight Hero is here.

<<48>>
```

</details>

### Step 782: `Harnessimp: goto 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Void
  You are floating in nothing.
Doorman the Master of Touch is here.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<48>>
```

</details>

### Step 783: `Doorman: follow Walker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman now follows you.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You now follow Walker.

<<48>>
```

</details>

### Step 784: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<48>>
```

</details>

### Step 785: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 786: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 787: `Harnessimp: set obj gate v2 1`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 788: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 789: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 790: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.
Doorman steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You enter a shimmering gate.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.
Doorman has arrived.

<<562>>
```

</details>

#### Doorman

Same on both (15 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You enter a shimmering gate.
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
Walker the Knight Hero is here.
(White Aura) A healer is here, selling spells.

<<48>>
```

</details>

### Step 791: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 792: `Harnessimp: transfer Walker 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (15 lines).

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
     A small bag.
Hassan is here, waiting to dispense some justice.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker disappears in a mushroom cloud.

<<48>>
```

</details>

### Step 793: `Harnessimp: transfer Doorman 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman arrives from a puff of smoke.

<<562>>
```

</details>

#### Doorman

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
     A small bag.
Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<48>>
```

</details>

### Step 794: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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
     A small bag.
Doorman the Master of Touch is here.
Walker the Knight Hero is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<48>>
```

</details>

### Step 795: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<48>>
```

</details>

### Step 796: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 797: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 798: `Harnessimp: set obj gate v2 4`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 799: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 800: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 801: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (12 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
By the Temple Altar
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A shimmering black gate rises from the ground, leading to parts unknown.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<562>>
```

</details>

#### Doorman

Same on both (6 lines).

<details><summary>output</summary>

```text

Walker steps into a shimmering gate.
You follow Walker.
You don't see that here.

<<48>>
```

</details>

### Step 802: `Doorman: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

Same on both (2 lines).

<details><summary>output</summary>

```text

<<48>>
```

</details>

### Step 803: `Doorman: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Doorman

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
     A small bag.
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<48>>
```

</details>

### Step 804: `Doorman: follow self`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Doorman stops following you.

<<562>>
```

</details>

#### Doorman

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop following Walker.

<<48>>
```

</details>

### Step 805: `Harnessimp: transfer Walker 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
A cityguard stands here.

<<562>>
```

</details>

### Step 806: `Harnessimp: goto 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Temple Square
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The entrance to the Clerics Guild is to the west, and the old
Grunting Boar Inn, is to the east.  Just south of here you see the market
square, the center of Midgaard.
     A small white fountain gushes forth here.
Walker the Knight Hero is here.
A cityguard stands here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<48>>
```

</details>

### Step 807: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

### Step 808: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 809: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 810: `Harnessimp: set obj gate v2 16`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 811: `Harnessimp: set obj gate v3 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 812: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 813: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (6 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
A hallway
  You are in a long hallway leading north and south. The walls emit a
faint magical glow which provides enough light to see by.

<<562>>
```

</details>

### Step 814: `Harnessimp: rngstat`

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

### Step 815: `Harnessimp: transfer Walker 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.

<<562>>
```

</details>

### Step 816: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 817: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

### Step 818: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 819: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 820: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 821: `Harnessimp: set obj gate v3 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 822: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 823: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
A shimmering gate doesn't seem to go anywhere.

<<562>>
```

</details>

### Step 824: `Harnessimp: transfer Walker 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Walker disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Walker

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Entrance to the Lower Chambers
  You can tell that this area wasn't a part of the original construction.
The walls have been hewn by a mighty force look as though they were CLAWED.
The passage slopes upward here and also continues to the north.

<<562>>
```

</details>

### Step 825: `Harnessimp: goto 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Lower Chambers
  You can tell that this area wasn't a part of the original construction.
The walls have been hewn by a mighty force look as though they were CLAWED.
The passage slopes upward here and also continues to the north.
Walker the Knight Hero is here.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

### Step 826: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<562>>
```

</details>

### Step 827: `Harnessimp: set obj gate v0 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 828: `Harnessimp: set obj gate v1 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 829: `Harnessimp: set obj gate v2 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 830: `Harnessimp: set obj gate v3 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 831: `Harnessimp: set obj gate v4 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 832: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Walker

Same on both (3 lines).

<details><summary>output</summary>

```text
Something prevents you from leaving...

<<562>>
```

</details>

### Step 833: `Harnessimp: set obj gate v2 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 834: `Walker: enter gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Walker steps into a shimmering gate.

<<20>>
```

</details>

#### Walker

Same on both (15 lines).

<details><summary>output</summary>

```text
You walk through a shimmering gate and find yourself somewhere else...
The Temple Of Mota
  You are in the southern end of the temple hall in the Temple of Mota.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing gods, giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   Equally large steps lead UP through a small door into the ENTRANCE to MUD
SCHOOL.  (type 'up' to go to MUD SCHOOL.)  A small plaque is on this wall.
     A small bag.
Doorman the Master of Touch is here.
Hassan is here, waiting to dispense some justice.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Walker has arrived through a shimmering gate.

<<48>>
```

</details>

### Step 835: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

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
     A small bag.
Walker the Knight Hero is here.
Doorman the Master of Touch is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

#### Walker

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<562>>
```

</details>

#### Doorman

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<48>>
```

</details>

### Step 836: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3115, port 3115.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 837: `final drain`

Passes: stock 60, port 60 (ran 60).
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |

### Notes

- 4 hunks allowed, STOCK-BUILD under the "Out-of-range sector" ruling: the `report` after each move into or out of a sector -1 room (immort.are 1221, sewer.are 7426). Stock move_char (act_move.c 168-169) reads movement_loss[-1], outside the array: -6 in this build (the top half of a jump-table entry before the array in .rodata), so Walker gains 2 points (202/200). The port charges the room as SECT_INSIDE (cost 1, 199/200; handler_ch.py `_sector_loss`, fixed in Task 15 fix round 1). tools/stock_c/README.md, "Build-dependent behavior".
- Every other move (70 sector pairs, the eleven water_noswim moves with a canoe, the boat, flying and exhausted cases), every door, pick, recall and portal branch matched stock, with every rngcheck equal (the random gate's get_random_room included).
