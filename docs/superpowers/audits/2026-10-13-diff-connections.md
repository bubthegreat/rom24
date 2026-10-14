# Differential run: `connections`

| | |
|---|---|
| Scenario | `connections` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git bca9257 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 22 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 9, 12, 14, 29, 30, 31, 32, 33, 34, 72, 78, 86, 108, 120, 123, 126, 400, 404 |
| Steps | 409, 8515 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngseed 1400 | 1 (prompt) / 1 (prompt) |  | same |
| 8 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 9 | login Sockmort | 13 / 13 |  | telnet |
| 10 | Sockmort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Sockmort: quit | 1 (closed) / 1 (closed) |  | same |
| 12 | login Sockplay | 13 / 13 |  | telnet |
| 13 | Sockplay: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | login Sockhide | 13 / 13 |  | telnet |
| 15 | Sockhide: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: transfer Sockhide | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: advance Sockhide 10 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: set skill Sockhide sneak 100 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: cast invis Sockhide | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 21 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 436 / 436 | same |
| 22 | Harnessimp: rngseed 140000 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Sockhide: sneak | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Sockhide: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Sockhide: affects | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Sockhide: quit | 1 (closed) / 1 (closed) |  | same |
| 27 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2 / 2 | same |
| 28 | Harnessimp: rngseed 1405 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | login Sockmort as AtName, up to /^By what name/ | 2 / 2 |  | telnet |
| 30 | login Sockmort as AtPassword, up to /^Password: *$/ | 3 / 3 |  | telnet |
| 31 | login Sockplay as AtBreak, up to /connect anyway/ | 4 / 4 |  | telnet |
| 32 | login Sockfresh as AtConfirm, up to /^Did I get that right/ | 3 / 3 |  | telnet |
| 33 | login Sockrace as AtRace, up to /What is your race/ | 6 / 6 |  | telnet |
| 34 | login Sockhide as AtHide, up to /^Password: *$/ | 3 / 3 |  | telnet |
| 35 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 36 | Harnessimp: sockets sockmort | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 37 | Harnessimp: sockets sockplay | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 38 | Harnessimp: sockets sockfresh | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 39 | Harnessimp: sockets nobody | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 176 / 176 | same |
| 41 | Harnessimp: cast 'detect invis' | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 43 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 44 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 45 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 271 / 271 | same |
| 46 | Harnessimp: cast 'detect hidden' | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 48 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 49 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 358 / 358 | same |
| 50 | Harnessimp: remove banner | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: at 3129 sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 52 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: at 3129 sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 54 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: wear banner | 1 (prompt) / 1 (prompt) |  | same |
| 56 | AtBreak: n | 2 / 2 |  | same |
| 57 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 58 | AtPassword: harnesspw | 2 / 2 |  | same |
| 59 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 60 | AtPassword:␠ | 2 / 2 |  | same |
| 61 | Harnessimp: sockets sockmort | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 62 | AtPassword: quit | 2 / 2 |  | same |
| 63 | AtName: drop | 2 / 2 |  | same |
| 64 | AtBreak: drop | 2 / 2 |  | same |
| 65 | AtConfirm: drop | 2 / 2 |  | same |
| 66 | AtRace: drop | 2 / 2 |  | same |
| 67 | AtHide: drop | 2 / 2 |  | same |
| 68 | Harnessimp: sockets | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 69 | Sockplay: quit | 1 (closed) / 1 (closed) |  | same |
| 70 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 541 / 541 | same |
| 71 | Harnessimp: rngseed 1401 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | login Atwatch | 13 / 13 |  | telnet |
| 73 | Atwatch: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: at 3700 look | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: at 3700 quit | 1 (closed) / 1 (closed) |  | same |
| 77 | Atwatch: look | 1 (prompt) / 1 (prompt) |  | same |
| 78 | login Harnessimp | 6 / 6 |  | telnet |
| 79 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Atwatch: look | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Atwatch: quit | 1 (closed) / 1 (closed) |  | same |
| 83 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 179 / 179 | same |
| 85 | Harnessimp: rngseed 1402 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | login Pagemort | 13 / 13 |  | telnet |
| 87 | Pagemort: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Pagemort: scroll | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Pagemort: scroll x | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Pagemort: scroll 5 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Pagemort: scroll 101 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Pagemort: scroll 10 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Pagemort: scroll | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Pagemort: help flee | 1 (pager) / 1 (pager) |  | 1 allowed |
| 95 | Pagemort: (empty line, the last page) | 1 (prompt) / 1 (prompt) |  | 1 allowed |
| 96 | Pagemort: help rom | 1 (pager) / 1 (pager) |  | 1 allowed |
| 97 | Pagemort: (empty line, page 2) | 1 (pager) / 1 (pager) |  | 2 allowed |
| 98 | Pagemort: c (at the pager) | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Pagemort: help rom | 1 (pager) / 1 (pager) |  | 1 allowed |
| 100 | Pagemort: look (at the pager) | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Pagemort: look | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Pagemort: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Pagemort: scroll | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Pagemort: help flee | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Pagemort: quit | 1 (closed) / 1 (closed) |  | same |
| 106 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 199 / 199 | same |
| 107 | Harnessimp: rngseed 1403 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | login Pagenew, up to /What is your race/ | 6 / 6 |  | telnet |
| 109 | Pagenew: help prompt | 2 / 2 |  | 1 allowed |
| 110 | Pagenew:␠ | 2 / 2 |  | 1 allowed |
| 111 | Pagenew: help prompt | 2 / 2 |  | 1 allowed |
| 112 | Pagenew: c | 2 / 2 |  | same |
| 113 | Pagenew: help frobnicate | 2 / 2 |  | same |
| 114 | Pagenew: help | 2 / 2 |  | same |
| 115 | Pagenew: giant | 2 / 2 |  | same |
| 116 | Pagenew: drop | 2 / 2 |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 86 / 86 | same |
| 118 | Harnessimp: rngseed 1404 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: goto 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | login Idleone | 13 / 13 |  | telnet |
| 121 | Idleone: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: transfer Idleone | 1 (prompt) / 1 (prompt) |  | same |
| 123 | login Idletwo | 13 / 13 |  | telnet |
| 124 | Idletwo: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: transfer Idletwo | 1 (prompt) / 1 (prompt) |  | same |
| 126 | login Idlethree | 13 / 13 |  | telnet |
| 127 | Idlethree: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: transfer Idlethree | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Idlethree: drop | 2 / 2 |  | same |
| 130 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 353 / 353 | same |
| 131 | step 60 | 60 / 60 |  | same |
| 132 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 628 / 628 | same |
| 133 | step 60 | 60 / 60 |  | same |
| 134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 994 / 994 | same |
| 135 | step 60 | 60 / 60 |  | same |
| 136 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1395 / 1395 | same |
| 137 | step 60 | 60 / 60 |  | same |
| 138 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1774 / 1774 | same |
| 139 | step 60 | 60 / 60 |  | same |
| 140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2146 / 2146 | same |
| 141 | step 60 | 60 / 60 |  | same |
| 142 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2434 / 2434 | same |
| 143 | step 60 | 60 / 60 |  | same |
| 144 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2829 / 2829 | same |
| 145 | step 60 | 60 / 60 |  | same |
| 146 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3221 / 3221 | same |
| 147 | step 60 | 60 / 60 |  | same |
| 148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3597 / 3597 | same |
| 149 | step 60 | 60 / 60 |  | same |
| 150 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4000 / 4000 | same |
| 151 | step 60 | 60 / 60 |  | same |
| 152 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4302 / 4302 | same |
| 153 | step 60 | 60 / 60 |  | same |
| 154 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4716 / 4716 | same |
| 155 | step 60 | 60 / 60 |  | same |
| 156 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5109 / 5109 | same |
| 157 | step 60 | 60 / 60 |  | same |
| 158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5497 / 5497 | same |
| 159 | step 60 | 60 / 60 |  | same |
| 160 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5917 / 5917 | same |
| 161 | step 60 | 60 / 60 |  | same |
| 162 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6296 / 6296 | same |
| 163 | step 60 | 60 / 60 |  | same |
| 164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6590 / 6590 | same |
| 165 | step 60 | 60 / 60 |  | same |
| 166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6984 / 6984 | same |
| 167 | step 60 | 60 / 60 |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7385 / 7385 | same |
| 169 | step 60 | 60 / 60 |  | same |
| 170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7777 / 7777 | same |
| 171 | step 60 | 60 / 60 |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8166 / 8166 | same |
| 173 | step 60 | 60 / 60 |  | same |
| 174 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8456 / 8456 | same |
| 175 | step 60 | 60 / 60 |  | same |
| 176 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8884 / 8884 | same |
| 177 | step 60 | 60 / 60 |  | same |
| 178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9307 / 9307 | same |
| 179 | step 60 | 60 / 60 |  | same |
| 180 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9712 / 9712 | same |
| 181 | step 60 | 60 / 60 |  | same |
| 182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10108 / 10108 | same |
| 183 | step 60 | 60 / 60 |  | same |
| 184 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10431 / 10431 | same |
| 185 | step 60 | 60 / 60 |  | same |
| 186 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10840 / 10840 | same |
| 187 | step 60 | 60 / 60 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11240 / 11240 | same |
| 189 | step 60 | 60 / 60 |  | same |
| 190 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11629 / 11629 | same |
| 191 | step 60 | 60 / 60 |  | same |
| 192 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12040 / 12040 | same |
| 193 | step 60 | 60 / 60 |  | same |
| 194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12423 / 12423 | same |
| 195 | step 60 | 60 / 60 |  | same |
| 196 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12708 / 12708 | same |
| 197 | step 60 | 60 / 60 |  | same |
| 198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13103 / 13103 | same |
| 199 | step 60 | 60 / 60 |  | same |
| 200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13517 / 13517 | same |
| 201 | step 60 | 60 / 60 |  | same |
| 202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13898 / 13898 | same |
| 203 | step 60 | 60 / 60 |  | same |
| 204 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14265 / 14265 | same |
| 205 | step 60 | 60 / 60 |  | same |
| 206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14553 / 14553 | same |
| 207 | step 60 | 60 / 60 |  | same |
| 208 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14949 / 14949 | same |
| 209 | step 60 | 60 / 60 |  | same |
| 210 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15326 / 15326 | same |
| 211 | step 60 | 60 / 60 |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15708 / 15708 | same |
| 213 | step 60 | 60 / 60 |  | same |
| 214 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16098 / 16098 | same |
| 215 | step 60 | 60 / 60 |  | same |
| 216 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16381 / 16381 | same |
| 217 | step 60 | 60 / 60 |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16782 / 16782 | same |
| 219 | step 60 | 60 / 60 |  | same |
| 220 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17168 / 17168 | same |
| 221 | step 60 | 60 / 60 |  | same |
| 222 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17572 / 17572 | same |
| 223 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17572 / 17572 | same |
| 225 | step 60 | 60 / 60 |  | same |
| 226 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17965 / 17965 | same |
| 227 | step 60 | 60 / 60 |  | same |
| 228 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18360 / 18360 | same |
| 229 | step 60 | 60 / 60 |  | same |
| 230 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18655 / 18655 | same |
| 231 | step 60 | 60 / 60 |  | same |
| 232 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19254 / 19254 | same |
| 233 | step 60 | 60 / 60 |  | same |
| 234 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19365 / 19365 | same |
| 235 | step 60 | 60 / 60 |  | same |
| 236 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19470 / 19470 | same |
| 237 | step 60 | 60 / 60 |  | same |
| 238 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19572 / 19572 | same |
| 239 | step 60 | 60 / 60 |  | same |
| 240 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19688 / 19688 | same |
| 241 | step 60 | 60 / 60 |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19774 / 19774 | same |
| 243 | step 60 | 60 / 60 |  | same |
| 244 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19883 / 19883 | same |
| 245 | step 60 | 60 / 60 |  | same |
| 246 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 19990 / 19990 | same |
| 247 | step 60 | 60 / 60 |  | same |
| 248 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20109 / 20109 | same |
| 249 | step 60 | 60 / 60 |  | same |
| 250 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20218 / 20218 | same |
| 251 | step 60 | 60 / 60 |  | same |
| 252 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20296 / 20296 | same |
| 253 | step 60 | 60 / 60 |  | same |
| 254 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20401 / 20401 | same |
| 255 | step 60 | 60 / 60 |  | same |
| 256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20517 / 20517 | same |
| 257 | step 60 | 60 / 60 |  | same |
| 258 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20618 / 20618 | same |
| 259 | step 60 | 60 / 60 |  | same |
| 260 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20727 / 20727 | same |
| 261 | step 60 | 60 / 60 |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20807 / 20807 | same |
| 263 | step 60 | 60 / 60 |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 20920 / 20920 | same |
| 265 | step 60 | 60 / 60 |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21026 / 21026 | same |
| 267 | step 60 | 60 / 60 |  | same |
| 268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21137 / 21137 | same |
| 269 | step 60 | 60 / 60 |  | same |
| 270 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21242 / 21242 | same |
| 271 | step 60 | 60 / 60 |  | same |
| 272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21362 / 21362 | same |
| 273 | step 60 | 60 / 60 |  | same |
| 274 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21447 / 21447 | same |
| 275 | step 60 | 60 / 60 |  | same |
| 276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21553 / 21553 | same |
| 277 | step 60 | 60 / 60 |  | same |
| 278 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21662 / 21662 | same |
| 279 | step 60 | 60 / 60 |  | same |
| 280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21782 / 21782 | same |
| 281 | step 60 | 60 / 60 |  | same |
| 282 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21890 / 21890 | same |
| 283 | step 60 | 60 / 60 |  | same |
| 284 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21970 / 21970 | same |
| 285 | step 60 | 60 / 60 |  | same |
| 286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22070 / 22070 | same |
| 287 | step 60 | 60 / 60 |  | same |
| 288 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22189 / 22189 | same |
| 289 | step 60 | 60 / 60 |  | same |
| 290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22304 / 22304 | same |
| 291 | step 60 | 60 / 60 |  | same |
| 292 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22406 / 22406 | same |
| 293 | step 60 | 60 / 60 |  | same |
| 294 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22488 / 22488 | same |
| 295 | step 60 | 60 / 60 |  | same |
| 296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22612 / 22612 | same |
| 297 | step 60 | 60 / 60 |  | same |
| 298 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22721 / 22721 | same |
| 299 | step 60 | 60 / 60 |  | same |
| 300 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22827 / 22827 | same |
| 301 | step 60 | 60 / 60 |  | same |
| 302 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 22936 / 22936 | same |
| 303 | step 60 | 60 / 60 |  | same |
| 304 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23059 / 23059 | same |
| 305 | step 60 | 60 / 60 |  | same |
| 306 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23141 / 23141 | same |
| 307 | step 60 | 60 / 60 |  | same |
| 308 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23249 / 23249 | same |
| 309 | step 60 | 60 / 60 |  | same |
| 310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23359 / 23359 | same |
| 311 | step 60 | 60 / 60 |  | same |
| 312 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23473 / 23473 | same |
| 313 | step 60 | 60 / 60 |  | same |
| 314 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23579 / 23579 | same |
| 315 | step 60 | 60 / 60 |  | same |
| 316 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23657 / 23657 | same |
| 317 | step 60 | 60 / 60 |  | same |
| 318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23759 / 23759 | same |
| 319 | step 60 | 60 / 60 |  | same |
| 320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23870 / 23870 | same |
| 321 | step 60 | 60 / 60 |  | same |
| 322 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 23979 / 23979 | same |
| 323 | step 60 | 60 / 60 |  | same |
| 324 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24087 / 24087 | same |
| 325 | step 60 | 60 / 60 |  | same |
| 326 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24169 / 24169 | same |
| 327 | step 60 | 60 / 60 |  | same |
| 328 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24284 / 24284 | same |
| 329 | step 60 | 60 / 60 |  | same |
| 330 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24386 / 24386 | same |
| 331 | step 60 | 60 / 60 |  | same |
| 332 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24495 / 24495 | same |
| 333 | step 60 | 60 / 60 |  | same |
| 334 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24615 / 24615 | same |
| 335 | step 60 | 60 / 60 |  | same |
| 336 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24727 / 24727 | same |
| 337 | step 60 | 60 / 60 |  | same |
| 338 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24810 / 24810 | same |
| 339 | step 60 | 60 / 60 |  | same |
| 340 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24915 / 24915 | same |
| 341 | step 60 | 60 / 60 |  | same |
| 342 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25030 / 25030 | same |
| 343 | step 60 | 60 / 60 |  | same |
| 344 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25139 / 25139 | same |
| 345 | step 60 | 60 / 60 |  | same |
| 346 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25246 / 25246 | same |
| 347 | step 60 | 60 / 60 |  | same |
| 348 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25328 / 25328 | same |
| 349 | step 60 | 60 / 60 |  | same |
| 350 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25446 / 25446 | same |
| 351 | step 60 | 60 / 60 |  | same |
| 352 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25557 / 25557 | same |
| 353 | step 60 | 60 / 60 |  | same |
| 354 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25670 / 25670 | same |
| 355 | step 60 | 60 / 60 |  | same |
| 356 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25780 / 25780 | same |
| 357 | step 60 | 60 / 60 |  | same |
| 358 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25873 / 25873 | same |
| 359 | step 60 | 60 / 60 |  | same |
| 360 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25982 / 25982 | same |
| 361 | step 60 | 60 / 60 |  | same |
| 362 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26088 / 26088 | same |
| 363 | step 60 | 60 / 60 |  | same |
| 364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26197 / 26197 | same |
| 365 | step 60 | 60 / 60 |  | same |
| 366 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26316 / 26316 | same |
| 367 | step 60 | 60 / 60 |  | same |
| 368 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26423 / 26423 | same |
| 369 | step 60 | 60 / 60 |  | same |
| 370 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26500 / 26500 | same |
| 371 | step 60 | 60 / 60 |  | same |
| 372 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26604 / 26604 | same |
| 373 | step 60 | 60 / 60 |  | same |
| 374 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26725 / 26725 | same |
| 375 | step 60 | 60 / 60 |  | same |
| 376 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26829 / 26829 | same |
| 377 | step 60 | 60 / 60 |  | same |
| 378 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 26936 / 26936 | same |
| 379 | step 60 | 60 / 60 |  | same |
| 380 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27014 / 27014 | same |
| 381 | step 60 | 60 / 60 |  | same |
| 382 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27135 / 27135 | same |
| 383 | step 60 | 60 / 60 |  | same |
| 384 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27246 / 27246 | same |
| 385 | step 60 | 60 / 60 |  | same |
| 386 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27350 / 27350 | same |
| 387 | step 60 | 60 / 60 |  | same |
| 388 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27454 / 27454 | same |
| 389 | step 60 | 60 / 60 |  | same |
| 390 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27544 / 27544 | same |
| 391 | step 60 | 60 / 60 |  | same |
| 392 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27654 / 27654 | same |
| 393 | step 60 | 60 / 60 |  | same |
| 394 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27766 / 27766 | same |
| 395 | step 60 | 60 / 60 |  | same |
| 396 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27873 / 27873 | same |
| 397 | step 60 | 60 / 60 |  | same |
| 398 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27988 / 27988 | same |
| 399 | Harnessimp: goto 3105 | 1 (prompt) / 1 (prompt) |  | same |
| 400 | login Idleone | 5 / 5 |  | telnet |
| 401 | Idleone: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Idleone: look | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Idleone: quit | 1 (closed) / 1 (closed) |  | same |
| 404 | login Idlethree | 5 / 5 |  | telnet |
| 405 | Idlethree: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Idlethree: look | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Idlethree: quit | 1 (closed) / 1 (closed) |  | same |
| 408 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28109 / 28109 | same |
| 409 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: goto 3001`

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

### Step 7: `Harnessimp: rngseed 1400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1400.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 8: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 9: `login Sockmort`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Sockmort: stock WILL ECHO after 'Give me a password for Sockmort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Sockmort: ', WONT ECHO after ''.

#### Sockmort

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sockmort (Y/N)? New character.
Give me a password for Sockmort:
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

### Step 10: `Sockmort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 11: `Sockmort: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Sockmort

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 12: `login Sockplay`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Sockplay: stock WILL ECHO after 'Give me a password for Sockplay: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Sockplay: ', WONT ECHO after ''.

#### Sockplay

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sockplay (Y/N)? New character.
Give me a password for Sockplay:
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

### Step 13: `Sockplay: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockplay

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `login Sockhide`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Sockhide: stock WILL ECHO after 'Give me a password for Sockhide: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Sockhide: ', WONT ECHO after ''.

#### Sockplay

Same on both (4 lines).

<details><summary>output</summary>

```text

Sockhide has entered the game.

<<20>>
```

</details>

#### Sockhide

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sockhide (Y/N)? New character.
Give me a password for Sockhide:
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
Sockplay the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 15: `Sockhide: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockhide

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 16: `Harnessimp: transfer Sockhide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sockhide arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Sockplay

Same on both (4 lines).

<details><summary>output</summary>

```text

Sockhide disappears in a mushroom cloud.

<<20>>
```

</details>

#### Sockhide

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
Harnessimp the Swordpupil is here.
Hassan is here, waiting to dispense some justice.

<<20>>
```

</details>

### Step 17: `Harnessimp: advance Sockhide 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Sockhide

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 18: `Harnessimp: set skill Sockhide sneak 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 19: `Harnessimp: cast invis Sockhide`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Sockhide fades out of existence.

<<20>>
```

</details>

#### Sockhide

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'invisibility'.
You fade out of existence.

<<20>>
```

</details>

### Step 20: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 436, port 436.
RNG trace: 52805 draws in 14249 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 22: `Harnessimp: rngseed 140000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 140000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Sockhide: sneak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockhide

Same on both (3 lines).

<details><summary>output</summary>

```text
You attempt to move silently.

<<20>>
```

</details>

### Step 24: `Sockhide: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockhide

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 25: `Sockhide: affects`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Sockhide

Same on both (5 lines).

<details><summary>output</summary>

```text
You are affected by the following spells:
Spell: sneak
Spell: invisibility

<<20>>
```

</details>

### Step 26: `Sockhide: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Someone has left the game.

<<20>>
```

</details>

#### Sockhide

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 27: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2, port 2.
RNG trace: 2 draws in 1 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 28: `Harnessimp: rngseed 1405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1405.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 29: `login Sockmort as AtName, up to /^By what name/`

Passes: stock 2, port 2 (ran 2).

Telnet differs for AtName: stock none; port DO TTYPE after 'By what name do you wish to be known? ' (end), DO NAWS after 'By what name do you wish to be known? ' (end).

#### AtName

Same on both (1 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known?
```

</details>

### Step 30: `login Sockmort as AtPassword, up to /^Password: *$/`

Passes: stock 3, port 3 (ran 3).

Telnet differs for AtPassword: stock WILL ECHO after 'By what name do you wish to be known? Password: ' (end); port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ' (end).

#### AtPassword

Same on both (1 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
```

</details>

### Step 31: `login Sockplay as AtBreak, up to /connect anyway/`

Passes: stock 4, port 4 (ran 4).

Telnet differs for AtBreak: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### AtBreak

Same on both (3 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
That character is already playing.
Do you wish to connect anyway (Y/N)?
```

</details>

### Step 32: `login Sockfresh as AtConfirm, up to /^Did I get that right/`

Passes: stock 3, port 3 (ran 3).

Telnet differs for AtConfirm: stock none; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? '.

#### AtConfirm

Same on both (1 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sockfresh (Y/N)?
```

</details>

### Step 33: `login Sockrace as AtRace, up to /What is your race/`

Passes: stock 6, port 6 (ran 6).

Telnet differs for AtRace: stock WILL ECHO after 'Give me a password for Sockrace: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Sockrace: ', WONT ECHO after ''.

#### AtRace

Same on both (6 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Sockrace (Y/N)? New character.
Give me a password for Sockrace:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)?
```

</details>

### Step 34: `login Sockhide as AtHide, up to /^Password: *$/`

Passes: stock 3, port 3 (ran 3).

Telnet differs for AtHide: stock WILL ECHO after 'By what name do you wish to be known? Password: ' (end); port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ' (end).

#### AtHide

Same on both (1 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
```

</details>

### Step 35: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 11 15] Sockplay@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
6 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 13 15] Sockplay@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
6 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 35.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 11 15] Sockplay@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 13 15] Sockplay@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 36: `Harnessimp: sockets sockmort`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 10  2] Sockmort@localhost
1 user

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 12  2] Sockmort@127.0.0.1
1 user

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 36.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 10  2] Sockmort@localhost
+[ 12  2] Sockmort@127.0.0.1
```

### Step 37: `Harnessimp: sockets sockplay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 11 15] Sockplay@localhost
[  8  0] Sockplay@localhost
2 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 13 15] Sockplay@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
2 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 37.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 11 15] Sockplay@localhost
-[  8  0] Sockplay@localhost
+[ 13 15] Sockplay@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
```

### Step 38: `Harnessimp: sockets sockfresh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 12  3] Sockfresh@localhost
1 user

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 14  3] Sockfresh@127.0.0.1
1 user

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 38.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 12  3] Sockfresh@localhost
+[ 14  3] Sockfresh@127.0.0.1
```

### Step 39: `Harnessimp: sockets nobody`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
No one by that name is connected.

<<20>>
```

</details>

### Step 40: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 176, port 176.
RNG trace: 176 draws in 155 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 41: `Harnessimp: cast 'detect invis'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your eyes tingle.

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

### Step 43: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 11 15] Sockplay@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
6 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 13 15] Sockplay@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
6 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 43.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 11 15] Sockplay@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 13 15] Sockplay@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 44: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 14  2] Sockhide@localhost
[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 11 15] Sockplay@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
7 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 16  2] Sockhide@127.0.0.1
[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 13 15] Sockplay@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
7 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 44.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 14  2] Sockhide@localhost
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 11 15] Sockplay@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 16  2] Sockhide@127.0.0.1
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 13 15] Sockplay@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 45: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 271, port 271.
RNG trace: 95 draws in 81 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 46: `Harnessimp: cast 'detect hidden'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your awareness improves.

<<20>>
```

</details>

### Step 47: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 48: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 14  2] Sockhide@localhost
[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 11 15] Sockplay@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
7 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 16  2] Sockhide@127.0.0.1
[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 13 15] Sockplay@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
7 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 48.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 14  2] Sockhide@localhost
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 11 15] Sockplay@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 16  2] Sockhide@127.0.0.1
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 13 15] Sockplay@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 49: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 358, port 358.
RNG trace: 87 draws in 76 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 50: `Harnessimp: remove banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a war banner.

<<20>>
```

</details>

### Step 51: `Harnessimp: at 3129 sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  5  0] Harnessimp@localhost
1 user

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[  8  0] Harnessimp@127.0.0.1
1 user

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 51.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[  5  0] Harnessimp@localhost
+[  8  0] Harnessimp@127.0.0.1
```

### Step 52: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 53: `Harnessimp: at 3129 sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 14  2] Sockhide@localhost
[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 11 15] Sockplay@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
7 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 16  2] Sockhide@127.0.0.1
[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 13 15] Sockplay@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
7 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 53.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 14  2] Sockhide@localhost
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 11 15] Sockplay@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 16  2] Sockhide@127.0.0.1
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 13 15] Sockplay@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 54: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode off.

<<20>>
```

</details>

### Step 55: `Harnessimp: wear banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You light a war banner and hold it.

<<20>>
```

</details>

### Step 56: `AtBreak: n`

Passes: stock 2, port 2 (ran 2).

#### AtBreak

Same on both (1 lines).

<details><summary>output</summary>

```text
Name:
```

</details>

### Step 57: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 14  2] Sockhide@localhost
[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 10  2] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
6 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 16  2] Sockhide@127.0.0.1
[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 12  2] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
6 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 57.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 14  2] Sockhide@localhost
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 10  2] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 16  2] Sockhide@127.0.0.1
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 12  2] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 58: `AtPassword: harnesspw`

Passes: stock 2, port 2 (ran 2).

#### AtPassword

Same on both (8 lines).

<details><summary>output</summary>

```text

* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

```

</details>

### Step 59: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 14  2] Sockhide@localhost
[ 13  6] Sockrace@localhost
[ 12  3] Sockfresh@localhost
[ 10 14] Sockmort@localhost
[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
6 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 16  2] Sockhide@127.0.0.1
[ 15  6] Sockrace@127.0.0.1
[ 14  3] Sockfresh@127.0.0.1
[ 12 14] Sockmort@127.0.0.1
[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
6 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 59.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 14  2] Sockhide@localhost
-[ 13  6] Sockrace@localhost
-[ 12  3] Sockfresh@localhost
-[ 10 14] Sockmort@localhost
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 16  2] Sockhide@127.0.0.1
+[ 15  6] Sockrace@127.0.0.1
+[ 14  3] Sockfresh@127.0.0.1
+[ 12 14] Sockmort@127.0.0.1
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 60: `AtPassword: `

Passes: stock 2, port 2 (ran 2).

#### Sockplay

Same on both (4 lines).

<details><summary>output</summary>

```text

Sockmort has entered the game.

<<20>>
```

</details>

#### AtPassword

Same on both (12 lines).

<details><summary>output</summary>

```text

Welcome to ROM 2.4.  Please do not feed the mobiles.
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Sockplay the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 61: `Harnessimp: sockets sockmort`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[ 10  0] Sockmort@localhost
1 user

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 12  0] Sockmort@127.0.0.1
1 user

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 61.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[ 10  0] Sockmort@localhost
+[ 12  0] Sockmort@127.0.0.1
```

### Step 62: `AtPassword: quit`

Passes: stock 2, port 2 (ran 2).

#### Sockplay

Same on both (4 lines).

<details><summary>output</summary>

```text

Sockmort has left the game.

<<20>>
```

</details>

#### AtPassword

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 63: `AtName: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 64: `AtBreak: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 65: `AtConfirm: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 66: `AtRace: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 67: `AtHide: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 68: `Harnessimp: sockets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>[  8  0] Sockplay@localhost
[  5  0] Harnessimp@localhost
2 users

&lt;&lt;20&gt;&gt;</pre></td><td><pre>[ 10  0] Sockplay@127.0.0.1
[  8  0] Harnessimp@127.0.0.1
2 users

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 68.1 (changed) allowed: PORT-DESIGN. Environment numbers: "shows each server's own OS socket descriptor numbers" and "have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, and db.c do_memory 2779-2785 its C string space and alloc_perm blocks. PORT-DESIGN. Hosts are IP addresses: "the port shows a connection's host as the client's IP address and does no reverse DNS lookup". @@
-[  8  0] Sockplay@localhost
-[  5  0] Harnessimp@localhost
+[ 10  0] Sockplay@127.0.0.1
+[  8  0] Harnessimp@127.0.0.1
```

### Step 69: `Sockplay: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Sockplay

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 70: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 541, port 541.
RNG trace: 183 draws in 152 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 71: `Harnessimp: rngseed 1401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1401.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `login Atwatch`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Atwatch: stock WILL ECHO after 'Give me a password for Atwatch: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Atwatch: ', WONT ECHO after ''.

#### Atwatch

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Atwatch (Y/N)? New character.
Give me a password for Atwatch:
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

### Step 73: `Atwatch: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Atwatch

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 74: `Harnessimp: at 3700 look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Atwatch the Swordpupil is here.

<<20>>
```

</details>

### Step 75: `Harnessimp: look`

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

### Step 76: `Harnessimp: at 3700 quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

#### Atwatch

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has left the game.

<<20>>
```

</details>

### Step 77: `Atwatch: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Atwatch

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<<20>>
```

</details>

### Step 78: `login Harnessimp`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Harnessimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Atwatch

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has entered the game.

<<20>>
```

</details>

#### Harnessimp

Same on both (32 lines).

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
Atwatch the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 79: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 80: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Atwatch the Swordpupil is here.

<<20>>
```

</details>

### Step 81: `Atwatch: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Atwatch

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 82: `Atwatch: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Atwatch

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Atwatch has left the game.

<<20>>
```

</details>

### Step 83: `Harnessimp: goto 3001`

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

### Step 84: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 179, port 179.
RNG trace: 179 draws in 155 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 85: `Harnessimp: rngseed 1402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1402.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `login Pagemort`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Pagemort: stock WILL ECHO after 'Give me a password for Pagemort: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Pagemort: ', WONT ECHO after ''.

#### Pagemort

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Pagemort (Y/N)? New character.
Give me a password for Pagemort:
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

### Step 87: `Pagemort: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 88: `Pagemort: scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You currently display 24 lines per page.

<<20>>
```

</details>

### Step 89: `Pagemort: scroll x`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You must provide a number.

<<20>>
```

</details>

### Step 90: `Pagemort: scroll 5`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You must provide a reasonable number.

<<20>>
```

</details>

### Step 91: `Pagemort: scroll 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You must provide a reasonable number.

<<20>>
```

</details>

### Step 92: `Pagemort: scroll 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
Scroll set to 10 lines.

<<20>>
```

</details>

### Step 93: `Pagemort: scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You currently display 10 lines per page.

<<20>>
```

</details>

### Step 94: `Pagemort: help flee`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Pagemort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>FLEE
Syntax: flee
Syntax: rescue   &lt;character&gt;

Once you start a fight, you can't just walk away from it.  If the fight
is not going well, you can attempt to FLEE, or another character can
RESCUE you.  (You can also RECALL, but this is less likely to work,
and costs more experience points, then fleeing).⏎LF
[Hit Return to continue]
</pre></td><td><pre>FLEE
Syntax: flee
Syntax: rescue   &lt;character&gt;

Once you start a fight, you can't just walk away from it.  If the fight
is not going well, you can attempt to FLEE, or another character can
RESCUE you.  (You can also RECALL, but this is less likely to work,
and costs more experience points, then fleeing).
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 94.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-and costs more experience points, then fleeing).⏎LF
+and costs more experience points, then fleeing).
```

### Step 95: `Pagemort: (empty line, the last page)`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
␍If you lose your link during a fight, then your character will keep
fighting, and will attempt to RECALL from time to time.  Your chances
of making the recall are reduced, and you will lose much more experience.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>
If you lose your link during a fight, then your character will keep
fighting, and will attempt to RECALL from time to time.  Your chances
of making the recall are reduced, and you will lose much more experience.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 95.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
-␍If you lose your link during a fight, then your character will keep
+If you lose your link during a fight, then your character will keep
```

### Step 96: `Pagemort: help rom`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Pagemort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.⏎LF
[Hit Return to continue]
</pre></td><td><pre>ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 96.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-be found on Rehobaom's Legacy, at hypercube.org 9000.⏎LF
+be found on Rehobaom's Legacy, at hypercube.org 9000.
```

### Step 97: `Pagemort: (empty line, page 2)`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Pagemort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>
␍The following people contributed to the ROM flavor of the merc base code:

Socials --
    Kelsey and Liralen

New, Improved Valhalla --
[Hit Return to continue]
</pre></td><td><pre>
The following people contributed to the ROM flavor of the merc base code:

Socials --
    Kelsey and Liralen

New, Improved Valhalla --
    Liralen
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 97.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
-␍The following people contributed to the ROM flavor of the merc base code:
+The following people contributed to the ROM flavor of the merc base code:
@@ hunk 97.2 (port only) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
+    Liralen
```

### Step 98: `Pagemort: c (at the pager)`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `Pagemort: help rom`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Pagemort

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.⏎LF
[Hit Return to continue]
</pre></td><td><pre>ROM started in early February 1993, using Merc 1.0 code. In July of 1993,
ROM II was started, eventually replacing the original ROM.  ROM was up for
a little over a year, after which the code (version 2.3) was released,
and various other ROM muds were started, including Rivers of Mud under
a new management (Zump's ROM), at rom.org 9000.

Alander's current project is Athen, the sequel to the ROM code. It can
be found on Rehobaom's Legacy, at hypercube.org 9000.
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 99.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-be found on Rehobaom's Legacy, at hypercube.org 9000.⏎LF
+be found on Rehobaom's Legacy, at hypercube.org 9000.
```

### Step 100: `Pagemort: look (at the pager)`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 101: `Pagemort: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mud School
  This is the entrance to the Merc Mud School.  Go north to go through mud
school.  If you have been here before and want to go directly to the arena,
go south.

A sign warns 'You may not pass these doors once you have passed level 5.'

<<20>>
```

</details>

### Step 102: `Pagemort: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 103: `Pagemort: scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not page long messages.

<<20>>
```

</details>

### Step 104: `Pagemort: help flee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Pagemort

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

### Step 105: `Pagemort: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Pagemort

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 106: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 199, port 199.
RNG trace: 199 draws in 154 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 107: `Harnessimp: rngseed 1403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1403.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 108: `login Pagenew, up to /What is your race/`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Pagenew: stock WILL ECHO after 'Give me a password for Pagenew: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Pagenew: ', WONT ECHO after ''.

#### Pagenew

Same on both (6 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Pagenew (Y/N)? New character.
Give me a password for Pagenew:
Please retype password:
The following races are available:
  human elf dwarf giant
What is your race (help for more information)?
```

</details>

### Step 109: `Pagenew: help prompt`

Passes: stock 2, port 2 (ran 2).

#### Pagenew

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Syntax: prompt
Syntax: prompt all
Syntax: prompt &lt;%*&gt;

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "&lt;hits mana moves&gt;" prompt.

PROMPT &lt;%*&gt; where the %* are the various variables you may set yourself.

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
        %r :  Display the room name you are in⏎LF
What is your race (help for more information)? [Hit Return to continue]
</pre></td><td><pre>Syntax: prompt
Syntax: prompt all
Syntax: prompt &lt;%*&gt;

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "&lt;hits mana moves&gt;" prompt.

PROMPT &lt;%*&gt; where the %* are the various variables you may set yourself.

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
What is your race (help for more information)? [Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 109.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-        %r :  Display the room name you are in⏎LF
+        %r :  Display the room name you are in
```

### Step 110: `Pagenew: `

Passes: stock 2, port 2 (ran 2).

#### Pagenew

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>␍	%e :  Display the exits from the room in NESWDU style
	%c :  Display a carriage return (useful for multi-line prompts)
        %R :  Display the vnum you are in (IMMORTAL ONLY)
        %z :  Display the area name you are in (IMMORTAL ONLY)

Example:  PROMPT &lt;%hhp %mm %vmv&gt;
        Will set your prompt to "&lt;10hp 100m 100mv&gt;"

</pre></td><td><pre>	%e :  Display the exits from the room in NESWDU style
	%c :  Display a carriage return (useful for multi-line prompts)
        %R :  Display the vnum you are in (IMMORTAL ONLY)
        %z :  Display the area name you are in (IMMORTAL ONLY)

Example:  PROMPT &lt;%hhp %mm %vmv&gt;
        Will set your prompt to "&lt;10hp 100m 100mv&gt;"

</pre></td></tr></table>

```diff
@@ hunk 110.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
-␍	%e :  Display the exits from the room in NESWDU style
+	%e :  Display the exits from the room in NESWDU style
```

### Step 111: `Pagenew: help prompt`

Passes: stock 2, port 2 (ran 2).

#### Pagenew

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Syntax: prompt
Syntax: prompt all
Syntax: prompt &lt;%*&gt;

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "&lt;hits mana moves&gt;" prompt.

PROMPT &lt;%*&gt; where the %* are the various variables you may set yourself.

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
        %r :  Display the room name you are in⏎LF
What is your race (help for more information)? [Hit Return to continue]
</pre></td><td><pre>Syntax: prompt
Syntax: prompt all
Syntax: prompt &lt;%*&gt;

PROMPT with out an argument will turn your prompt on or off.

PROMPT ALL will give you the standard "&lt;hits mana moves&gt;" prompt.

PROMPT &lt;%*&gt; where the %* are the various variables you may set yourself.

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
What is your race (help for more information)? [Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 111.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-        %r :  Display the room name you are in⏎LF
+        %r :  Display the room name you are in
```

### Step 112: `Pagenew: c`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 113: `Pagenew: help frobnicate`

Passes: stock 2, port 2 (ran 2).

#### Pagenew

Same on both (2 lines).

<details><summary>output</summary>

```text
No help on that word.
What is your race (help for more information)?
```

</details>

### Step 114: `Pagenew: help`

Passes: stock 2, port 2 (ran 2).

#### Pagenew

Same on both (12 lines).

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
What is your race (help for more information)?
```

</details>

### Step 115: `Pagenew: giant`

Passes: stock 2, port 2 (ran 2).

#### Pagenew

Same on both (1 lines).

<details><summary>output</summary>

```text
What is your sex (M/F)?
```

</details>

### Step 116: `Pagenew: drop`

Passes: stock 2, port 2 (ran 2).

No output.

### Step 117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 86, port 86.
RNG trace: 86 draws in 74 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 118: `Harnessimp: rngseed 1404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 1404.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 119: `Harnessimp: goto 3105`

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

### Step 120: `login Idleone`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Idleone: stock WILL ECHO after 'Give me a password for Idleone: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Idleone: ', WONT ECHO after ''.

#### Idleone

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Idleone (Y/N)? New character.
Give me a password for Idleone:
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

### Step 121: `Idleone: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idleone

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 122: `Harnessimp: transfer Idleone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Idleone arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Idleone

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

### Step 123: `login Idletwo`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Idletwo: stock WILL ECHO after 'Give me a password for Idletwo: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Idletwo: ', WONT ECHO after ''.

#### Idletwo

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Idletwo (Y/N)? New character.
Give me a password for Idletwo:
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

### Step 124: `Idletwo: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idletwo

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 125: `Harnessimp: transfer Idletwo`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Idletwo arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

Idletwo arrives from a puff of smoke.

<<20>>
```

</details>

#### Idletwo

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Idleone the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 126: `login Idlethree`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Idlethree: stock WILL ECHO after 'Give me a password for Idlethree: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Idlethree: ', WONT ECHO after ''.

#### Idlethree

Same on both (44 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Idlethree (Y/N)? New character.
Give me a password for Idlethree:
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

### Step 127: `Idlethree: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idlethree

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 128: `Harnessimp: transfer Idlethree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Idlethree arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree arrives from a puff of smoke.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree arrives from a puff of smoke.

<<20>>
```

</details>

#### Idlethree

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Idletwo the Swordpupil is here.
Idleone the Swordpupil is here.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 129: `Idlethree: drop`

Passes: stock 2, port 2 (ran 2).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Idlethree has lost his link.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree has lost his link.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree has lost his link.

<<20>>
```

</details>

### Step 130: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 353, port 353.
RNG trace: 353 draws in 304 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 131: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 132: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 628, port 628.
RNG trace: 275 draws in 228 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 133: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 994, port 994.
RNG trace: 366 draws in 311 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 135: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

### Step 136: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1395, port 1395.
RNG trace: 401 draws in 341 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 137: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 138: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1774, port 1774.
RNG trace: 379 draws in 331 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 139: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 140: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2146, port 2146.
RNG trace: 372 draws in 332 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 141: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 142: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2434, port 2434.
RNG trace: 288 draws in 242 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 143: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 144: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2829, port 2829.
RNG trace: 395 draws in 335 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 145: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 146: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3221, port 3221.
RNG trace: 392 draws in 328 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 147: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 148: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3597, port 3597.
RNG trace: 376 draws in 324 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 149: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 150: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4000, port 4000.
RNG trace: 403 draws in 332 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 151: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 152: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4302, port 4302.
RNG trace: 411 draws in 347 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 153: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 154: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4716, port 4716.
RNG trace: 305 draws in 258 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 155: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 156: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5109, port 5109.
RNG trace: 393 draws in 333 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 157: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5497, port 5497.
RNG trace: 388 draws in 333 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 159: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 160: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5917, port 5917.
RNG trace: 420 draws in 346 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 161: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 162: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6296, port 6296.
RNG trace: 379 draws in 329 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 163: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6590, port 6590.
RNG trace: 294 draws in 255 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 165: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6984, port 6984.
RNG trace: 394 draws in 337 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 167: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The rain stopped.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

The rain stopped.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

The rain stopped.

<<20>>
```

</details>

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7385, port 7385.
RNG trace: 401 draws in 346 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 169: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 170: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7777, port 7777.
RNG trace: 392 draws in 347 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 171: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8166, port 8166.
RNG trace: 389 draws in 336 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 174: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8456, port 8456.
RNG trace: 290 draws in 255 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 175: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The clouds disappear.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

The clouds disappear.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

The clouds disappear.

<<20>>
```

</details>

### Step 176: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8884, port 8884.
RNG trace: 428 draws in 357 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 177: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9307, port 9307.
RNG trace: 423 draws in 351 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 179: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 180: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9712, port 9712.
RNG trace: 405 draws in 344 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 181: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10108, port 10108.
RNG trace: 396 draws in 337 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 183: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

### Step 184: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10431, port 10431.
RNG trace: 424 draws in 353 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 185: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 186: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10840, port 10840.
RNG trace: 308 draws in 263 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 187: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11240, port 11240.
RNG trace: 400 draws in 349 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 189: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 190: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11629, port 11629.
RNG trace: 389 draws in 344 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 191: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

### Step 192: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12040, port 12040.
RNG trace: 411 draws in 345 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 193: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12423, port 12423.
RNG trace: 383 draws in 335 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 195: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 196: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12708, port 12708.
RNG trace: 285 draws in 253 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 197: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 198: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13103, port 13103.
RNG trace: 395 draws in 339 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 199: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 200: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13517, port 13517.
RNG trace: 414 draws in 349 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 201: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13898, port 13898.
RNG trace: 381 draws in 337 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 203: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 204: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14265, port 14265.
RNG trace: 367 draws in 326 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 205: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14553, port 14553.
RNG trace: 288 draws in 249 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 207: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 208: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14949, port 14949.
RNG trace: 396 draws in 349 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 209: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 210: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15326, port 15326.
RNG trace: 377 draws in 330 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 211: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15708, port 15708.
RNG trace: 382 draws in 334 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves south.

<<20>>
The sky is getting cloudy.

<<20>>
```

</details>

#### Idleone

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves south.

<<20>>
The sky is getting cloudy.

<<20>>
```

</details>

#### Idletwo

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves south.

<<20>>
The sky is getting cloudy.

<<20>>
```

</details>

### Step 214: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16098, port 16098.
RNG trace: 390 draws in 336 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 215: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 216: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16381, port 16381.
RNG trace: 384 draws in 334 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 217: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16782, port 16782.
RNG trace: 300 draws in 254 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 220: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17168, port 17168.
RNG trace: 386 draws in 337 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 221: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Idlethree disappears into the void.
Idletwo disappears into the void.
Idleone disappears into the void.

<<20>>
```

</details>

#### Idleone

Same on both (6 lines).

<details><summary>output</summary>

```text

Idlethree disappears into the void.
Idletwo disappears into the void.
You disappear into the void.

<<20>>
```

</details>

#### Idletwo

Same on both (5 lines).

<details><summary>output</summary>

```text

Idlethree disappears into the void.
You disappear into the void.

<<20>>
```

</details>

### Step 222: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17572, port 17572.
RNG trace: 404 draws in 339 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 223: `Harnessimp: goto 2`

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
Idleone the Swordpupil is here.
Idletwo the Swordpupil is here.
Idlethree the Swordpupil is here.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 224: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17572, port 17572.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 225: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 226: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17965, port 17965.
RNG trace: 393 draws in 335 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 227: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 228: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18360, port 18360.
RNG trace: 395 draws in 352 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 229: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 230: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18655, port 18655.
RNG trace: 384 draws in 335 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 231: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 232: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19254, port 19254.
RNG trace: 510 draws in 360 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 233: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 234: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19365, port 19365.
RNG trace: 111 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 235: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 236: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19470, port 19470.
RNG trace: 105 draws in 105 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 237: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 238: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19572, port 19572.
RNG trace: 102 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 239: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 240: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19688, port 19688.
RNG trace: 116 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 241: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19774, port 19774.
RNG trace: 86 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 244: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19883, port 19883.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 245: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 246: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 19990, port 19990.
RNG trace: 107 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 247: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 248: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20109, port 20109.
RNG trace: 119 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 249: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 250: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20218, port 20218.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 251: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 252: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20296, port 20296.
RNG trace: 78 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 253: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 254: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20401, port 20401.
RNG trace: 105 draws in 105 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 255: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20517, port 20517.
RNG trace: 116 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 257: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 258: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20618, port 20618.
RNG trace: 101 draws in 101 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 259: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 260: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20727, port 20727.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 261: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20807, port 20807.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 20920, port 20920.
RNG trace: 87 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 265: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21026, port 21026.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21137, port 21137.
RNG trace: 111 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 269: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 270: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21242, port 21242.
RNG trace: 105 draws in 105 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 271: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 272: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21362, port 21362.
RNG trace: 120 draws in 114 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 273: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 274: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21447, port 21447.
RNG trace: 85 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 275: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21553, port 21553.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 277: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 278: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21662, port 21662.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 279: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 280: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21782, port 21782.
RNG trace: 120 draws in 114 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 281: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 282: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21890, port 21890.
RNG trace: 108 draws in 108 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 283: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 284: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21970, port 21970.
RNG trace: 80 draws in 80 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 285: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22070, port 22070.
RNG trace: 100 draws in 100 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 287: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 288: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22189, port 22189.
RNG trace: 119 draws in 114 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 289: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22304, port 22304.
RNG trace: 115 draws in 115 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 291: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 292: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22406, port 22406.
RNG trace: 102 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 293: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 294: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22488, port 22488.
RNG trace: 108 draws in 108 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 295: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22612, port 22612.
RNG trace: 98 draws in 89 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 297: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 298: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22721, port 22721.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 299: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 300: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22827, port 22827.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 301: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 302: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 22936, port 22936.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 303: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 304: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23059, port 23059.
RNG trace: 123 draws in 117 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 305: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 306: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23141, port 23141.
RNG trace: 82 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 307: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 308: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23249, port 23249.
RNG trace: 108 draws in 108 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 309: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23359, port 23359.
RNG trace: 110 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 311: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 312: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23473, port 23473.
RNG trace: 114 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 313: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 314: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23579, port 23579.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 315: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 316: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23657, port 23657.
RNG trace: 78 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 317: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23759, port 23759.
RNG trace: 102 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 319: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23870, port 23870.
RNG trace: 111 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 321: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 322: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 23979, port 23979.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 323: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 324: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24087, port 24087.
RNG trace: 108 draws in 108 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 325: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 326: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24169, port 24169.
RNG trace: 119 draws in 116 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 327: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 328: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24284, port 24284.
RNG trace: 78 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 329: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 330: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24386, port 24386.
RNG trace: 102 draws in 102 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 331: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 332: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24495, port 24495.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 333: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 334: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24615, port 24615.
RNG trace: 120 draws in 116 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 335: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 336: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24727, port 24727.
RNG trace: 112 draws in 112 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 337: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 338: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24810, port 24810.
RNG trace: 83 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 339: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 340: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 24915, port 24915.
RNG trace: 105 draws in 105 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 341: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 342: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25030, port 25030.
RNG trace: 115 draws in 112 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 343: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 344: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25139, port 25139.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 345: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 346: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25246, port 25246.
RNG trace: 107 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 347: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 348: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25328, port 25328.
RNG trace: 82 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 349: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 350: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25446, port 25446.
RNG trace: 118 draws in 112 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 351: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 352: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25557, port 25557.
RNG trace: 111 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 353: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 354: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25670, port 25670.
RNG trace: 113 draws in 113 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 355: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 356: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25780, port 25780.
RNG trace: 110 draws in 110 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 357: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 358: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25873, port 25873.
RNG trace: 122 draws in 120 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 359: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 360: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25982, port 25982.
RNG trace: 80 draws in 80 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 361: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 362: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26088, port 26088.
RNG trace: 106 draws in 106 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 363: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26197, port 26197.
RNG trace: 109 draws in 109 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 365: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 366: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26316, port 26316.
RNG trace: 119 draws in 115 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 367: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 368: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26423, port 26423.
RNG trace: 107 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 369: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 370: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26500, port 26500.
RNG trace: 77 draws in 77 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 371: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 372: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26604, port 26604.
RNG trace: 104 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 373: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 374: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26725, port 26725.
RNG trace: 121 draws in 116 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 375: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 376: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26829, port 26829.
RNG trace: 104 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 377: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 378: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 26936, port 26936.
RNG trace: 107 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 379: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 380: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27014, port 27014.
RNG trace: 78 draws in 78 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 381: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idleone has left the game.

<<20>>
```

</details>

#### Idleone

Same on both (4 lines).

<details><summary>output</summary>

```text

Alas, all good things must come to an end.
[connection closed]

```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

Idleone has left the game.

<<20>>
```

</details>

### Step 382: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27135, port 27135.
RNG trace: 121 draws in 117 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 383: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 384: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27246, port 27246.
RNG trace: 111 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 385: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 386: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27350, port 27350.
RNG trace: 104 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 387: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 388: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27454, port 27454.
RNG trace: 104 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 389: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idletwo has left the game.

<<20>>
```

</details>

#### Idletwo

Same on both (4 lines).

<details><summary>output</summary>

```text

Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 390: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27544, port 27544.
RNG trace: 117 draws in 114 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 391: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 392: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27654, port 27654.
RNG trace: 83 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 393: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 394: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27766, port 27766.
RNG trace: 112 draws in 112 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 395: `step 60`

Passes: stock 60, port 60 (ran 60).

No output.

### Step 396: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27873, port 27873.
RNG trace: 107 draws in 107 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 397: `step 60`

Passes: stock 60, port 60 (ran 60).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree has left the game.

<<20>>
```

</details>

### Step 398: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27988, port 27988.
RNG trace: 115 draws in 111 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 399: `Harnessimp: goto 3105`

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

### Step 400: `login Idleone`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Idleone: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idleone has entered the game.

<<20>>
```

</details>

#### Idleone

Same on both (17 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Harnessimp the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 401: `Idleone: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idleone

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 402: `Idleone: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idleone

Same on both (7 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 403: `Idleone: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idleone has left the game.

<<20>>
```

</details>

#### Idleone

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 404: `login Idlethree`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Idlethree: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree has entered the game.

<<20>>
```

</details>

#### Idlethree

Same on both (17 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Harnessimp the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 405: `Idlethree: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idlethree

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 406: `Idlethree: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Idlethree

Same on both (7 lines).

<details><summary>output</summary>

```text
Park Entrance
  You are standing just inside the small park of Midgaard.  To the north is
the promenade and a small path leads south into the park.  To your east is
the famous Park Cafe.
Harnessimp the Swordpupil is here.

<<20>>
```

</details>

### Step 407: `Idlethree: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Idlethree has left the game.

<<20>>
```

</details>

#### Idlethree

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 408: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28109, port 28109.
RNG trace: 121 draws in 104 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 409: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 458 draws in 405 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
