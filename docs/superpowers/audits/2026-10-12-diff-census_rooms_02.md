# Differential run: `census_rooms_02`

| | |
|---|---|
| Scenario | `census_rooms_02` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git bd43239 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1386, 1501 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 102 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: rngseed 9004 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: goto 300 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: goto 301 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: goto 302 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: goto 303 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: goto 304 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: goto 305 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: goto 306 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: goto 307 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: goto 308 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: goto 309 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: goto 310 | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: goto 311 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: goto 312 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: goto 313 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: goto 314 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: goto 315 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: goto 316 | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: goto 317 | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: goto 318 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: goto 319 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: goto 320 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: goto 321 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: goto 322 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: goto 323 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: look druid | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: stat mob druid | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: goto 324 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: goto 325 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: goto 326 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: goto 327 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: goto 330 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: goto 331 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: look hermit | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: stat mob hermit | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: goto 332 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: goto 333 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: goto 334 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: goto 335 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: goto 336 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: goto 337 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: goto 338 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: goto 339 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: goto 340 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: goto 341 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: goto 342 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: goto 343 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: goto 344 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: look worm | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: stat mob worm | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: goto 345 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 284 / 284 | same |
| 199 | Harnessimp: rngseed 9005 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: goto 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: goto 6001 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: goto 6002 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: goto 6003 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: goto 6004 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: goto 6005 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: goto 6006 | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: goto 6007 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: goto 6008 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: goto 6009 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: look john | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: stat mob john | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: goto 6010 | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: look in fireplace | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: look in chest | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: goto 6011 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: goto 6012 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: goto 6013 | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: goto 6014 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: look fox | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: stat mob fox | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: goto 6015 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: goto 6016 | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: goto 6017 | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: goto 6018 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: goto 6019 | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: stat mob rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: goto 6020 | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: goto 6021 | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: goto 6022 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: look bear | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: stat mob bear | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: goto 6023 | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: look deer | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: stat mob deer | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: goto 6100 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: look shargugh | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: stat mob shargugh | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: goto 6101 | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: goto 6102 | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: goto 6103 | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: look in tree | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: goto 6104 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: stat mob wolf | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: goto 6105 | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: goto 6106 | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: goto 6107 | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: goto 6108 | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: stat mob wolf | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: goto 6109 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: goto 6110 | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: goto 6111 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: goto 6112 | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: stat mob wolf | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: goto 6113 | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: goto 6114 | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: goto 6115 | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: goto 6116 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: look warg | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: stat mob warg | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: goto 6117 | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: goto 6118 | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: stat mob wolf | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: goto 6119 | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: goto 6120 | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: goto 6121 | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: goto 6122 | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: goto 6123 | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: goto 6124 | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: goto 6125 | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: goto 6126 | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: goto 6127 | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: look warg | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: stat mob warg | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: goto 6128 | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: goto 6129 | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: goto 6130 | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: goto 6131 | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: goto 6132 | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: goto 6133 | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: goto 6134 | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: look queen | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: stat mob queen | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: goto 6135 | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: goto 6136 | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: goto 6137 | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: goto 6142 | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: goto 6143 | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: goto 6144 | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: goto 6150 | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: goto 6151 | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: goto 6152 | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: goto 6153 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: goto 6154 | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: goto 6155 | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look elder | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: stat mob elder | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 915 / 915 | same |
| 526 | Harnessimp: rngseed 9006 | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: goto 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: goto 1002 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: goto 1003 | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: goto 1004 | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: goto 1005 | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: look fairy | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: stat mob fairy | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: goto 1006 | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: goto 1007 | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: goto 1008 | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: goto 1009 | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: goto 1010 | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: goto 1011 | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: goto 1012 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: goto 1013 | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: goto 1014 | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: goto 1015 | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: goto 1016 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: goto 1017 | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: goto 1018 | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: goto 1019 | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: look fairy | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: stat mob fairy | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: goto 1020 | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: goto 1021 | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: goto 1022 | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: look fairy | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: stat mob fairy | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: goto 1023 | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: goto 1024 | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: goto 1025 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: goto 1026 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: goto 1027 | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: goto 1028 | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: goto 1029 | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: goto 1030 | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: goto 1031 | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: goto 1032 | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: goto 1033 | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: goto 1034 | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: look griffin | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: stat mob griffin | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: goto 1035 | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: goto 1036 | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: goto 1037 | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: goto 1038 | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: goto 1039 | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: goto 1040 | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 574 / 574 | same |
| 696 | Harnessimp: rngseed 9007 | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: goto 6200 | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: goto 6201 | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: goto 6202 | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: goto 6203 | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: goto 6301 | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: goto 6302 | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: goto 6303 | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: look wasp | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: stat mob wasp | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: goto 6304 | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: goto 6305 | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: goto 6306 | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: goto 6307 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: goto 6308 | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: look slave | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: stat mob slave | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: goto 6309 | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: goto 6310 | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: goto 6311 | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: goto 6312 | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: goto 6313 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: goto 6320 | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: goto 6321 | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: goto 6322 | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: goto 6323 | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: goto 6324 | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: goto 6325 | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: goto 6326 | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: goto 6327 | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: look quasit | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: stat mob quasit | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: goto 6328 | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: goto 6330 | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: goto 6331 | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: goto 6332 | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: goto 6333 | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: goto 6334 | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: goto 6335 | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: goto 6336 | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: goto 6340 | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: goto 6341 | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: goto 6342 | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: goto 6345 | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: goto 6346 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: goto 6347 | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: goto 6350 | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: look ki-rin | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: stat mob ki-rin | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: goto 6355 | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: goto 6360 | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: goto 6365 | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: goto 6366 | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: goto 6367 | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: look guardian | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: stat mob guardian | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: goto 6368 | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: goto 6369 | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: goto 6370 | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: look donjonkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: stat mob donjonkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: goto 6371 | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: goto 6372 | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: goto 6373 | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: look hermit | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: stat mob hermit | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: goto 6380 | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: goto 6390 | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: goto 6391 | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: goto 6392 | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: goto 6399 | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: look spider | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: stat mob spider | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1228 / 1228 | same |
| 966 | Harnessimp: rngseed 9008 | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: goto 7700 | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: goto 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: goto 7702 | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: goto 7703 | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: goto 7704 | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: goto 7705 | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: goto 7706 | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: look astral | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: stat mob astral | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: goto 7707 | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: goto 7708 | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: goto 7709 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: goto 7710 | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: goto 7711 | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: goto 7712 | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: goto 7713 | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: goto 7714 | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: goto 7715 | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: goto 7716 | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: goto 7717 | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: goto 7718 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: goto 7719 | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: goto 7720 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: look stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: stat mob stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: goto 7721 | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: goto 7722 | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: look soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: stat mob soulless | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: goto 7723 | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: goto 7724 | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: look stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: stat mob stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: goto 7725 | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: goto 7726 | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: look stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: stat mob stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: goto 7727 | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: goto 7728 | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: goto 7729 | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: goto 7730 | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: look stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: stat mob stalker | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: goto 7731 | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: goto 7732 | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: goto 7733 | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: look nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: stat mob nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: goto 7734 | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: look nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: stat mob nightmare | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: goto 7735 | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: goto 7736 | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: goto 7737 | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: goto 7738 | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: goto 7739 | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: goto 7740 | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: goto 7741 | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: goto 7742 | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: goto 7743 | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: goto 7744 | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: goto 7745 | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: look ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: stat mob ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: goto 7746 | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: look night | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: stat mob night | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: goto 7747 | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: look ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: stat mob ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: goto 7748 | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: goto 7749 | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: look ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: stat mob ghost | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: goto 7750 | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: goto 7751 | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: goto 7752 | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: goto 7753 | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: goto 7754 | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: goto 7755 | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: goto 7756 | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: goto 7757 | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: goto 7758 | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: goto 7759 | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: goto 7760 | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: goto 7761 | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: goto 7762 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: goto 7763 | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: goto 7764 | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: goto 7765 | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: goto 7766 | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: goto 7767 | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: goto 7768 | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: look fire | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: stat mob fire | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: goto 7769 | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: goto 7770 | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: goto 7771 | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: look mindflayer | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: stat mob mindflayer | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: goto 7772 | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: look githzerai | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: stat mob githzerai | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: goto 7773 | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: goto 7774 | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: goto 7775 | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: goto 7776 | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: goto 7777 | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: look githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: stat mob githyanki | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: goto 7778 | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: goto 7779 | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: look lord | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: stat mob lord | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3092 / 3092 | same |
| 1386 | final drain | 98 / 98 |  | same |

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

### Step 6: `Harnessimp: rngseed 102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 102.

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

### Step 9: `Harnessimp: rngseed 9004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 10: `Harnessimp: goto 300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 300]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east, north
and west leads to plains and you see the path towards the north
gate of midgaard to the south.

<<20>>
```

</details>

### Step 11: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 300]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east, north
and west leads to plains and you see the path towards the north
gate of midgaard to the south.

<<20>>
```

</details>

### Step 12: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 300:
North - Too dark to tell (room 315)
East  - Too dark to tell (room 301)
South - Too dark to tell (room 3904)
West  - Too dark to tell (room 316)

<<20>>
```

</details>

### Step 13: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 300  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east, north
and west leads to plains and you see the path towards the north
gate of midgaard to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 315.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the grassy plains.
Door: 1.  To: 301.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.
Door: 2.  To: 3904.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Towards the south you notice the north gate of Midgaard.
Door: 3.  To: 316.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the grassy plains.

<<20>>
```

</details>

### Step 14: `Harnessimp: goto 301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 301]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east and west.

<<20>>
```

</details>

### Step 15: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 301]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east and west.

<<20>>
```

</details>

### Step 16: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 301:
East  - Too dark to tell (room 302)
West  - Too dark to tell (room 300)

<<20>>
```

</details>

### Step 17: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 301  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.
Door: 3.  To: 300.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.

<<20>>
```

</details>

### Step 18: `Harnessimp: goto 302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 302]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues north and west.

<<20>>
```

</details>

### Step 19: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 302]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues north and west.

<<20>>
```

</details>

### Step 20: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 302:
North - Too dark to tell (room 303)
West  - Too dark to tell (room 301)

<<20>>
```

</details>

### Step 21: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 302  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path continues north and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 303.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.
Door: 3.  To: 301.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.

<<20>>
```

</details>

### Step 22: `Harnessimp: goto 303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 303]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path leads north and south.
To the east and the west you have the grassy plains.

<<20>>
```

</details>

### Step 23: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 303]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path leads north and south.
To the east and the west you have the grassy plains.

<<20>>
```

</details>

### Step 24: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 303:
North - Too dark to tell (room 304)
East  - Too dark to tell (room 317)
South - Too dark to tell (room 302)
West  - Too dark to tell (room 315)

<<20>>
```

</details>

### Step 25: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 303  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path leads north and south.
To the east and the west you have the grassy plains.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 304.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.
Door: 1.  To: 317.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you notice the grassy plains.
Door: 2.  To: 302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice nothing special, except that the path in the plains continues.
Door: 3.  To: 315.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west you can see more of the beautiful grassy plains.

<<20>>
```

</details>

### Step 26: `Harnessimp: goto 304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 304]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The Path leads north and south.

<<20>>
```

</details>

### Step 27: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 304]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The Path leads north and south.

<<20>>
```

</details>

### Step 28: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 304:
North - Too dark to tell (room 305)
South - Too dark to tell (room 303)

<<20>>
```

</details>

### Step 29: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 304  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The Path leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues north as small foothills begins to appear.
Door: 2.  To: 303.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads south towards the town.

<<20>>
```

</details>

### Step 30: `Harnessimp: goto 305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 305]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you watch the
beautiful landscaping here. To the east and west you see the grassy plains.
The path extends into small foothills to the north and also continues south.

<<20>>
```

</details>

### Step 31: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the plains [Room 305]
  You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you watch the
beautiful landscaping here. To the east and west you see the grassy plains.
The path extends into small foothills to the north and also continues south.

<<20>>
```

</details>

### Step 32: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 305:
North - Too dark to tell (room 306)
East  - Too dark to tell (room 321)
South - Too dark to tell (room 304)
West  - Too dark to tell (room 320)

<<20>>
```

</details>

### Step 33: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Path in the plains'
Area: 'Plains'
Vnum: 305  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the rough plains.
You feel the strong winds blow through your hair as you watch the
beautiful landscaping here. To the east and west you see the grassy plains.
The path extends into small foothills to the north and also continues south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 306.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues into the small foothills.
Door: 1.  To: 321.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the grassy plains here.
Door: 2.  To: 304.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues towards Midgaard.
Door: 3.  To: 320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the grassy plains here.

<<20>>
```

</details>

### Step 34: `Harnessimp: goto 306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 306]
  You are on the path leading through the small foothills.
The wind blow through your hair as you study the beautiful
landscaping here. From the north you sense a certain freshness.
The path continues east and south. You smell freshness from north.

<<20>>
```

</details>

### Step 35: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 306]
  You are on the path leading through the small foothills.
The wind blow through your hair as you study the beautiful
landscaping here. From the north you sense a certain freshness.
The path continues east and south. You smell freshness from north.

<<20>>
```

</details>

### Step 36: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 306:
North - Too dark to tell (room 326)
East  - Too dark to tell (room 307)
South - Too dark to tell (room 305)

<<20>>
```

</details>

### Step 37: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 306  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on the path leading through the small foothills.
The wind blow through your hair as you study the beautiful
landscaping here. From the north you sense a certain freshness.
The path continues east and south. You smell freshness from north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 326.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see grassy plains and perhaps some crystal clear water.
Door: 1.  To: 307.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues towards east here.
Door: 2.  To: 305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path in the plains wind through the small foothills.

<<20>>
```

</details>

### Step 38: `Harnessimp: goto 307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 307]
  You are walking on a path situated in the small foothills.
The winds are more than average here but it feels nice. You can follow
the path east or west.

<<20>>
```

</details>

### Step 39: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 307]
  You are walking on a path situated in the small foothills.
The winds are more than average here but it feels nice. You can follow
the path east or west.

<<20>>
```

</details>

### Step 40: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 307:
East  - Too dark to tell (room 308)
West  - Too dark to tell (room 306)

<<20>>
```

</details>

### Step 41: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 307  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in the small foothills.
The winds are more than average here but it feels nice. You can follow
the path east or west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 308.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues in the foothills
Door: 3.  To: 306.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west the path takes a bend southwards.

<<20>>
```

</details>

### Step 42: `Harnessimp: goto 308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 308]
  You are walking on a narrow path in the foothills.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path goes north and west.

<<20>>
```

</details>

### Step 43: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 308]
  You are walking on a narrow path in the foothills.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path goes north and west.

<<20>>
```

</details>

### Step 44: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 308:
North - Too dark to tell (room 309)
West  - Too dark to tell (room 307)

<<20>>
```

</details>

### Step 45: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 308  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a narrow path in the foothills.
You feel the strong winds blow through your hair as you study
the beautiful landscaping here. The path goes north and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path through the foothills turns left here.
Door: 3.  To: 307.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west you can see the path continues.

<<20>>
```

</details>

### Step 46: `Harnessimp: goto 309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 309]
  You are walking on a path situated in foothills.
To the west you sense a certain freshness and the path continues
south and east.

<<20>>
```

</details>

### Step 47: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 309]
  You are walking on a path situated in foothills.
To the west you sense a certain freshness and the path continues
south and east.

<<20>>
```

</details>

### Step 48: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 309:
East  - Too dark to tell (room 310)
South - Too dark to tell (room 308)
West  - Too dark to tell (room 326)

<<20>>
```

</details>

### Step 49: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 309  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a path situated in foothills.
To the west you sense a certain freshness and the path continues
south and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 310.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the path continues in the foothills.
Door: 2.  To: 308.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the path continues in the foothills.
Door: 3.  To: 326.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see grassy plains and perhaps some crystal clear water.

<<20>>
```

</details>

### Step 50: `Harnessimp: goto 310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 310]
  You are walking on a long path in the east-west direction.
The surroundings are green, vegetated foothills.
You are able to force your way through some dense plants to the north.

<<20>>
```

</details>

### Step 51: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 310]
  You are walking on a long path in the east-west direction.
The surroundings are green, vegetated foothills.
You are able to force your way through some dense plants to the north.

<<20>>
```

</details>

### Step 52: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 310:
North - Too dark to tell (room 327)
East  - Too dark to tell (room 311)
West  - Too dark to tell (room 309)

<<20>>
```

</details>

### Step 53: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 310  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a long path in the east-west direction.
The surroundings are green, vegetated foothills.
You are able to force your way through some dense plants to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 327.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can't really see much through the vegetation on the foothills.
Door: 1.  To: 311.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you notice that the path continues towards a T-intersection.
Door: 3.  To: 309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You just see the path through the foothills.

<<20>>
```

</details>

### Step 54: `Harnessimp: goto 311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 311]
  You are walking on the long, narrow path through the foothills.
To your east you see a T-intersection and to the west the path
continues far.

<<20>>
```

</details>

### Step 55: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path in the foothills [Room 311]
  You are walking on the long, narrow path through the foothills.
To your east you see a T-intersection and to the west the path
continues far.

<<20>>
```

</details>

### Step 56: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 311:
East  - Too dark to tell (room 312)
West  - Too dark to tell (room 310)

<<20>>
```

</details>

### Step 57: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Path in the foothills'
Area: 'Plains'
Vnum: 311  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on the long, narrow path through the foothills.
To your east you see a T-intersection and to the west the path
continues far.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 312.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can go to the T-intersection this way.
Door: 3.  To: 310.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can see the long path through the plains.

<<20>>
```

</details>

### Step 58: `Harnessimp: goto 312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The path intersection [Room 312]
  You are standing on an intersection between 3 paths.
To the west you can follow a long, narrow path through the foothills.
To the north a wide path leads to the Village of Ofcol and an
ancient path leads towards the south.

<<20>>
```

</details>

### Step 59: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The path intersection [Room 312]
  You are standing on an intersection between 3 paths.
To the west you can follow a long, narrow path through the foothills.
To the north a wide path leads to the Village of Ofcol and an
ancient path leads towards the south.

<<20>>
```

</details>

### Step 60: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 312:
North - Too dark to tell (room 313)
South - Too dark to tell (room 332)
West  - Too dark to tell (room 311)

<<20>>
```

</details>

### Step 61: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The path intersection'
Area: 'Plains'
Vnum: 312  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on an intersection between 3 paths.
To the west you can follow a long, narrow path through the foothills.
To the north a wide path leads to the Village of Ofcol and an
ancient path leads towards the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 313.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The wide road to Ofcol runs here.
Door: 2.  To: 332.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Here is a partially hidden, ancient looking path.
Door: 3.  To: 311.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can see the long narrow path running through the foothills.

<<20>>
```

</details>

### Step 62: `Harnessimp: goto 313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Road to Ofcol [Room 313]
  You are walking on a wide road with trail marks on it.  To the north
you see the village of Ofcol and to the south there is the T intersection.
You can enter the foothills west.  The foothills to your east are too
steep to climb.

<<20>>
```

</details>

### Step 63: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Road to Ofcol [Room 313]
  You are walking on a wide road with trail marks on it.  To the north
you see the village of Ofcol and to the south there is the T intersection.
You can enter the foothills west.  The foothills to your east are too
steep to climb.

<<20>>
```

</details>

### Step 64: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 313:
North - Too dark to tell (room 314)
South - Too dark to tell (room 312)
West  - Too dark to tell (room 327)

<<20>>
```

</details>

### Step 65: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Road to Ofcol'
Area: 'Plains'
Vnum: 313  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on a wide road with trail marks on it.  To the north
you see the village of Ofcol and to the south there is the T intersection.
You can enter the foothills west.  The foothills to your east are too
steep to climb.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 314.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The road continues towards Ofcol.
Door: 2.  To: 312.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can see the T-intersection in the souther direction.
Door: 3.  To: 327.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You think you can climb these foothills.

<<20>>
```

</details>

### Step 66: `Harnessimp: goto 314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside Ofcol [Room 314]
  You are standing outside the village of Ofcol.
The village looks very small, but still a nice and safe place to stay.
You may enter the city to the north or journey towards the
T-intersection in the southern direction.

<<20>>
```

</details>

### Step 67: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside Ofcol [Room 314]
  You are standing outside the village of Ofcol.
The village looks very small, but still a nice and safe place to stay.
You may enter the city to the north or journey towards the
T-intersection in the southern direction.

<<20>>
```

</details>

### Step 68: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 314:
North - Village street (room 5550)
South - Too dark to tell (room 313)

<<20>>
```

</details>

### Step 69: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Outside Ofcol'
Area: 'Plains'
Vnum: 314  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing outside the village of Ofcol.
The village looks very small, but still a nice and safe place to stay.
You may enter the city to the north or journey towards the
T-intersection in the southern direction.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5550.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You notice a sign saying : Stranger we welcome you to the
                           peaceful city of Ofcol.
Door: 2.  To: 313.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Here you see the road go towards the intersection.

<<20>>
```

</details>

### Step 70: `Harnessimp: goto 315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Gallow hill [Room 315]
  You walk in the grassy plains. On this little hill you can see
two gallows, with rotting human tissue hanging from the ropes.
There is a sign here.

<<20>>
```

</details>

### Step 71: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Gallow hill [Room 315]
  You walk in the grassy plains. On this little hill you can see
two gallows, with rotting human tissue hanging from the ropes.
There is a sign here.

<<20>>
```

</details>

### Step 72: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 315:
North - Too dark to tell (room 320)
East  - Too dark to tell (room 303)
South - Too dark to tell (room 300)
West  - Too dark to tell (room 318)

<<20>>
```

</details>

### Step 73: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Gallow hill'
Area: 'Plains'
Vnum: 315  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains. On this little hill you can see
two gallows, with rotting human tissue hanging from the ropes.
There is a sign here.
Extra description keywords: 'sign'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the north.
Door: 1.  To: 303.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you can see a small path in the plains.
Door: 2.  To: 300.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south you can see a small path in the plains.
Door: 3.  To: 318.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the west.

<<20>>
```

</details>

### Step 74: `Harnessimp: goto 316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 316]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
     A bunch of pretty wild flowers is here.

<<20>>
```

</details>

### Step 75: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 316]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
     A bunch of pretty wild flowers is here.

<<20>>
```

</details>

### Step 76: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 316:
North - Too dark to tell (room 318)
East  - Too dark to tell (room 300)

<<20>>
```

</details>

### Step 77: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 316  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
Characters: harnessimp.
Objects:    wild.
Door: 0.  To: 318.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the north.
Door: 1.  To: 300.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: When you look to the east you notice at small path.

<<20>>
```

</details>

### Step 78: `Harnessimp: goto 317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 317]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible. City of Midgaard is to the south but so are some
VERY steep slopes.

<<20>>
```

</details>

### Step 79: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 317]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible. City of Midgaard is to the south but so are some
VERY steep slopes.

<<20>>
```

</details>

### Step 80: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 317:
East  - Too dark to tell (room 338)
South - Too dark to tell (room 345)
West  - Too dark to tell (room 303)

<<20>>
```

</details>

### Step 81: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 317  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible. City of Midgaard is to the south but so are some
VERY steep slopes.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 338.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the east.
Door: 2.  To: 345.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Some VERY steep slopes prevent you from going this way, it might kill you.
Door: 3.  To: 303.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A small path is running through the plains.

<<20>>
```

</details>

### Step 82: `Harnessimp: goto 318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 318]
  You walk in the beautiful grassy plains. The wind is strong and rough.
Far to the north you can see the foothills and further on mountain peaks
are visible.
A cute rabbit is here.

<<20>>
```

</details>

### Step 83: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 318]
  You walk in the beautiful grassy plains. The wind is strong and rough.
Far to the north you can see the foothills and further on mountain peaks
are visible.
A cute rabbit is here.

<<20>>
```

</details>

### Step 84: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 318:
North - Too dark to tell (room 319)
East  - Too dark to tell (room 315)
South - Too dark to tell (room 316)

<<20>>
```

</details>

### Step 85: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 318  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the beautiful grassy plains. The wind is strong and rough.
Far to the north you can see the foothills and further on mountain peaks
are visible.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 319.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the north.
Door: 1.  To: 315.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the east.
Door: 2.  To: 316.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the south.

<<20>>
```

</details>

### Step 86: `Harnessimp: look rabbit`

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

### Step 87: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle rabbit
Vnum: 309  Format: new  Race: rabbit  Group: 0  Sex: none  Room: 318
Count: 5  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 13/13  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cute rabbit
Long  description: A cute rabbit is here.

<<20>>
```

</details>

### Step 88: `Harnessimp: goto 319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 319]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. To the north you can see the foothills and just behind
mountain peaks are visible.
     Some black gyvel is lying here, dark green with black leaves and tiny
blood red flowers.

<<20>>
```

</details>

### Step 89: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 319]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. To the north you can see the foothills and just behind
mountain peaks are visible.
     Some black gyvel is lying here, dark green with black leaves and tiny
blood red flowers.

<<20>>
```

</details>

### Step 90: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 319:
North - Too dark to tell (room 330)
East  - Too dark to tell (room 320)
South - Too dark to tell (room 318)

<<20>>
```

</details>

### Step 91: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 319  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. To the north you can see the foothills and just behind
mountain peaks are visible.
Characters: harnessimp.
Objects:    herbs.
Door: 0.  To: 330.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the north, the plains extend into small foothills, behind a small hill
you notice something ...
Door: 1.  To: 320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the east.
Door: 2.  To: 318.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the south.

<<20>>
```

</details>

### Step 92: `Harnessimp: goto 320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 320]
  You walk in some grassy plains. The wind is strong and rough. To the
north you can see the foothills and further on mountain peaks are visible.

<<20>>
```

</details>

### Step 93: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 320]
  You walk in some grassy plains. The wind is strong and rough. To the
north you can see the foothills and further on mountain peaks are visible.

<<20>>
```

</details>

### Step 94: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 320:
North - Too dark to tell (room 322)
East  - Too dark to tell (room 305)
South - Too dark to tell (room 315)
West  - Too dark to tell (room 319)

<<20>>
```

</details>

### Step 95: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 320  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in some grassy plains. The wind is strong and rough. To the
north you can see the foothills and further on mountain peaks are visible.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 322.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend into small foothills to the north.
Door: 1.  To: 305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: East of here you see a winding path in the plains.
Door: 2.  To: 315.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the south.
Door: 3.  To: 319.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the west.

<<20>>
```

</details>

### Step 96: `Harnessimp: goto 321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 321]
  You walk in the grassy plains. The wind is fairly strong.

<<20>>
```

</details>

### Step 97: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 321]
  You walk in the grassy plains. The wind is fairly strong.

<<20>>
```

</details>

### Step 98: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 321:
South - Too dark to tell (room 338)
West  - Too dark to tell (room 305)

<<20>>
```

</details>

### Step 99: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 321  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains. The wind is fairly strong.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 338.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the south.
Door: 3.  To: 305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A small path is running through the plains.

<<20>>
```

</details>

### Step 100: `Harnessimp: goto 322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grassy foothills [Room 322]
  You walk in the grassy foothills north of the plains. The wind is rough.
To the north you can see foothills and just behind them mountain peaks
are visible.

<<20>>
```

</details>

### Step 101: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grassy foothills [Room 322]
  You walk in the grassy foothills north of the plains. The wind is rough.
To the north you can see foothills and just behind them mountain peaks
are visible.

<<20>>
```

</details>

### Step 102: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 322:
North - Too dark to tell (room 324)
South - Too dark to tell (room 320)
West  - Too dark to tell (room 330)

<<20>>
```

</details>

### Step 103: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Grassy foothills'
Area: 'Plains'
Vnum: 322  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy foothills north of the plains. The wind is rough.
To the north you can see foothills and just behind them mountain peaks
are visible.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 324.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small foothills extend into foothills far to the north.
Door: 2.  To: 320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small foothills extend into plains far to the south.
Door: 3.  To: 330.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small foothills extend far to the west.

<<20>>
```

</details>

### Step 104: `Harnessimp: goto 323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 323]
  You walk in the steep foothills. It is rather hard to move here.
To the north you can see a grassy valley with wildflowers.
     A bunch of pretty wild flowers is here.
Aruncus the Druid is walking around here, searching for herbs.

<<20>>
```

</details>

### Step 105: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 323]
  You walk in the steep foothills. It is rather hard to move here.
To the north you can see a grassy valley with wildflowers.
     A bunch of pretty wild flowers is here.
Aruncus the Druid is walking around here, searching for herbs.

<<20>>
```

</details>

### Step 106: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 323:
North - Too dark to tell (room 7800)
East  - Too dark to tell (room 324)
South - Too dark to tell (room 330)

<<20>>
```

</details>

### Step 107: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The steep foothills'
Area: 'Plains'
Vnum: 323  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the steep foothills. It is rather hard to move here.
To the north you can see a grassy valley with wildflowers.
Characters: harnessimp oldstyle.
Objects:    wild.
Door: 0.  To: 7800.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a path toward the valley.
Door: 1.  To: 324.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the east.
Door: 2.  To: 330.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: On the horizon you can see the City of Midgaard.

<<20>>
```

</details>

### Step 108: `Harnessimp: look druid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Aruncus is a tall, skinny druid with a face marked by nature.
He seems to be in peace with himself and his surroundings.
Aruncus the Druid is in excellent condition.

Aruncus the Druid is using:
<worn around neck>  a strange amulet
<held>              a druish staff

<<20>>
```

</details>

### Step 109: `Harnessimp: stat mob druid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle druid Aruncus
Vnum: 300  Format: new  Race: human  Group: 0  Sex: male  Room: 323
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 183/183  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 13  Class: mobile  Align: -500  Gold: 0  Silver: 36  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 80
Hit: 0  Dam: 4  Saves: 5  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 7
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Aruncus the Druid
Long  description: Aruncus the Druid is walking around here, searching for herbs.

<<20>>
```

</details>

### Step 110: `Harnessimp: goto 324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 324]
  You are walking in the steep foothills. It is rather hard to move here.
To the north you can see the mountains towering over you.  Pine trees
grow here.
A cute rabbit is here.

<<20>>
```

</details>

### Step 111: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 324]
  You are walking in the steep foothills. It is rather hard to move here.
To the north you can see the mountains towering over you.  Pine trees
grow here.
A cute rabbit is here.

<<20>>
```

</details>

### Step 112: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 324:
North - Too dark to tell (room 901)
East  - Too dark to tell (room 325)
South - Too dark to tell (room 322)
West  - Too dark to tell (room 323)

<<20>>
```

</details>

### Step 113: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The steep foothills'
Area: 'Plains'
Vnum: 324  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking in the steep foothills. It is rather hard to move here.
To the north you can see the mountains towering over you.  Pine trees
grow here.
Extra description keywords: 'mountains pine tree trees pines'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 901.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues up the mountain.
Door: 1.  To: 325.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the east.
Door: 2.  To: 322.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend downwards to the south. In the horizon you can
see the City Of Midgaard.
Door: 3.  To: 323.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the west.

<<20>>
```

</details>

### Step 114: `Harnessimp: look rabbit`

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

### Step 115: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle rabbit
Vnum: 309  Format: new  Race: rabbit  Group: 0  Sex: none  Room: 324
Count: 5  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 16/16  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cute rabbit
Long  description: A cute rabbit is here.

<<20>>
```

</details>

### Step 116: `Harnessimp: goto 325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 325]
  You are walking in the steep foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.

<<20>>
```

</details>

### Step 117: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The steep foothills [Room 325]
  You are walking in the steep foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.

<<20>>
```

</details>

### Step 118: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 325:
East  - Too dark to tell (room 326)
West  - Too dark to tell (room 324)

<<20>>
```

</details>

### Step 119: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The steep foothills'
Area: 'Plains'
Vnum: 325  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking in the steep foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 326.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend into smaller hills far to the east.
Door: 3.  To: 324.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the west.

<<20>>
```

</details>

### Step 120: `Harnessimp: goto 326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The pool in the foothills [Room 326]
  You are standing by a pool in the small foothills. It is clear and cold.
A steep slope rises up into the foothills to the north. Behind them ...
the mountains.

<<20>>
```

</details>

### Step 121: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The pool in the foothills [Room 326]
  You are standing by a pool in the small foothills. It is clear and cold.
A steep slope rises up into the foothills to the north. Behind them ...
the mountains.

<<20>>
```

</details>

### Step 122: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 326:
East  - Too dark to tell (room 309)
South - Too dark to tell (room 306)
West  - Too dark to tell (room 325)

<<20>>
```

</details>

### Step 123: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The pool in the foothills'
Area: 'Plains'
Vnum: 326  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing by a pool in the small foothills. It is clear and cold.
A steep slope rises up into the foothills to the north. Behind them ...
the mountains.
Extra description keywords: 'pool'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you notice a small path in the foothills.
Door: 2.  To: 306.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south a path winds its way south into the plains.
Door: 3.  To: 325.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the west.

<<20>>
```

</details>

### Step 124: `Harnessimp: goto 327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foothills [Room 327]
  You are walking in some foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.
     Some herbs are lying here, small green leaves and tiny pink flowers.

<<20>>
```

</details>

### Step 125: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foothills [Room 327]
  You are walking in some foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.
     Some herbs are lying here, small green leaves and tiny pink flowers.

<<20>>
```

</details>

### Step 126: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 327:
East  - Too dark to tell (room 313)
South - Too dark to tell (room 310)

<<20>>
```

</details>

### Step 127: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The foothills'
Area: 'Plains'
Vnum: 327  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking in some foothills. It is rather hard to move here.
Further to the north you can see the mountains towering over you.
Several pinetrees grow here.
Characters: harnessimp.
Objects:    herbs.
Door: 1.  To: 313.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you notice a small path in the foothills.
Door: 2.  To: 310.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south a steep slope runs down to a small path in the foothills.

<<20>>
```

</details>

### Step 128: `Harnessimp: goto 330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In front of hut in foothills [Room 330]
  You are standing in the foothills. To the west, well hidden among the small
foothills and pines, you see a small hut. To the north you can see
the foothills, and some pineforrest. Further on mountain peaks are visible.

<<20>>
```

</details>

### Step 129: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In front of hut in foothills [Room 330]
  You are standing in the foothills. To the west, well hidden among the small
foothills and pines, you see a small hut. To the north you can see
the foothills, and some pineforrest. Further on mountain peaks are visible.

<<20>>
```

</details>

### Step 130: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 330:
North - Too dark to tell (room 323)
East  - Too dark to tell (room 322)
South - Too dark to tell (room 319)
West  - Hermit's hut (room 331)

<<20>>
```

</details>

### Step 131: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In front of hut in foothills'
Area: 'Plains'
Vnum: 330  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the foothills. To the west, well hidden among the small
foothills and pines, you see a small hut. To the north you can see
the foothills, and some pineforrest. Further on mountain peaks are visible.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 323.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The steep foothills seems hard to climb
Door: 1.  To: 322.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The foothills extend far to the east.
Door: 2.  To: 319.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south the foothills extend into plains far to the south.
Door: 3.  To: 331.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: You see a small crumbled hut here, must be a hermit living here.

<<20>>
```

</details>

### Step 132: `Harnessimp: goto 331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Hermit's hut [Room 331]
  You are inside the hermit's hut. It is rather old, but serves it purpose.
It keeps its habitant from the rough winds and dangerous beasts of the
plains and foothills. There is a small fireplace here.
     You see a deliciously looking rabbit roast.
Sorbus the Hermit is sitting here, roasting a rabbit.

<<20>>
```

</details>

### Step 133: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Hermit's hut [Room 331]
  You are inside the hermit's hut. It is rather old, but serves it purpose.
It keeps its habitant from the rough winds and dangerous beasts of the
plains and foothills. There is a small fireplace here.
     You see a deliciously looking rabbit roast.
Sorbus the Hermit is sitting here, roasting a rabbit.

<<20>>
```

</details>

### Step 134: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 331:
East  - Too dark to tell (room 330)

<<20>>
```

</details>

### Step 135: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Hermit's hut'
Area: 'Plains'
Vnum: 331  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are inside the hermit's hut. It is rather old, but serves it purpose.
It keeps its habitant from the rough winds and dangerous beasts of the
plains and foothills. There is a small fireplace here.
Extra description keywords: 'fireplace'.
Characters: harnessimp oldstyle.
Objects:    rabbit.
Door: 1.  To: 330.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: Through the door you can see the foothills.

<<20>>
```

</details>

### Step 136: `Harnessimp: look hermit`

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

### Step 137: `Harnessimp: stat mob hermit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle hermit sorbus
Vnum: 301  Format: new  Race: human  Group: 0  Sex: male  Room: 331
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 50/50  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: Sorbus the Hermit
Long  description: Sorbus the Hermit is sitting here, roasting a rabbit.

<<20>>
```

</details>

### Step 138: `Harnessimp: goto 332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The ancient path [Room 332]
  You are moving on an ancient path. The path is slightly covered with
leaves and twitches.
To the north you can see the T-crossing and the path continues south.

<<20>>
```

</details>

### Step 139: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The ancient path [Room 332]
  You are moving on an ancient path. The path is slightly covered with
leaves and twitches.
To the north you can see the T-crossing and the path continues south.

<<20>>
```

</details>

### Step 140: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 332:
North - Too dark to tell (room 312)
South - Too dark to tell (room 333)

<<20>>
```

</details>

### Step 141: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The ancient path'
Area: 'Plains'
Vnum: 332  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are moving on an ancient path. The path is slightly covered with
leaves and twitches.
To the north you can see the T-crossing and the path continues south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 312.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: As you look to the north you see a T-intersection.
Door: 2.  To: 333.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The ancient path continues through the plains.

<<20>>
```

</details>

### Step 142: `Harnessimp: goto 333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ancient path [Room 333]
  You are standing on the ancient path which runs north and south.
The path is hardly visible here.

<<20>>
```

</details>

### Step 143: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ancient path [Room 333]
  You are standing on the ancient path which runs north and south.
The path is hardly visible here.

<<20>>
```

</details>

### Step 144: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 333:
North - Too dark to tell (room 332)
South - Too dark to tell (room 334)

<<20>>
```

</details>

### Step 145: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The ancient path'
Area: 'Plains'
Vnum: 333  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the ancient path which runs north and south.
The path is hardly visible here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 332.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the ancient path.
Door: 2.  To: 334.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You trace the path carefully and see no immediate dangers.

<<20>>
```

</details>

### Step 146: `Harnessimp: goto 334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The ancient path [Room 334]
  You are standing on the ancient path which runs north and south.
The path is hardly visible here.
A cute rabbit is here.

<<20>>
```

</details>

### Step 147: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The ancient path [Room 334]
  You are standing on the ancient path which runs north and south.
The path is hardly visible here.
A cute rabbit is here.

<<20>>
```

</details>

### Step 148: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 334:
North - Too dark to tell (room 333)
South - Too dark to tell (room 335)

<<20>>
```

</details>

### Step 149: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The ancient path'
Area: 'Plains'
Vnum: 334  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the ancient path which runs north and south.
The path is hardly visible here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 333.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the ancient path.
Door: 2.  To: 335.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You trace the path carefully and see no immediate dangers.

<<20>>
```

</details>

### Step 150: `Harnessimp: look rabbit`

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

### Step 151: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle rabbit
Vnum: 309  Format: new  Race: rabbit  Group: 0  Sex: none  Room: 334
Count: 5  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 13/13  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cute rabbit
Long  description: A cute rabbit is here.

<<20>>
```

</details>

### Step 152: `Harnessimp: goto 335`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ancient path [Room 335]
  The path runs north and east from here.  You notice some markers placed
along the side of the path.

<<20>>
```

</details>

### Step 153: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ancient path [Room 335]
  The path runs north and east from here.  You notice some markers placed
along the side of the path.

<<20>>
```

</details>

### Step 154: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 335:
North - Too dark to tell (room 334)
East  - Too dark to tell (room 336)

<<20>>
```

</details>

### Step 155: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The ancient path'
Area: 'Plains'
Vnum: 335  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The path runs north and east from here.  You notice some markers placed
along the side of the path.
Extra description keywords: 'markers'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 334.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the ancient path winding its way north from here. Looks safe.
Door: 1.  To: 336.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Further ahead you see a bridge over a small creak.

<<20>>
```

</details>

### Step 156: `Harnessimp: goto 336`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wooden bridge [Room 336]
  You have stepped upon a wooden bridge. It looks old but safe to cross.
It is made of a wood you haven't seen before.

<<20>>
```

</details>

### Step 157: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wooden bridge [Room 336]
  You have stepped upon a wooden bridge. It looks old but safe to cross.
It is made of a wood you haven't seen before.

<<20>>
```

</details>

### Step 158: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 336:
East  - Too dark to tell (room 337)
West  - Too dark to tell (room 335)

<<20>>
```

</details>

### Step 159: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The wooden bridge'
Area: 'Plains'
Vnum: 336  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have stepped upon a wooden bridge. It looks old but safe to cross.
It is made of a wood you haven't seen before.
Extra description keywords: 'rock formation formations'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 337.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues, further ahead you notice some rock formations.
Door: 3.  To: 335.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The ancient path leads west and turns north further ahead.

<<20>>
```

</details>

### Step 160: `Harnessimp: goto 337`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The ancient path [Room 337]
  You find yourself located between the bridge and the rock formations.
As you approach the formations you begin to realize the true size of
them, about 15 feet tall and almost perfect rectangular shape.
You feel impressed with the awesome sight.

<<20>>
```

</details>

### Step 161: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The ancient path [Room 337]
  You find yourself located between the bridge and the rock formations.
As you approach the formations you begin to realize the true size of
them, about 15 feet tall and almost perfect rectangular shape.
You feel impressed with the awesome sight.

<<20>>
```

</details>

### Step 162: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 337:
East  - Too dark to tell (room 339)
West  - Too dark to tell (room 336)

<<20>>
```

</details>

### Step 163: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The ancient path'
Area: 'Plains'
Vnum: 337  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself located between the bridge and the rock formations.
As you approach the formations you begin to realize the true size of
them, about 15 feet tall and almost perfect rectangular shape.
You feel impressed with the awesome sight.
Extra description keywords: 'rock formation formations'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 339.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east you enter the ring of stones. You wonder if it's safe.
Door: 3.  To: 336.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west the ancient path leads across the wooden bridge.

<<20>>
```

</details>

### Step 164: `Harnessimp: goto 338`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 338]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
     A bunch of pretty wild flowers is here.

<<20>>
```

</details>

### Step 165: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Grassy plains [Room 338]
  You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
     A bunch of pretty wild flowers is here.

<<20>>
```

</details>

### Step 166: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 338:
North - Too dark to tell (room 321)
West  - Too dark to tell (room 317)

<<20>>
```

</details>

### Step 167: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Grassy plains'
Area: 'Plains'
Vnum: 338  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You walk in the grassy plains among the herbs which grow here. The wind is
strong and rough. Far to the north you can see the foothills and further on
mountain peaks are visible.
Characters: harnessimp.
Objects:    wild.
Door: 0.  To: 321.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the north.
Door: 3.  To: 317.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The plains extend far to the east.

<<20>>
```

</details>

### Step 168: `Harnessimp: goto 339`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Stones of G'harne [Room 339]
  You are in the center of 7, 15 ft tall monolith like black stones.
In the center of the ring formed by the monolith you can't help
noticing a big sacrifice altar. The ground is covered with dirt, but the
altar shows no sign of such. West of here is the ancient path.

<<20>>
```

</details>

### Step 169: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Stones of G'harne [Room 339]
  You are in the center of 7, 15 ft tall monolith like black stones.
In the center of the ring formed by the monolith you can't help
noticing a big sacrifice altar. The ground is covered with dirt, but the
altar shows no sign of such. West of here is the ancient path.

<<20>>
```

</details>

### Step 170: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 339:
West  - Too dark to tell (room 337)
Down  - Too dark to tell (room 340)

<<20>>
```

</details>

### Step 171: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Stones of G'harne'
Area: 'Plains'
Vnum: 339  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in the center of 7, 15 ft tall monolith like black stones.
In the center of the ring formed by the monolith you can't help
noticing a big sacrifice altar. The ground is covered with dirt, but the
altar shows no sign of such. West of here is the ancient path.
Extra description keywords: 'stones g'harne monolith altar sacrifice death rituals worms engraving picture'.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 337.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the ancient path and the wooden bridge here.
Door: 5.  To: 340.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tunnel down there.

<<20>>
```

</details>

### Step 172: `Harnessimp: goto 340`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 340]
  You are standing in a gloomy tunnel leading south and west, right under
the altar of G'harne.  The walls are covered with a smelly slime and small
rotting pieces of a meat like substance, fills the air with an unbearable
stench.  You might be able to force your way up into fresh air from here.

<<20>>
```

</details>

### Step 173: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 340]
  You are standing in a gloomy tunnel leading south and west, right under
the altar of G'harne.  The walls are covered with a smelly slime and small
rotting pieces of a meat like substance, fills the air with an unbearable
stench.  You might be able to force your way up into fresh air from here.

<<20>>
```

</details>

### Step 174: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 340:
South - Too dark to tell (room 341)
West  - Too dark to tell (room 342)
Up    - Too dark to tell (room 339)

<<20>>
```

</details>

### Step 175: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Dark smelly tunnels'
Area: 'Plains'
Vnum: 340  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 265.
Description:
You are standing in a gloomy tunnel leading south and west, right under
the altar of G'harne.  The walls are covered with a smelly slime and small
rotting pieces of a meat like substance, fills the air with an unbearable
stench.  You might be able to force your way up into fresh air from here.
Extra description keywords: 'meat rotting slime substance'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 341.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 342.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 339.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You welcome the sight of fresh air.

<<20>>
```

</details>

### Step 176: `Harnessimp: goto 341`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dead end of tunnel [Room 341]
  The tunnel comes to an abrupt end here. It simply looks like it
hasn't been excavated further.  North of here the tunnel makes a turn east.

<<20>>
```

</details>

### Step 177: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dead end of tunnel [Room 341]
  The tunnel comes to an abrupt end here. It simply looks like it
hasn't been excavated further.  North of here the tunnel makes a turn east.

<<20>>
```

</details>

### Step 178: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 341:
North - Too dark to tell (room 340)

<<20>>
```

</details>

### Step 179: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Dead end of tunnel'
Area: 'Plains'
Vnum: 341  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 265.
Description:
The tunnel comes to an abrupt end here. It simply looks like it
hasn't been excavated further.  North of here the tunnel makes a turn east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 340.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 180: `Harnessimp: goto 342`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 342]
  You are standing in a gloomy tunnel leading east and west.
The walls are covered with a smelly slime and small rotting pieces of a
meat like substance, fills the air with an unbearable stench.

<<20>>
```

</details>

### Step 181: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 342]
  You are standing in a gloomy tunnel leading east and west.
The walls are covered with a smelly slime and small rotting pieces of a
meat like substance, fills the air with an unbearable stench.

<<20>>
```

</details>

### Step 182: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 342:
East  - Too dark to tell (room 340)
West  - Dark smelly tunnels (room 343)

<<20>>
```

</details>

### Step 183: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Dark smelly tunnels'
Area: 'Plains'
Vnum: 342  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 265.
Description:
You are standing in a gloomy tunnel leading east and west.
The walls are covered with a smelly slime and small rotting pieces of a
meat like substance, fills the air with an unbearable stench.
Extra description keywords: 'meat rotting slime substance'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 340.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The tunnel continues in this direction.
Door: 3.  To: 343.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The tunnel continues in this direction.

<<20>>
```

</details>

### Step 184: `Harnessimp: goto 343`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 343]
  You are standing in a small smelly tunnel under the plains.
The smell is growing stronger to the west, so is the density of the
slime and other undeterminable substances ...

<<20>>
```

</details>

### Step 185: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark smelly tunnels [Room 343]
  You are standing in a small smelly tunnel under the plains.
The smell is growing stronger to the west, so is the density of the
slime and other undeterminable substances ...

<<20>>
```

</details>

### Step 186: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 343:
East  - Too dark to tell (room 342)
West  - Too dark to tell (room 344)

<<20>>
```

</details>

### Step 187: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Dark smelly tunnels'
Area: 'Plains'
Vnum: 343  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 256.
Description:
You are standing in a small smelly tunnel under the plains.
The smell is growing stronger to the west, so is the density of the
slime and other undeterminable substances ...
Extra description keywords: 'slime substance'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 342.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The unbearable stench is less intensive in this direction.
Door: 3.  To: 344.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The tunnel seems to extend into some kind of cave.

<<20>>
```

</details>

### Step 188: `Harnessimp: goto 344`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Hall of G'harne [Room 344]
  You stand in the hall of G'harne. The walls are dressed with strange
carving, symbolizing human sacrifice and people worshipping giant worms.
Disgusting slime and gore are also very dominant in your view of this room.
Shudde-M'ell the Giant worm of G'harne is guarding his treasure.

<<20>>
```

</details>

### Step 189: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Hall of G'harne [Room 344]
  You stand in the hall of G'harne. The walls are dressed with strange
carving, symbolizing human sacrifice and people worshipping giant worms.
Disgusting slime and gore are also very dominant in your view of this room.
Shudde-M'ell the Giant worm of G'harne is guarding his treasure.

<<20>>
```

</details>

### Step 190: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 344:
East  - Dark smelly tunnels (room 343)

<<20>>
```

</details>

### Step 191: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Hall of G'harne'
Area: 'Plains'
Vnum: 344  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 265.
Description:
You stand in the hall of G'harne. The walls are dressed with strange
carving, symbolizing human sacrifice and people worshipping giant worms.
Disgusting slime and gore are also very dominant in your view of this room.
Extra description keywords: 'slime gore'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 343.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: It looks like a good idea just to run in this direction.

<<20>>
```

</details>

### Step 192: `Harnessimp: look worm`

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

### Step 193: `Harnessimp: stat mob worm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle worm Shudde-M'ell
Vnum: 305  Format: new  Race: human  Group: 0  Sex: male  Room: 344
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 522/522  Mana: 172/172  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 8  Silver: 96  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 40
Hit: 2  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 4
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Shudde-M'ell
Long  description: Shudde-M'ell the Giant worm of G'harne is guarding his treasure.

<<20>>
```

</details>

### Step 194: `Harnessimp: goto 345`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Steep slope [Room 345]
  You try to climb down the slope.
>
You slip!
You fall and tumble.
You hit your head HARD.
You die.

You've fallen, and you can't get up!

<<20>>
```

</details>

### Step 195: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Steep slope [Room 345]
  You try to climb down the slope.
>
You slip!
You fall and tumble.
You hit your head HARD.
You die.

You've fallen, and you can't get up!

<<20>>
```

</details>

### Step 196: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 345:
None.

<<20>>
```

</details>

### Step 197: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Steep slope'
Area: 'Plains'
Vnum: 345  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You try to climb down the slope.
>
You slip!
You fall and tumble.
You hit your head HARD.
You die.

You've fallen, and you can't get up!
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 198: `Harnessimp: rngstat`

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

### Step 199: `Harnessimp: rngseed 9005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 200: `Harnessimp: goto 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The edge of the forest [Room 6000]
  You are standing at the eastern edge of a big forest.  To the east is the West
Gate of Midgaard and to the west is a narrow trail, leading in through the
forest.  A dimly lit path leads north.

<<20>>
```

</details>

### Step 201: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The edge of the forest [Room 6000]
  You are standing at the eastern edge of a big forest.  To the east is the West
Gate of Midgaard and to the west is a narrow trail, leading in through the
forest.  A dimly lit path leads north.

<<20>>
```

</details>

### Step 202: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6000:
North - Too dark to tell (room 1100)
East  - Outside the West Gate of Midgaard (room 3052)
West  - Too dark to tell (room 6001)

<<20>>
```

</details>

### Step 203: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The edge of the forest'
Area: 'Haon Dor'
Vnum: 6000  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are standing at the eastern edge of a big forest.  To the east is the West
Gate of Midgaard and to the west is a narrow trail, leading in through the
forest.  A dimly lit path leads north.
Extra description keywords: 'trail tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1100.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a dimly lit path.
Door: 1.  To: 3052.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the West Gate of the City of Midgaard.
Door: 3.  To: 6001.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the narrow forest trail winding westwards in between the trees.

<<20>>
```

</details>

### Step 204: `Harnessimp: goto 6001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail through the light forest [Room 6001]
  You are on a trail leading through the forest.  To the east is the forest edge
and to the west, the trail leads further into the forest.

<<20>>
```

</details>

### Step 205: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail through the light forest [Room 6001]
  You are on a trail leading through the forest.  To the east is the forest edge
and to the west, the trail leads further into the forest.

<<20>>
```

</details>

### Step 206: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6001:
East  - Too dark to tell (room 6000)
West  - Too dark to tell (room 6002)

<<20>>
```

</details>

### Step 207: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail through the light forest'
Area: 'Haon Dor'
Vnum: 6001  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a trail leading through the forest.  To the east is the forest edge
and to the west, the trail leads further into the forest.
Extra description keywords: 'trail tree trees birds insects animals'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6000.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trail continues eastwards out of the forest.
Door: 3.  To: 6002.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the narrow forest trail winding westwards in between the trees.

<<20>>
```

</details>

### Step 208: `Harnessimp: goto 6002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail through the light forest [Room 6002]
  You are on a narrow trail leading east and west through the forest.  To the
west, the forest gradually becomes more dense.  A small forest path leads
south.

<<20>>
```

</details>

### Step 209: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail through the light forest [Room 6002]
  You are on a narrow trail leading east and west through the forest.  To the
west, the forest gradually becomes more dense.  A small forest path leads
south.

<<20>>
```

</details>

### Step 210: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6002:
East  - Too dark to tell (room 6001)
South - Too dark to tell (room 6011)
West  - Too dark to tell (room 6003)

<<20>>
```

</details>

### Step 211: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A trail through the light forest'
Area: 'Haon Dor'
Vnum: 6002  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a narrow trail leading east and west through the forest.  To the
west, the forest gradually becomes more dense.  A small forest path leads
south.
Extra description keywords: 'path paths trail tree trees'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6001.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trail continues eastwards through the young trees.
Door: 2.  To: 6011.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the young trees.
Door: 3.  To: 6003.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the narrow forest trail winding westwards into the dense forest.

<<20>>
```

</details>

### Step 212: `Harnessimp: goto 6003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail through the dense forest [Room 6003]
  You are on a trail leading east and west through the dense forest.  To the
east, the forest gradually seems to become lighter.

<<20>>
```

</details>

### Step 213: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail through the dense forest [Room 6003]
  You are on a trail leading east and west through the dense forest.  To the
east, the forest gradually seems to become lighter.

<<20>>
```

</details>

### Step 214: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6003:
East  - Too dark to tell (room 6002)
West  - Too dark to tell (room 6004)

<<20>>
```

</details>

### Step 215: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail through the dense forest'
Area: 'Haon Dor'
Vnum: 6003  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a trail leading east and west through the dense forest.  To the
east, the forest gradually seems to become lighter.
Extra description keywords: 'trail tree trees'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6002.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trail continues eastwards to the younger part of the forest.
Door: 3.  To: 6004.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the narrow trail winding westwards through the dense forest.

<<20>>
```

</details>

### Step 216: `Harnessimp: goto 6004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail through the dense forest [Room 6004]
  You are on a trail leading east and west through the dense forest.  To the
west, the trees are so huge and their crowns so dense that forest remains in
total darkness.  A small path leads south through the trees.

<<20>>
```

</details>

### Step 217: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail through the dense forest [Room 6004]
  You are on a trail leading east and west through the dense forest.  To the
west, the trees are so huge and their crowns so dense that forest remains in
total darkness.  A small path leads south through the trees.

<<20>>
```

</details>

### Step 218: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6004:
East  - Too dark to tell (room 6003)
South - Too dark to tell (room 6005)
West  - Too dark to tell (room 6100)

<<20>>
```

</details>

### Step 219: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A trail through the dense forest'
Area: 'Haon Dor'
Vnum: 6004  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a trail leading east and west through the dense forest.  To the
west, the trees are so huge and their crowns so dense that forest remains in
total darkness.  A small path leads south through the trees.
Extra description keywords: 'path paths trail tree trees'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6003.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trail continues eastwards through the dense forest.
Door: 2.  To: 6005.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.
Door: 3.  To: 6100.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow trail almost seems to disappear between the enormous trunks.

<<20>>
```

</details>

### Step 220: `Harnessimp: goto 6005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6005]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.

<<20>>
```

</details>

### Step 221: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6005]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.

<<20>>
```

</details>

### Step 222: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6005:
North - Too dark to tell (room 6004)
South - Too dark to tell (room 6006)

<<20>>
```

</details>

### Step 223: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6005  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6004.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 2.  To: 6006.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.

<<20>>
```

</details>

### Step 224: `Harnessimp: goto 6006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6006]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and east.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 225: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6006]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and east.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 226: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6006:
North - Too dark to tell (room 6005)
East  - Too dark to tell (room 6007)

<<20>>
```

</details>

### Step 227: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6006  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and east.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:    mushroom.
Door: 0.  To: 6005.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 1.  To: 6007.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.

<<20>>
```

</details>

### Step 228: `Harnessimp: goto 6007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6007]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The forest
gradually lightens to the east.  Paths lead east, west and south.

<<20>>
```

</details>

### Step 229: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6007]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The forest
gradually lightens to the east.  Paths lead east, west and south.

<<20>>
```

</details>

### Step 230: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6007:
East  - Too dark to tell (room 6008)
South - Too dark to tell (room 6012)
West  - Too dark to tell (room 6006)

<<20>>
```

</details>

### Step 231: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'An intersection in the dense forest'
Area: 'Haon Dor'
Vnum: 6007  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The forest
gradually lightens to the east.  Paths lead east, west and south.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6008.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can barely make out a clearing to the east.
Door: 2.  To: 6012.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.
Door: 3.  To: 6006.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 232: `Harnessimp: goto 6008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The forest clearing [Room 6008]
  You are in a clearing in the forest.  Lots of fresh stumps of varying sizes
protrude from the ground and heavy logs are stacked neatly in a big pile
supported by stakes set into the ground.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 233: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The forest clearing [Room 6008]
  You are in a clearing in the forest.  Lots of fresh stumps of varying sizes
protrude from the ground and heavy logs are stacked neatly in a big pile
supported by stakes set into the ground.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 234: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6008:
North - Too dark to tell (room 6011)
East  - Too dark to tell (room 6009)
West  - Too dark to tell (room 6007)

<<20>>
```

</details>

### Step 235: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The forest clearing'
Area: 'Haon Dor'
Vnum: 6008  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a clearing in the forest.  Lots of fresh stumps of varying sizes
protrude from the ground and heavy logs are stacked neatly in a big pile
supported by stakes set into the ground.  Paths lead north, east and west.
Extra description keywords: 'log logs path paths stake stakes stump stumps tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6011.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 1.  To: 6009.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.
Door: 3.  To: 6007.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 236: `Harnessimp: goto 6009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside a small cabin in the forest [Room 6009]
  You are outside a small cabin built entirely from heavy logs.  There is a
wooden door to the north and small paths lead west and south through the trees.
John the Lumberjack is here, looking for some trees to chop down.

<<20>>
```

</details>

### Step 237: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside a small cabin in the forest [Room 6009]
  You are outside a small cabin built entirely from heavy logs.  There is a
wooden door to the north and small paths lead west and south through the trees.
John the Lumberjack is here, looking for some trees to chop down.

<<20>>
```

</details>

### Step 238: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6009:
South - Too dark to tell (room 6014)
West  - Too dark to tell (room 6008)

<<20>>
```

</details>

### Step 239: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Outside a small cabin in the forest'
Area: 'Haon Dor'
Vnum: 6009  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are outside a small cabin built entirely from heavy logs.  There is a
wooden door to the north and small paths lead west and south through the trees.
Extra description keywords: 'cabin logs path paths tree trees'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6010.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: The wooden door is quite sturdy but does not appear to be equipped with a lock.
Door: 2.  To: 6014.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the dense forest.
Door: 3.  To: 6008.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the light forest.

<<20>>
```

</details>

### Step 240: `Harnessimp: look john`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
He is six feet tall and looks quite strong, muscles bulging under his heavy,
chequered shirt.  His features are worn with hard work and his expression is
one of a peaceful man leading a simple life.
John the Lumberjack is in excellent condition.

John the Lumberjack is using:
<worn on torso>     a chequered shirt
<worn on feet>      a pair of leather boots
<wielded>           a lumber axe

<<20>>
```

</details>

### Step 241: `Harnessimp: stat mob john`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle john lumberjack
Vnum: 6000  Format: new  Race: human  Group: 0  Sex: male  Room: 6009
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 81/81  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 350  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 28  bash: 28  slash: 28  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 3  Carry weight: 16
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: John the Lumberjack
Long  description: John the Lumberjack is here, looking for some trees to chop down.

<<20>>
```

</details>

### Step 242: `Harnessimp: goto 6010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Inside the cabin [Room 6010]
  You are inside a small one-room cabin made entirely from heavy logs.  It is
very sparsely furnished, containing only most basic housekeeping equipment,
such as a bed, a chair and a table.
     A water barrel has been left here.
     A wooden chest stands in the corner.
     A fireplace made from stone is set against the east wall.

<<20>>
```

</details>

### Step 243: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Inside the cabin [Room 6010]
  You are inside a small one-room cabin made entirely from heavy logs.  It is
very sparsely furnished, containing only most basic housekeeping equipment,
such as a bed, a chair and a table.
     A water barrel has been left here.
     A wooden chest stands in the corner.
     A fireplace made from stone is set against the east wall.

<<20>>
```

</details>

### Step 244: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6010:
South - Too dark to tell (room 6009)

<<20>>
```

</details>

### Step 245: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Inside the cabin'
Area: 'Haon Dor'
Vnum: 6010  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are inside a small one-room cabin made entirely from heavy logs.  It is
very sparsely furnished, containing only most basic housekeeping equipment,
such as a bed, a chair and a table.
Extra description keywords: 'bed chair table'.
Characters: harnessimp.
Objects:    water chest fireplace.
Door: 2.  To: 6009.  Key: -1.  Exit flags: 1.
Keyword: 'door wooden'.  Description: The wooden door leads south.

<<20>>
```

</details>

### Step 246: `Harnessimp: look in fireplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A fireplace holds:
     a small brass key

<<20>>
```

</details>

### Step 247: `Harnessimp: look in chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 248: `Harnessimp: goto 6011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path through the light forest [Room 6011]
  You are on a small path leading through the forest.  The trees are tall and
slender.  Paths lead north and south.

<<20>>
```

</details>

### Step 249: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path through the light forest [Room 6011]
  You are on a small path leading through the forest.  The trees are tall and
slender.  Paths lead north and south.

<<20>>
```

</details>

### Step 250: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6011:
North - Too dark to tell (room 6002)
South - Too dark to tell (room 6008)

<<20>>
```

</details>

### Step 251: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path through the light forest'
Area: 'Haon Dor'
Vnum: 6011  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the forest.  The trees are tall and
slender.  Paths lead north and south.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6002.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads north through the young trees.
Door: 2.  To: 6008.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads south through the young trees.

<<20>>
```

</details>

### Step 252: `Harnessimp: goto 6012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6012]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest floor in an unreal twilight illumination.  Paths
lead north, east and south.
A cute rabbit is here.

<<20>>
```

</details>

### Step 253: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6012]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest floor in an unreal twilight illumination.  Paths
lead north, east and south.
A cute rabbit is here.

<<20>>
```

</details>

### Step 254: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6012:
North - Too dark to tell (room 6007)
East  - Too dark to tell (room 6013)
South - Too dark to tell (room 6021)

<<20>>
```

</details>

### Step 255: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'An intersection in the dense forest'
Area: 'Haon Dor'
Vnum: 6012  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest floor in an unreal twilight illumination.  Paths
lead north, east and south.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6007.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 1.  To: 6013.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.
Door: 2.  To: 6021.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.

<<20>>
```

</details>

### Step 256: `Harnessimp: look rabbit`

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

### Step 257: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle rabbit
Vnum: 309  Format: new  Race: rabbit  Group: 0  Sex: none  Room: 6012
Count: 5  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 17/17  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cute rabbit
Long  description: A cute rabbit is here.

<<20>>
```

</details>

### Step 258: `Harnessimp: goto 6013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6013]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues east and west.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 259: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6013]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues east and west.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 260: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6013:
East  - Too dark to tell (room 6014)
West  - Too dark to tell (room 6012)

<<20>>
```

</details>

### Step 261: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6013  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues east and west.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:    mushroom.
Door: 1.  To: 6014.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.
Door: 3.  To: 6012.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 262: `Harnessimp: goto 6014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6014]
  You are on a small path leading through the dense forest.  The forest gradually
lightens to the north.  Paths lead north, east and west.
A brown fox is here, looking for some rabbits to chew up.

<<20>>
```

</details>

### Step 263: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
An intersection in the dense forest [Room 6014]
  You are on a small path leading through the dense forest.  The forest gradually
lightens to the north.  Paths lead north, east and west.
A brown fox is here, looking for some rabbits to chew up.

<<20>>
```

</details>

### Step 264: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6014:
North - Too dark to tell (room 6009)
East  - Too dark to tell (room 6015)
West  - Too dark to tell (room 6013)

<<20>>
```

</details>

### Step 265: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'An intersection in the dense forest'
Area: 'Haon Dor'
Vnum: 6014  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The forest gradually
lightens to the north.  Paths lead north, east and west.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6009.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads north to a lighter part of the forest.
Door: 1.  To: 6015.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.
Door: 3.  To: 6013.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 266: `Harnessimp: look fox`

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

### Step 267: `Harnessimp: stat mob fox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle fox
Vnum: 6005  Format: new  Race: fox  Group: 0  Sex: none  Room: 6014
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 28/28  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: -50  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the brown fox
Long  description: A brown fox is here, looking for some rabbits to chew up.

<<20>>
```

</details>

### Step 268: `Harnessimp: goto 6015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6015]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.
A cute rabbit is here.

<<20>>
```

</details>

### Step 269: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6015]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.
A cute rabbit is here.

<<20>>
```

</details>

### Step 270: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6015:
South - Too dark to tell (room 6016)
West  - Too dark to tell (room 6014)

<<20>>
```

</details>

### Step 271: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6015  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 6016.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.
Door: 3.  To: 6014.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 272: `Harnessimp: look rabbit`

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

### Step 273: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle rabbit
Vnum: 309  Format: new  Race: rabbit  Group: 0  Sex: none  Room: 6015
Count: 5  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 18/18  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cute rabbit
Long  description: A cute rabbit is here.

<<20>>
```

</details>

### Step 274: `Harnessimp: goto 6016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6016]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 275: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6016]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.
     A small mushroom grows nearby.

<<20>>
```

</details>

### Step 276: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6016:
North - Too dark to tell (room 6015)
South - Too dark to tell (room 6017)

<<20>>
```

</details>

### Step 277: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6016  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues north and south.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:    mushroom.
Door: 0.  To: 6015.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 2.  To: 6017.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.

<<20>>
```

</details>

### Step 278: `Harnessimp: goto 6017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6017]
  You are on a small path leading through the dense forest.  The forest seems to
become lighter to the west.  The path continues north and west.

<<20>>
```

</details>

### Step 279: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6017]
  You are on a small path leading through the dense forest.  The forest seems to
become lighter to the west.  The path continues north and west.

<<20>>
```

</details>

### Step 280: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6017:
North - Too dark to tell (room 6016)
West  - Too dark to tell (room 6018)

<<20>>
```

</details>

### Step 281: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6017  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The forest seems to
become lighter to the west.  The path continues north and west.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6016.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 3.  To: 6018.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees to a lighter part of the forest.

<<20>>
```

</details>

### Step 282: `Harnessimp: look rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 283: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: rabbit
Vnum: 3709  Format: new  Race: rabbit  Group: 0  Sex: female  Room: 3734
Count: 2  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 10(10)
Hp: 11/11  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d3  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the rabbit
Long  description: A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 284: `Harnessimp: goto 6018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
An intersection in the light forest [Room 6018]
  You are on a small path leading through the forest.  A path leads north to a
small field and other paths lead east and west into the dense forest.

<<20>>
```

</details>

### Step 285: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
An intersection in the light forest [Room 6018]
  You are on a small path leading through the forest.  A path leads north to a
small field and other paths lead east and west into the dense forest.

<<20>>
```

</details>

### Step 286: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6018:
North - Too dark to tell (room 6023)
East  - Too dark to tell (room 6017)
West  - Too dark to tell (room 6019)

<<20>>
```

</details>

### Step 287: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'An intersection in the light forest'
Area: 'Haon Dor'
Vnum: 6018  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the forest.  A path leads north to a
small field and other paths lead east and west into the dense forest.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6023.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads north to a small, grassy field.
Door: 1.  To: 6017.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads east to a dense part of the forest.
Door: 3.  To: 6019.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads west to a dense part of the forest.

<<20>>
```

</details>

### Step 288: `Harnessimp: goto 6019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6019]
  You are on a small path leading through the dense forest.  The forest seems to
become lighter to the east.  The path continues north and east.

<<20>>
```

</details>

### Step 289: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6019]
  You are on a small path leading through the dense forest.  The forest seems to
become lighter to the east.  The path continues north and east.

<<20>>
```

</details>

### Step 290: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6019:
North - Too dark to tell (room 6020)
East  - Too dark to tell (room 6018)

<<20>>
```

</details>

### Step 291: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6019  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The forest seems to
become lighter to the east.  The path continues north and east.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6020.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 1.  To: 6018.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees to a lighter part of the forest.

<<20>>
```

</details>

### Step 292: `Harnessimp: look rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 293: `Harnessimp: stat mob rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: rabbit
Vnum: 3709  Format: new  Race: rabbit  Group: 0  Sex: female  Room: 3734
Count: 2  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 10(10)
Hp: 11/11  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d3  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the rabbit
Long  description: A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 294: `Harnessimp: goto 6020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6020]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.

<<20>>
```

</details>

### Step 295: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6020]
  You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.

<<20>>
```

</details>

### Step 296: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6020:
South - Too dark to tell (room 6019)
West  - Too dark to tell (room 6021)

<<20>>
```

</details>

### Step 297: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6020  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  The crowns of the
old trees leave the forest in an unreal twilight illumination.  The path
continues south and west.
Extra description keywords: 'path paths tree trees'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6019.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south through the trees.
Door: 3.  To: 6021.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads west through the trees.

<<20>>
```

</details>

### Step 298: `Harnessimp: goto 6021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6021]
  You are on a small path leading through the dense forest.  To the west there is
a cave entrance.  The path continues north and east.

<<20>>
```

</details>

### Step 299: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the dense forest [Room 6021]
  You are on a small path leading through the dense forest.  To the west there is
a cave entrance.  The path continues north and east.

<<20>>
```

</details>

### Step 300: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6021:
North - Too dark to tell (room 6012)
East  - Too dark to tell (room 6020)
West  - Too dark to tell (room 6022)

<<20>>
```

</details>

### Step 301: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the dense forest'
Area: 'Haon Dor'
Vnum: 6021  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a small path leading through the dense forest.  To the west there is
a cave entrance.  The path continues north and east.
Extra description keywords: 'path paths tree trees cave entrance'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6012.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads north through the trees.
Door: 1.  To: 6020.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads east through the trees.
Door: 3.  To: 6022.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cave is very dark.

<<20>>
```

</details>

### Step 302: `Harnessimp: goto 6022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the cave [Room 6022]
  You are in a natural cave.  Various sorts of debris cover the stone floor,
emitting a rather unpleasant smell that makes the air thick and hard to
breathe.  The only obvious exit is east.
A big, brown, angry-looking bear is here.

<<20>>
```

</details>

### Step 303: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the cave [Room 6022]
  You are in a natural cave.  Various sorts of debris cover the stone floor,
emitting a rather unpleasant smell that makes the air thick and hard to
breathe.  The only obvious exit is east.
A big, brown, angry-looking bear is here.

<<20>>
```

</details>

### Step 304: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6022:
East  - Too dark to tell (room 6021)

<<20>>
```

</details>

### Step 305: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Inside the cave'
Area: 'Haon Dor'
Vnum: 6022  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a natural cave.  Various sorts of debris cover the stone floor,
emitting a rather unpleasant smell that makes the air thick and hard to
breathe.  The only obvious exit is east.
Extra description keywords: 'debris cave walls floor stone air smell'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6021.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cave opening is to the east.

<<20>>
```

</details>

### Step 306: `Harnessimp: look bear`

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

### Step 307: `Harnessimp: stat mob bear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle bear
Vnum: 6002  Format: new  Race: bear  Group: 0  Sex: none  Room: 6022
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 106/106  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -50  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: berserk disarm dodge trip crush assist_race
Resist: blunt cold
Form: edible animal mammal
Parts: head arms legs heart brains guts feet ears eyes claws fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: the brown bear
Long  description: A big, brown, angry-looking bear is here.

<<20>>
```

</details>

### Step 308: `Harnessimp: goto 6023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
On a small, grassy field [Room 6023]
  You are in a small, grassy field somewhere in the forest.  The tall grass
nearly reaches your waist, and the surrounding oaks and beeches form an almost
wall-like thicket on all sides of the field.  A small path leads south through
the trees.
     Some blackberries grow on a bush nearby.
A fallow deer is grazing peacefully here.

<<20>>
```

</details>

### Step 309: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
On a small, grassy field [Room 6023]
  You are in a small, grassy field somewhere in the forest.  The tall grass
nearly reaches your waist, and the surrounding oaks and beeches form an almost
wall-like thicket on all sides of the field.  A small path leads south through
the trees.
     Some blackberries grow on a bush nearby.
A fallow deer is grazing peacefully here.

<<20>>
```

</details>

### Step 310: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6023:
South - Too dark to tell (room 6018)

<<20>>
```

</details>

### Step 311: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On a small, grassy field'
Area: 'Haon Dor'
Vnum: 6023  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a small, grassy field somewhere in the forest.  The tall grass
nearly reaches your waist, and the surrounding oaks and beeches form an almost
wall-like thicket on all sides of the field.  A small path leads south through
the trees.
Extra description keywords: 'grass path tree trees thicket'.
Characters: harnessimp oldstyle.
Objects:    blackberries.
Door: 2.  To: 6018.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The small path leads south in between the trees.

<<20>>
```

</details>

### Step 312: `Harnessimp: look deer`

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

### Step 313: `Harnessimp: stat mob deer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle deer
Vnum: 6004  Format: new  Race: human  Group: 0  Sex: female  Room: 6023
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 28/28  Mana: 101/101  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: 350  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area pet
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the fallow deer
Long  description: A fallow deer is grazing peacefully here.

<<20>>
```

</details>

### Step 314: `Harnessimp: goto 6100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6100]
  You are on a narrow trail winding its way between the enormous, grey trunks.
The crowns of the trees must be very dense, as they leave the forest floor in
utter darkness.  The trail leads east and west.
(Invis) Shargugh the Forest Brownie is here, grinning broadly at you.

<<20>>
```

</details>

### Step 315: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6100]
  You are on a narrow trail winding its way between the enormous, grey trunks.
The crowns of the trees must be very dense, as they leave the forest floor in
utter darkness.  The trail leads east and west.
(Invis) Shargugh the Forest Brownie is here, grinning broadly at you.

<<20>>
```

</details>

### Step 316: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6100:
East  - Too dark to tell (room 6004)
West  - Too dark to tell (room 6101)

<<20>>
```

</details>

### Step 317: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6100  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow trail winding its way between the enormous, grey trunks.
The crowns of the trees must be very dense, as they leave the forest floor in
utter darkness.  The trail leads east and west.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6004.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow trail leads east to a somewhat lighter part of the forest.
Door: 3.  To: 6101.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 318: `Harnessimp: look shargugh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This little fellow is only three foot tall with wild matted brown hair and long
tangled brown beard.  He wears ragged brown and green clothing and looks as if
he is having great fun.
Shargugh is in excellent condition.

Shargugh is using:
<worn on finger>    an iron ring

<<20>>
```

</details>

### Step 319: `Harnessimp: stat mob shargugh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle shargugh brownie
Vnum: 6115  Format: new  Race: human  Group: 0  Sex: male  Room: 6100
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 132/132  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 65  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: Shargugh
Long  description: Shargugh the Forest Brownie is here, grinning broadly at you.

<<20>>
```

</details>

### Step 320: `Harnessimp: goto 6101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6101]
  You are on a dusty trail winding its way east-west between huge, ancient trees
whose grey trunks remind you of ancient pillars in a enormous, deserted hall.
To the south, a frail path leads away from the trail.

<<20>>
```

</details>

### Step 321: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6101]
  You are on a dusty trail winding its way east-west between huge, ancient trees
whose grey trunks remind you of ancient pillars in a enormous, deserted hall.
To the south, a frail path leads away from the trail.

<<20>>
```

</details>

### Step 322: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6101:
East  - Too dark to tell (room 6100)
South - Too dark to tell (room 6104)
West  - Too dark to tell (room 6102)

<<20>>
```

</details>

### Step 323: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6101  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way east-west between huge, ancient trees
whose grey trunks remind you of ancient pillars in a enormous, deserted hall.
To the south, a frail path leads away from the trail.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6100.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 2.  To: 6104.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads south - away from the trail.
Door: 3.  To: 6102.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 324: `Harnessimp: goto 6102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6102]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 325: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6102]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 326: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6102:
East  - Too dark to tell (room 6101)
West  - Too dark to tell (room 6103)

<<20>>
```

</details>

### Step 327: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6102  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6101.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 3.  To: 6103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 328: `Harnessimp: goto 6103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6103]
  You are where the dusty trail bends, as to avoid conflict with a colossal
trunk to the west.  Not a sound is to be heard - everything is ominously quiet.
The trail leads east and south.
     A colossal tree blocks the way westwards.

<<20>>
```

</details>

### Step 329: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6103]
  You are where the dusty trail bends, as to avoid conflict with a colossal
trunk to the west.  Not a sound is to be heard - everything is ominously quiet.
The trail leads east and south.
     A colossal tree blocks the way westwards.

<<20>>
```

</details>

### Step 330: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6103:
North - Too dark to tell (room 6150)
East  - Too dark to tell (room 6102)
South - Too dark to tell (room 6108)

<<20>>
```

</details>

### Step 331: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6103  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are where the dusty trail bends, as to avoid conflict with a colossal
trunk to the west.  Not a sound is to be heard - everything is ominously quiet.
The trail leads east and south.
Extra description keywords: 'trail trees trunks'.
Characters: harnessimp.
Objects:    tree.
Door: 0.  To: 6150.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a dark trail north.
Door: 1.  To: 6102.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 2.  To: 6108.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads south through the forest.

<<20>>
```

</details>

### Step 332: `Harnessimp: look in tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A colossal tree holds:
     Nothing.

<<20>>
```

</details>

### Step 333: `Harnessimp: goto 6104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6104]
  You are on a narrow path leading through the deep, dark forest.  You feel as if
the ancient trees observe you in watchful silence.  The path continues north
and south.
     A large toadstool grows nearby.
A large, grey wolf is here, glaring hungrily at you.
A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 334: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6104]
  You are on a narrow path leading through the deep, dark forest.  You feel as if
the ancient trees observe you in watchful silence.  The path continues north
and south.
     A large toadstool grows nearby.
A large, grey wolf is here, glaring hungrily at you.
A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 335: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6104:
North - Too dark to tell (room 6101)
South - Too dark to tell (room 6105)

<<20>>
```

</details>

### Step 336: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6104  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  You feel as if
the ancient trees observe you in watchful silence.  The path continues north
and south.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp oldstyle oldstyle.
Objects:    toadstool.
Door: 0.  To: 6101.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 2.  To: 6105.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.

<<20>>
```

</details>

### Step 337: `Harnessimp: look wolf`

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

### Step 338: `Harnessimp: stat mob wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wolf grey
Vnum: 6102  Format: new  Race: wolf  Group: 0  Sex: none  Room: 6104
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 44/44  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -150  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large, grey wolf
Long  description: A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 339: `Harnessimp: goto 6105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6105]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and west.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 340: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6105]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and west.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 341: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6105:
North - Too dark to tell (room 6104)
West  - Too dark to tell (room 6106)

<<20>>
```

</details>

### Step 342: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6105  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and west.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:    branch.
Door: 0.  To: 6104.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 3.  To: 6106.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 343: `Harnessimp: goto 6106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6106]
  You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead east, south and west.

<<20>>
```

</details>

### Step 344: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6106]
  You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead east, south and west.

<<20>>
```

</details>

### Step 345: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6106:
East  - Too dark to tell (room 6105)
South - Too dark to tell (room 6117)
West  - Too dark to tell (room 6107)

<<20>>
```

</details>

### Step 346: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A junction in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6106  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead east, south and west.
Extra description keywords: 'tree trees trunk trunks path paths'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6105.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 2.  To: 6117.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.
Door: 3.  To: 6107.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 347: `Harnessimp: goto 6107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6107]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and east.

<<20>>
```

</details>

### Step 348: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6107]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and east.

<<20>>
```

</details>

### Step 349: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6107:
North - Too dark to tell (room 6108)
East  - Too dark to tell (room 6106)

<<20>>
```

</details>

### Step 350: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6107  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The path continues north and east.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6108.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 1.  To: 6106.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.

<<20>>
```

</details>

### Step 351: `Harnessimp: goto 6108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6108]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the south,
a frail path leads away from the trail.
A large, grey wolf is here, glaring hungrily at you.
A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 352: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6108]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the south,
a frail path leads away from the trail.
A large, grey wolf is here, glaring hungrily at you.
A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 353: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6108:
North - Too dark to tell (room 6103)
South - Too dark to tell (room 6107)
West  - Too dark to tell (room 6109)

<<20>>
```

</details>

### Step 354: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6108  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the south,
a frail path leads away from the trail.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 6103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads north through the forest.
Door: 2.  To: 6107.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads south - away from the trail.
Door: 3.  To: 6109.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 355: `Harnessimp: look wolf`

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

### Step 356: `Harnessimp: stat mob wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wolf grey
Vnum: 6102  Format: new  Race: wolf  Group: 0  Sex: none  Room: 6108
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 45/45  Mana: 105/105  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -150  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large, grey wolf
Long  description: A large, grey wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 357: `Harnessimp: goto 6109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6109]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 358: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6109]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 359: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6109:
East  - Too dark to tell (room 6108)
West  - Too dark to tell (room 6110)

<<20>>
```

</details>

### Step 360: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6109  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6108.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 3.  To: 6110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 361: `Harnessimp: goto 6110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6110]
  You are on a dusty trail winding its way between huge, ancient trees that stand
close on all sides.  The trail leads east and south.  To the north, a narrow
path leads away from the trail.

<<20>>
```

</details>

### Step 362: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6110]
  You are on a dusty trail winding its way between huge, ancient trees that stand
close on all sides.  The trail leads east and south.  To the north, a narrow
path leads away from the trail.

<<20>>
```

</details>

### Step 363: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6110:
North - Too dark to tell (room 6144)
East  - Too dark to tell (room 6109)
South - Too dark to tell (room 6111)

<<20>>
```

</details>

### Step 364: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6110  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way between huge, ancient trees that stand
close on all sides.  The trail leads east and south.  To the north, a narrow
path leads away from the trail.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6144.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path leads west between the giant trees.
Door: 1.  To: 6109.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 2.  To: 6111.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads south through the forest.

<<20>>
```

</details>

### Step 365: `Harnessimp: goto 6111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6111]
  You are on a dusty trail winding its way north-south between huge, ancient
trees that loom ominously above you.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 366: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6111]
  You are on a dusty trail winding its way north-south between huge, ancient
trees that loom ominously above you.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 367: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6111:
North - Too dark to tell (room 6110)
South - Too dark to tell (room 6112)

<<20>>
```

</details>

### Step 368: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6111  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way north-south between huge, ancient
trees that loom ominously above you.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp.
Objects:    toadstool.
Door: 0.  To: 6110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads north through the forest.
Door: 2.  To: 6112.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads south through the forest.

<<20>>
```

</details>

### Step 369: `Harnessimp: goto 6112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6112]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the east,
a frail path leads away from the trail.
A large, black wolf is here, glaring hungrily at you.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 370: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6112]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the east,
a frail path leads away from the trail.
A large, black wolf is here, glaring hungrily at you.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 371: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6112:
North - Too dark to tell (room 6111)
East  - Too dark to tell (room 6113)
West  - Too dark to tell (room 6127)

<<20>>
```

</details>

### Step 372: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6112  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads north and west and to the east,
a frail path leads away from the trail.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 6111.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads north through the forest.
Door: 1.  To: 6113.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads east - away from the trail.
Door: 3.  To: 6127.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 373: `Harnessimp: look wolf`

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

### Step 374: `Harnessimp: stat mob wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wolf black
Vnum: 6103  Format: new  Race: wolf  Group: 0  Sex: none  Room: 6112
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 38/38  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -150  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large, black wolf
Long  description: A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 375: `Harnessimp: goto 6113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6113]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom in all directions.  The path continues south and west.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 376: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6113]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom in all directions.  The path continues south and west.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 377: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6113:
South - Too dark to tell (room 6114)
West  - Too dark to tell (room 6112)

<<20>>
```

</details>

### Step 378: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6113  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom in all directions.  The path continues south and west.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:    branch.
Door: 2.  To: 6114.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.
Door: 3.  To: 6112.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 379: `Harnessimp: goto 6114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6114]
  You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 380: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6114]
  You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 381: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6114:
North - Too dark to tell (room 6113)
East  - Too dark to tell (room 6115)
West  - Too dark to tell (room 6122)

<<20>>
```

</details>

### Step 382: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A junction in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6114  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are by a junction where three paths meet.  Ancient grey trees tower above
you on all sides.  Paths lead north, east and west.
Extra description keywords: 'tree trees trunk trunks path paths'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6113.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 1.  To: 6115.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 3.  To: 6122.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 383: `Harnessimp: goto 6115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6115]
  You are on a narrow path leading through the deep, dark forest.  You feel as
if the ancient trees observe you in watchful silence.  The path continues north
and west.

<<20>>
```

</details>

### Step 384: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6115]
  You are on a narrow path leading through the deep, dark forest.  You feel as
if the ancient trees observe you in watchful silence.  The path continues north
and west.

<<20>>
```

</details>

### Step 385: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6115:
North - Too dark to tell (room 6116)
West  - Too dark to tell (room 6114)

<<20>>
```

</details>

### Step 386: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6115  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  You feel as
if the ancient trees observe you in watchful silence.  The path continues north
and west.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6116.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 3.  To: 6114.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 387: `Harnessimp: goto 6116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6116]
  You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously on all sides.  The path continues east and south.
A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 388: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6116]
  You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously on all sides.  The path continues east and south.
A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 389: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6116:
East  - Too dark to tell (room 6117)
South - Too dark to tell (room 6115)

<<20>>
```

</details>

### Step 390: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6116  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously on all sides.  The path continues east and south.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6117.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 2.  To: 6115.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.

<<20>>
```

</details>

### Step 391: `Harnessimp: look warg`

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

### Step 392: `Harnessimp: stat mob warg`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle warg vicious
Vnum: 6100  Format: new  Race: human  Group: 0  Sex: none  Room: 6116
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -350  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the vicious warg
Long  description: A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 393: `Harnessimp: goto 6117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6117]
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all sides.  Paths lead north, east and west.
A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 394: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6117]
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all sides.  Paths lead north, east and west.
A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 395: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6117:
North - Too dark to tell (room 6106)
East  - Too dark to tell (room 6118)
West  - Too dark to tell (room 6116)

<<20>>
```

</details>

### Step 396: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A junction in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6117  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all sides.  Paths lead north, east and west.
Extra description keywords: 'tree trees trunk trunks path paths'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6106.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 1.  To: 6118.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 3.  To: 6116.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 397: `Harnessimp: goto 6118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6118]
  You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The path continues south and west.
A large, black wolf is here, glaring hungrily at you.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 398: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6118]
  You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The path continues south and west.
A large, black wolf is here, glaring hungrily at you.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 399: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6118:
South - Too dark to tell (room 6119)
West  - Too dark to tell (room 6117)

<<20>>
```

</details>

### Step 400: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6118  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The path continues south and west.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 6119.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.
Door: 3.  To: 6117.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 401: `Harnessimp: look wolf`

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

### Step 402: `Harnessimp: stat mob wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wolf black
Vnum: 6103  Format: new  Race: wolf  Group: 0  Sex: none  Room: 6118
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 13(13)  Con: 11(11)
Hp: 38/38  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -150  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast trip assist_race
Form: edible animal mammal
Parts: head legs heart brains guts ears eyes tail fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large, black wolf
Long  description: A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 403: `Harnessimp: goto 6119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6119]
  You are on a narrow path leading through the deep, dark forest.  Huge, ancient
trees are on all sides.  The path continues north and south.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 404: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6119]
  You are on a narrow path leading through the deep, dark forest.  Huge, ancient
trees are on all sides.  The path continues north and south.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 405: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6119:
North - Too dark to tell (room 6118)
South - Too dark to tell (room 6120)

<<20>>
```

</details>

### Step 406: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6119  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Huge, ancient
trees are on all sides.  The path continues north and south.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:    toadstool.
Door: 0.  To: 6118.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 2.  To: 6120.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.

<<20>>
```

</details>

### Step 407: `Harnessimp: goto 6120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the river bank in the deep, dark forest [Room 6120]
  You are on a narrow path leading through the deep, dark forest.  To the south a
fast river is flowing westwards through the forest.  Ancient grey trees loom on
both banks.  The path continues north and west.

<<20>>
```

</details>

### Step 408: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the river bank in the deep, dark forest [Room 6120]
  You are on a narrow path leading through the deep, dark forest.  To the south a
fast river is flowing westwards through the forest.  Ancient grey trees loom on
both banks.  The path continues north and west.

<<20>>
```

</details>

### Step 409: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6120:
North - Too dark to tell (room 6119)
West  - Too dark to tell (room 6121)

<<20>>
```

</details>

### Step 410: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the river bank in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6120  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  To the south a
fast river is flowing westwards through the forest.  Ancient grey trees loom on
both banks.  The path continues north and west.
Extra description keywords: 'river bank banks tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6119.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 3.  To: 6121.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 411: `Harnessimp: goto 6121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dead end path on the river bank in the deep, dark forest [Room 6121]
  You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be east.

<<20>>
```

</details>

### Step 412: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dead end path on the river bank in the deep, dark forest [Room 6121]
  You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be east.

<<20>>
```

</details>

### Step 413: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6121:
East  - Too dark to tell (room 6120)

<<20>>
```

</details>

### Step 414: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A dead end path on the river bank in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6121  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be east.
Extra description keywords: 'river bank banks tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6120.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.

<<20>>
```

</details>

### Step 415: `Harnessimp: goto 6122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6122]
  You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously all around.  The path continues east and south.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 416: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6122]
  You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously all around.  The path continues east and south.
     A large toadstool grows nearby.

<<20>>
```

</details>

### Step 417: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6122:
East  - Too dark to tell (room 6114)
South - Too dark to tell (room 6123)

<<20>>
```

</details>

### Step 418: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6122  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously all around.  The path continues east and south.
Extra description keywords: 'tree trees trunk trunks path'.
Characters: harnessimp.
Objects:    toadstool.
Door: 1.  To: 6114.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 2.  To: 6123.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.

<<20>>
```

</details>

### Step 419: `Harnessimp: goto 6123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A junction on the river bank in the deep, dark forest [Room 6123]
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 420: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A junction on the river bank in the deep, dark forest [Room 6123]
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 421: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6123:
North - Too dark to tell (room 6122)
East  - Too dark to tell (room 6124)
South - Too dark to tell (room 9774)
West  - Too dark to tell (room 6125)

<<20>>
```

</details>

### Step 422: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A junction on the river bank in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6123  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all around.  To the south a dark river flows from
east to west through the forest.  Paths lead north, east and west.
Extra description keywords: 'river bank banks tree trees trunk trunks path paths'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6122.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 1.  To: 6124.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 2.  To: 9774.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a dark river.
Door: 3.  To: 6125.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 423: `Harnessimp: goto 6124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dead end path in the deep, dark forest [Room 6124]
  You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be west.

<<20>>
```

</details>

### Step 424: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dead end path in the deep, dark forest [Room 6124]
  You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be west.

<<20>>
```

</details>

### Step 425: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6124:
South - Too dark to tell (room 2801)
West  - Too dark to tell (room 6123)

<<20>>
```

</details>

### Step 426: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A dead end path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6124  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  The ancient
trees stand so close that the path disappears between the dusty roots.  To the
south a dark river flows from east to west.  The only exit appears to be west.
Extra description keywords: 'river bank banks tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 2801.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: It stinks in there.
Door: 3.  To: 6123.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 427: `Harnessimp: goto 6125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path on the river bank in the deep, dark forest [Room 6125]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom everywhere.  To the south you smell marsh gas.  The path continues
north and east.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 428: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path on the river bank in the deep, dark forest [Room 6125]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom everywhere.  To the south you smell marsh gas.  The path continues
north and east.
     A long, grey branch rests heavily on the ground.

<<20>>
```

</details>

### Step 429: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6125:
North - Too dark to tell (room 6126)
East  - Too dark to tell (room 6123)
South - Too dark to tell (room 8301)

<<20>>
```

</details>

### Step 430: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A small path on the river bank in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6125  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom everywhere.  To the south you smell marsh gas.  The path continues
north and east.
Extra description keywords: 'river bank banks tree trees trunk trunks path'.
Characters: harnessimp.
Objects:    branch.
Door: 0.  To: 6126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the north.
Door: 1.  To: 6123.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the east.
Door: 2.  To: 8301.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You smell marsh gas.

<<20>>
```

</details>

### Step 431: `Harnessimp: goto 6126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6126]
  You are on a dusty trail winding its way between huge, ancient trees standing
close on all sides.  The trail leads north and west, and to the south a frail
path leads away from the trail.

<<20>>
```

</details>

### Step 432: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6126]
  You are on a dusty trail winding its way between huge, ancient trees standing
close on all sides.  The trail leads north and west, and to the south a frail
path leads away from the trail.

<<20>>
```

</details>

### Step 433: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6126:
North - Too dark to tell (room 6127)
South - Too dark to tell (room 6125)
West  - Too dark to tell (room 6128)

<<20>>
```

</details>

### Step 434: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6126  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way between huge, ancient trees standing
close on all sides.  The trail leads north and west, and to the south a frail
path leads away from the trail.
Extra description keywords: 'trail path tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6127.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads north through the forest.
Door: 2.  To: 6125.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads south - away from the trail.
Door: 3.  To: 6128.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 435: `Harnessimp: goto 6127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6127]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads east and south.
A ferocious warg is here, snarling angrily at you.
A ferocious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 436: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6127]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads east and south.
A ferocious warg is here, snarling angrily at you.
A ferocious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 437: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6127:
East  - Too dark to tell (room 6112)
South - Too dark to tell (room 6126)

<<20>>
```

</details>

### Step 438: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6127  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads east and south.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6112.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 2.  To: 6126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads south through the forest.

<<20>>
```

</details>

### Step 439: `Harnessimp: look warg`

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

### Step 440: `Harnessimp: stat mob warg`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle warg ferocious
Vnum: 6101  Format: new  Race: human  Group: 0  Sex: none  Room: 6127
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 68/68  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -350  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ferocious warg
Long  description: A ferocious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 441: `Harnessimp: goto 6128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6128]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 442: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6128]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 443: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6128:
East  - Too dark to tell (room 6126)
West  - Too dark to tell (room 6129)

<<20>>
```

</details>

### Step 444: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6128  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 3.  To: 6129.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 445: `Harnessimp: goto 6129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6129]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 446: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6129]
  You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.

<<20>>
```

</details>

### Step 447: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6129:
East  - Too dark to tell (room 6128)
West  - Too dark to tell (room 6135)

<<20>>
```

</details>

### Step 448: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6129  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way east-west between huge, ancient trees
that stand close on all sides.  Not a sound is to be heard - everything is
ominously quiet.
Extra description keywords: 'trail tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6128.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest.
Door: 3.  To: 6135.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads west through the forest.

<<20>>
```

</details>

### Step 449: `Harnessimp: goto 6130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6130]
  You are on a dusty trail winding its way westwards just below huge sticky
wires suspended like ropes between the trees.  To the west the path seems to
be completely covered in a giant web made from huge threads covered with glue.
This place gives you the creeps.

<<20>>
```

</details>

### Step 450: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6130]
  You are on a dusty trail winding its way westwards just below huge sticky
wires suspended like ropes between the trees.  To the west the path seems to
be completely covered in a giant web made from huge threads covered with glue.
This place gives you the creeps.

<<20>>
```

</details>

### Step 451: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6130:
East  - Too dark to tell (room 6144)
West  - Too dark to tell (room 6131)
Up    - Too dark to tell (room 6132)

<<20>>
```

</details>

### Step 452: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A narrow trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6130  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail winding its way westwards just below huge sticky
wires suspended like ropes between the trees.  To the west the path seems to
be completely covered in a giant web made from huge threads covered with glue.
This place gives you the creeps.
Extra description keywords: 'trail substance wire wires rope ropes tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6144.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow, dusty trail leads east through the forest, away from the web.
Door: 3.  To: 6131.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The structure to the west looks most of all like an immense spider web.
It does not look as if you can go further without getting caught in it.
Door: 4.  To: 6132.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 453: `Harnessimp: goto 6131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
The spider web [Room 6131]
  You are walking along the narrow path, ducking under the sticky ropes as you
advance...

>
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!

>
The huge, poisonous spider stings you!  You resist the poison!
The huge, poisonous spider stings you!  You are poisoned!
The huge, poisonous spider stings you!  You are poisoned!

>
You've fallen, and you can't get up!!!!!

<<20>>
```

</details>

### Step 454: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
The spider web [Room 6131]
  You are walking along the narrow path, ducking under the sticky ropes as you
advance...

>
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!

>
The huge, poisonous spider stings you!  You resist the poison!
The huge, poisonous spider stings you!  You are poisoned!
The huge, poisonous spider stings you!  You are poisoned!

>
You've fallen, and you can't get up!!!!!

<<20>>
```

</details>

### Step 455: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6131:
None.

<<20>>
```

</details>

### Step 456: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'The spider web'
Area: 'Haon Dor'
Vnum: 6131  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 12.
Description:
You are walking along the narrow path, ducking under the sticky ropes as you
advance...

>
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!
A huge, poisonous spider drops from above!

>
The huge, poisonous spider stings you!  You resist the poison!
The huge, poisonous spider stings you!  You are poisoned!
The huge, poisonous spider stings you!  You are poisoned!

>
You've fallen, and you can't get up!!!!!
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 457: `Harnessimp: goto 6132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Up in the tree [Room 6132]
  You are hanging on the outside of a huge tree trunk covered in a sticky
substance.  Directly to the west is an immense spider web suspended between
numerous of the giant trees including the one you are hanging on.

<<20>>
```

</details>

### Step 458: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Up in the tree [Room 6132]
  You are hanging on the outside of a huge tree trunk covered in a sticky
substance.  Directly to the west is an immense spider web suspended between
numerous of the giant trees including the one you are hanging on.

<<20>>
```

</details>

### Step 459: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6132:
West  - Too dark to tell (room 6133)
Down  - Too dark to tell (room 6130)

<<20>>
```

</details>

### Step 460: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Up in the tree'
Area: 'Haon Dor'
Vnum: 6132  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are hanging on the outside of a huge tree trunk covered in a sticky
substance.  Directly to the west is an immense spider web suspended between
numerous of the giant trees including the one you are hanging on.
Extra description keywords: 'web'.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 6133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west is the immense spider web.  It seems to move softly.
Door: 5.  To: 6130.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Downwards is the narrow forest path.

<<20>>
```

</details>

### Step 461: `Harnessimp: goto 6133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6133]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east is a giant tree trunk and to the west is an entrance
to a cave-like structure made from many layers of spider web.

<<20>>
```

</details>

### Step 462: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6133]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east is a giant tree trunk and to the west is an entrance
to a cave-like structure made from many layers of spider web.

<<20>>
```

</details>

### Step 463: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6133:
North - Too dark to tell (room 6200)
East  - Too dark to tell (room 6132)
West  - Too dark to tell (room 6134)

<<20>>
```

</details>

### Step 464: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'On the spider web'
Area: 'Haon Dor'
Vnum: 6133  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east is a giant tree trunk and to the west is an entrance
to a cave-like structure made from many layers of spider web.
Extra description keywords: 'web cave structure'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6200.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The web continues to the north.
Door: 1.  To: 6132.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east is the giant tree trunk.
Door: 3.  To: 6134.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the west is the entrance to the cave-like structure.

<<20>>
```

</details>

### Step 465: `Harnessimp: goto 6134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Den of the Queen Spider [Room 6134]
  You are inside a cave-like structure that seems to be made entirely from
countless layers of spider web.  Temperature and humidity is very high making
it hard to breathe the foul air that lingers here.  The walls are covered with
open cocoons.
A huge, poisonous spider is here.
A huge, poisonous spider is here.
A huge, poisonous spider is here.
The huge, bulky Queen Spider is here.

<<20>>
```

</details>

### Step 466: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Den of the Queen Spider [Room 6134]
  You are inside a cave-like structure that seems to be made entirely from
countless layers of spider web.  Temperature and humidity is very high making
it hard to breathe the foul air that lingers here.  The walls are covered with
open cocoons.
A huge, poisonous spider is here.
A huge, poisonous spider is here.
A huge, poisonous spider is here.
The huge, bulky Queen Spider is here.

<<20>>
```

</details>

### Step 467: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6134:
East  - Too dark to tell (room 6133)

<<20>>
```

</details>

### Step 468: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Den of the Queen Spider'
Area: 'Haon Dor'
Vnum: 6134  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are inside a cave-like structure that seems to be made entirely from
countless layers of spider web.  Temperature and humidity is very high making
it hard to breathe the foul air that lingers here.  The walls are covered with
open cocoons.
Extra description keywords: 'web wall walls cocoon cocoons'.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Compared to this place the east exit looks inviting.

<<20>>
```

</details>

### Step 469: `Harnessimp: look queen`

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

### Step 470: `Harnessimp: stat mob queen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle queen spider
Vnum: 6319  Format: new  Race: human  Group: 0  Sex: female  Room: 6134
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 219/219  Mana: 140/140  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -1000  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Queen Spider
Long  description: The huge, bulky Queen Spider is here.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 471: `Harnessimp: look spider`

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

### Step 472: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider poisonous
Vnum: 6318  Format: new  Race: human  Group: 0  Sex: none  Room: 6134
Count: 3  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 102/102  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -350  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the huge, poisonous spider
Long  description: A huge, poisonous spider is here.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 473: `Harnessimp: goto 6135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A dusty trail in the deep, dark forest [Room 6135]
  You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The trail continues north and east.

<<20>>
```

</details>

### Step 474: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A dusty trail in the deep, dark forest [Room 6135]
  You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The trail continues north and east.

<<20>>
```

</details>

### Step 475: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6135:
North - Too dark to tell (room 6136)
East  - Too dark to tell (room 6129)

<<20>>
```

</details>

### Step 476: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A dusty trail in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6135  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  The trail continues north and east.
Extra description keywords: 'tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads north through the trees.
Door: 1.  To: 6129.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads east through the trees.

<<20>>
```

</details>

### Step 477: `Harnessimp: goto 6136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dusty trail in the deep, dark forest [Room 6136]
  You are on a dusty trail leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The trail continues south and west.  A broad
irregular path leads eastwards away from the trail.

<<20>>
```

</details>

### Step 478: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dusty trail in the deep, dark forest [Room 6136]
  You are on a dusty trail leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The trail continues south and west.  A broad
irregular path leads eastwards away from the trail.

<<20>>
```

</details>

### Step 479: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6136:
East  - Too dark to tell (room 6142)
South - Too dark to tell (room 6135)
West  - Too dark to tell (room 6137)

<<20>>
```

</details>

### Step 480: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A dusty trail in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6136  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The trail continues south and west.  A broad
irregular path leads eastwards away from the trail.
Extra description keywords: 'tree trees trunk trunks path trail'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6142.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trees standing on the sides of the path have scratch marks on them.
Door: 2.  To: 6135.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads south through the trees.
Door: 3.  To: 6137.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads west through the trees.

<<20>>
```

</details>

### Step 481: `Harnessimp: goto 6137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the end of the trail through the deep, dark forest [Room 6137]
  You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  You see a dark grove north of you.
The only other exit is east.

<<20>>
```

</details>

### Step 482: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the end of the trail through the deep, dark forest [Room 6137]
  You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  You see a dark grove north of you.
The only other exit is east.

<<20>>
```

</details>

### Step 483: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6137:
North - Too dark to tell (room 1300)
East  - Too dark to tell (room 6136)

<<20>>
```

</details>

### Step 484: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'At the end of the trail through the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6137  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a dusty trail leading through the deep, dark forest.  Ancient grey
trees loom all around you.  You see a dark grove north of you.
The only other exit is east.
Extra description keywords: 'tree trees trunk trunks'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1300.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a dark grove north.
Door: 1.  To: 6136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads east through the trees.

<<20>>
```

</details>

### Step 485: `Harnessimp: goto 6142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside a cave in the deep, dark forest [Room 6142]
  You are at the end of a broad, irregular path.  To the north is a very large
ominous-looking cave opening.  The trees here have many marks as if something
with huge claws has been tearing at them in rage.

<<20>>
```

</details>

### Step 486: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside a cave in the deep, dark forest [Room 6142]
  You are at the end of a broad, irregular path.  To the north is a very large
ominous-looking cave opening.  The trees here have many marks as if something
with huge claws has been tearing at them in rage.

<<20>>
```

</details>

### Step 487: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6142:
North - Too dark to tell (room 6143)
West  - Too dark to tell (room 6136)

<<20>>
```

</details>

### Step 488: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Outside a cave in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6142  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the end of a broad, irregular path.  To the north is a very large
ominous-looking cave opening.  The trees here have many marks as if something
with huge claws has been tearing at them in rage.
Extra description keywords: 'tree trees cave opening'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6143.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The disgusting smell of a large reptile emanates from the cave opening.
Door: 3.  To: 6136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path winds its way westwards.

<<20>>
```

</details>

### Step 489: `Harnessimp: goto 6143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cave of the Green Dragon [Room 6143]
  You are in a big natural cave.  The floor is littered with bones of all sorts
and the stench is so massive that you could cut it with a knife.  The only exit
is to the south.
A huge green dragon is here, its narrow yellow eyes glowing with rage.

<<20>>
```

</details>

### Step 490: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cave of the Green Dragon [Room 6143]
  You are in a big natural cave.  The floor is littered with bones of all sorts
and the stench is so massive that you could cut it with a knife.  The only exit
is to the south.
A huge green dragon is here, its narrow yellow eyes glowing with rage.

<<20>>
```

</details>

### Step 491: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6143:
South - Too dark to tell (room 6142)

<<20>>
```

</details>

### Step 492: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The cave of the Green Dragon'
Area: 'Haon Dor'
Vnum: 6143  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a big natural cave.  The floor is littered with bones of all sorts
and the stench is so massive that you could cut it with a knife.  The only exit
is to the south.
Extra description keywords: 'bone bones floor'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 6142.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The exit leads out into the forest.

<<20>>
```

</details>

### Step 493: `Harnessimp: look dragon`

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

### Step 494: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon green
Vnum: 6112  Format: new  Race: dragon  Group: 0  Sex: none  Room: 6143
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 575/575  Mana: 147/147  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -1000  Gold: 25  Silver: 881  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 36
Act: npc sentinel aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: the huge, green dragon
Long  description: A huge green dragon is here, its narrow yellow eyes glowing with rage.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 495: `Harnessimp: goto 6144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6144]
  You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The tree trunks here seem to be covered in some
sticky substance.  The path continues south and west.

<<20>>
```

</details>

### Step 496: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6144]
  You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The tree trunks here seem to be covered in some
sticky substance.  The path continues south and west.

<<20>>
```

</details>

### Step 497: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6144:
South - Too dark to tell (room 6110)
West  - Too dark to tell (room 6130)

<<20>>
```

</details>

### Step 498: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small path in the deep, dark forest'
Area: 'Haon Dor'
Vnum: 6144  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The tree trunks here seem to be covered in some
sticky substance.  The path continues south and west.
Extra description keywords: 'substance rope ropes thread threads tree trees trunk trunks path'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the south.
Door: 3.  To: 6130.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The narrow path winds its way through the trees to the west.

<<20>>
```

</details>

### Step 499: `Harnessimp: goto 6150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The narrow trail. [Room 6150]
  This trail looks much spookier than any other thats you have seen.  The usual
animal claw marks and bites on the trees are getting far and few between. The
trail continues north.

<<20>>
```

</details>

### Step 500: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The narrow trail. [Room 6150]
  This trail looks much spookier than any other thats you have seen.  The usual
animal claw marks and bites on the trees are getting far and few between. The
trail continues north.

<<20>>
```

</details>

### Step 501: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6150:
North - Too dark to tell (room 6151)
South - Too dark to tell (room 6103)

<<20>>
```

</details>

### Step 502: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The narrow trail.'
Area: 'Haon Dor'
Vnum: 6150  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This trail looks much spookier than any other thats you have seen.  The usual
animal claw marks and bites on the trees are getting far and few between. The
trail continues north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6151.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: the narrow trail continues north.
Door: 2.  To: 6103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: the trail intersects the main forest path.

<<20>>
```

</details>

### Step 503: `Harnessimp: goto 6151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The narrow trail. [Room 6151]
  This area of the trail is also very peculiar.  You can see no signs of animal
life what so ever.  The structure of the surrounding trees forces the path to
make a sharp turn to the east.

<<20>>
```

</details>

### Step 504: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The narrow trail. [Room 6151]
  This area of the trail is also very peculiar.  You can see no signs of animal
life what so ever.  The structure of the surrounding trees forces the path to
make a sharp turn to the east.

<<20>>
```

</details>

### Step 505: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6151:
East  - Too dark to tell (room 6152)
South - Too dark to tell (room 6150)

<<20>>
```

</details>

### Step 506: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The narrow trail.'
Area: 'Haon Dor'
Vnum: 6151  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This area of the trail is also very peculiar.  You can see no signs of animal
life what so ever.  The structure of the surrounding trees forces the path to
make a sharp turn to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6152.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: the trail bends east.
Door: 2.  To: 6150.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: the start of the trail.

<<20>>
```

</details>

### Step 507: `Harnessimp: goto 6152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The circle of trees. [Room 6152]
  The trees here seem to form a circle around a HUGE tree that is in the center
of them.  You notice a wooden door carved into the huge tree to the east.  The
trail that you followed to get here seems to end at the base of the tree.

<<20>>
```

</details>

### Step 508: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The circle of trees. [Room 6152]
  The trees here seem to form a circle around a HUGE tree that is in the center
of them.  You notice a wooden door carved into the huge tree to the east.  The
trail that you followed to get here seems to end at the base of the tree.

<<20>>
```

</details>

### Step 509: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6152:
West  - Too dark to tell (room 6151)

<<20>>
```

</details>

### Step 510: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The circle of trees.'
Area: 'Haon Dor'
Vnum: 6152  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The trees here seem to form a circle around a HUGE tree that is in the center
of them.  You notice a wooden door carved into the huge tree to the east.  The
trail that you followed to get here seems to end at the base of the tree.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6153.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: The tree door is carved beautifully.
Door: 3.  To: 6151.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: the bend on the trail.

<<20>>
```

</details>

### Step 511: `Harnessimp: goto 6153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Inside the great tree. [Room 6153]
  You have stepped inside of this hollowed tree.  From here steps lead down into
darkness or you can exit the tree by going west.

<<20>>
```

</details>

### Step 512: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Inside the great tree. [Room 6153]
  You have stepped inside of this hollowed tree.  From here steps lead down into
darkness or you can exit the tree by going west.

<<20>>
```

</details>

### Step 513: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6153:
Down  - Too dark to tell (room 6154)

<<20>>
```

</details>

### Step 514: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Inside the great tree.'
Area: 'Haon Dor'
Vnum: 6153  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have stepped inside of this hollowed tree.  From here steps lead down into
darkness or you can exit the tree by going west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 6152.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: the door is carved beautifully.
Door: 5.  To: 6154.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The steps look appear like they will hold your weight.

<<20>>
```

</details>

### Step 515: `Harnessimp: goto 6154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The underground hallway. [Room 6154]
  This hallway is apparently one of the roots of the tree hollowed out.  The hall
leads south to a room where you hear strange noises or you can go up the steps.

<<20>>
```

</details>

### Step 516: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The underground hallway. [Room 6154]
  This hallway is apparently one of the roots of the tree hollowed out.  The hall
leads south to a room where you hear strange noises or you can go up the steps.

<<20>>
```

</details>

### Step 517: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6154:
South - Too dark to tell (room 6155)
Up    - Too dark to tell (room 6153)

<<20>>
```

</details>

### Step 518: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The underground hallway.'
Area: 'Haon Dor'
Vnum: 6154  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This hallway is apparently one of the roots of the tree hollowed out.  The hall
leads south to a room where you hear strange noises or you can go up the steps.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6155.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: the hallway looks quite grand.
Door: 4.  To: 6153.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: the steps appear like they will hold your weight.

<<20>>
```

</details>

### Step 519: `Harnessimp: goto 6155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The cultist temple. [Room 6155]
  This temple is built to some god that you don't worship.  It is a nice place
to visit but you feel very uncomfortable about spending much time here.
The wooden altar seems almost to glow as you enter the room.  The only exit is
the way you came in.
The elder druid is here ... he looks very upset at your presence in his home.

<<20>>
```

</details>

### Step 520: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The cultist temple. [Room 6155]
  This temple is built to some god that you don't worship.  It is a nice place
to visit but you feel very uncomfortable about spending much time here.
The wooden altar seems almost to glow as you enter the room.  The only exit is
the way you came in.
The elder druid is here ... he looks very upset at your presence in his home.

<<20>>
```

</details>

### Step 521: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6155:
North - Too dark to tell (room 6154)

<<20>>
```

</details>

### Step 522: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The cultist temple.'
Area: 'Haon Dor'
Vnum: 6155  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This temple is built to some god that you don't worship.  It is a nice place
to visit but you feel very uncomfortable about spending much time here.
The wooden altar seems almost to glow as you enter the room.  The only exit is
the way you came in.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6154.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: the hallway looks quite grand.

<<20>>
```

</details>

### Step 523: `Harnessimp: look elder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The druid looks quite old.  You would think him venerable, but you know
he would be a tough foe.
The elder druid is in excellent condition.

The elder druid is using:
<wielded>           the morning star

<<20>>
```

</details>

### Step 524: `Harnessimp: stat mob elder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle elder druid
Vnum: 6116  Format: new  Race: human  Group: 0  Sex: male  Room: 6155
Count: 1  Killed: 0
Str: 16(16)  Int: 15(15)  Wis: 18(18)  Dex: 14(14)  Con: 15(15)
Hp: 274/274  Mana: 182/182  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 0  Gold: 1  Silver: 149  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 1  Dam: 6  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 11
Act: npc sentinel scavenger aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the elder druid
Long  description: The elder druid is here ... he looks very upset at your presence in his home.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 525: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 915, port 915.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 526: `Harnessimp: rngseed 9006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 527: `Harnessimp: goto 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1001]
  You are flying!
Currently you are about 40 meters above the ground north of the city.
It seems like you can see forever!

<<20>>
```

</details>

### Step 528: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1001]
  You are flying!
Currently you are about 40 meters above the ground north of the city.
It seems like you can see forever!

<<20>>
```

</details>

### Step 529: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1001:
East  - Too dark to tell (room 1006)
South - Too dark to tell (room 1002)
Up    - Too dark to tell (room 1021)

<<20>>
```

</details>

### Step 530: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1001  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the ground north of the city.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 531: `Harnessimp: goto 1002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1002]
  You are flying!
Currently you are about 20 meters above the inside wall of West Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 532: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1002]
  You are flying!
Currently you are about 20 meters above the inside wall of West Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 533: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1002:
North - Too dark to tell (room 1001)
East  - Too dark to tell (room 1007)
South - Too dark to tell (room 1003)
Up    - Too dark to tell (room 1022)

<<20>>
```

</details>

### Step 534: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1002  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above the inside wall of West Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 535: `Harnessimp: goto 1003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1003]
  You are flying!
Currently you are about 20 meters above the west gate of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 536: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1003]
  You are flying!
Currently you are about 20 meters above the west gate of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 537: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1003:
North - Too dark to tell (room 1002)
East  - Too dark to tell (room 1008)
South - Too dark to tell (room 1004)
Up    - Too dark to tell (room 1023)

<<20>>
```

</details>

### Step 538: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1003  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above the west gate of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 539: `Harnessimp: goto 1004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1004]
  You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 540: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1004]
  You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 541: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1004:
North - Too dark to tell (room 1003)
East  - Too dark to tell (room 1009)
South - Too dark to tell (room 1005)
Up    - Too dark to tell (room 1024)

<<20>>
```

</details>

### Step 542: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1004  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 543: `Harnessimp: goto 1005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1005]
  You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 544: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1005]
  You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 545: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1005:
North - Too dark to tell (room 1004)
East  - Too dark to tell (room 1010)
Up    - Too dark to tell (room 1025)

<<20>>
```

</details>

### Step 546: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1005  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Wall Road.
It seems like you can see forever!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 1004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 547: `Harnessimp: look fairy`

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

### Step 548: `Harnessimp: stat mob fairy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fairy dragon
Vnum: 1000  Format: new  Race: human  Group: 0  Sex: none  Room: 1005
Count: 3  Killed: 0
Str: 11(11)  Int: 15(15)  Wis: 12(12)  Dex: 13(13)  Con: 12(12)
Hp: 51/51  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 80
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic
Master: (none)  Leader: (none)  Pet: (none)
Short description: A fairy dragon
Long  description: A fairy dragon is fluttering around here looking for something to do...
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 549: `Harnessimp: goto 1006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1006]
  You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 550: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1006]
  You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 551: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1006:
East  - Too dark to tell (room 1011)
South - Too dark to tell (room 1007)
West  - Too dark to tell (room 1001)
Up    - Too dark to tell (room 1026)

<<20>>
```

</details>

### Step 552: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1006  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 553: `Harnessimp: goto 1007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1007]
  You are flying!
Currently you are about 20 meters above the magic shop.
It seems like you can see forever!

<<20>>
```

</details>

### Step 554: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1007]
  You are flying!
Currently you are about 20 meters above the magic shop.
It seems like you can see forever!

<<20>>
```

</details>

### Step 555: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1007:
North - Too dark to tell (room 1006)
East  - Too dark to tell (room 1012)
South - Too dark to tell (room 1008)
West  - Too dark to tell (room 1002)
Up    - Too dark to tell (room 1027)

<<20>>
```

</details>

### Step 556: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1007  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above the magic shop.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 557: `Harnessimp: goto 1008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1008]
  You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 558: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1008]
  You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 559: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1008:
North - Too dark to tell (room 1007)
East  - Too dark to tell (room 1013)
South - Too dark to tell (room 1009)
West  - Too dark to tell (room 1003)
Up    - Too dark to tell (room 1028)

<<20>>
```

</details>

### Step 560: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1008  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 561: `Harnessimp: goto 1009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1009]
  You are flying!
Currently you are about 20 meters above the Mage Guild Hall.
It seems like you can see forever!

<<20>>
```

</details>

### Step 562: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1009]
  You are flying!
Currently you are about 20 meters above the Mage Guild Hall.
It seems like you can see forever!

<<20>>
```

</details>

### Step 563: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1009:
North - Too dark to tell (room 1008)
East  - Too dark to tell (room 1014)
South - Too dark to tell (room 1010)
West  - Too dark to tell (room 1004)
Up    - Too dark to tell (room 1029)

<<20>>
```

</details>

### Step 564: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1009  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above the Mage Guild Hall.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 565: `Harnessimp: goto 1010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1010]
  You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 566: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1010]
  You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 567: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1010:
North - Too dark to tell (room 1009)
East  - Too dark to tell (room 1015)
West  - Too dark to tell (room 1005)
Up    - Too dark to tell (room 1030)

<<20>>
```

</details>

### Step 568: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1010  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 569: `Harnessimp: goto 1011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1011]
  You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 570: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1011]
  You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 571: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1011:
East  - Too dark to tell (room 1016)
South - Too dark to tell (room 1012)
West  - Too dark to tell (room 1006)
Up    - Too dark to tell (room 1031)

<<20>>
```

</details>

### Step 572: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1011  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the ground north of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 573: `Harnessimp: goto 1012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1012]
  You are flying!
Currently you are about 20 meters above the bakery.
It seems like you can see forever!

<<20>>
```

</details>

### Step 574: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1012]
  You are flying!
Currently you are about 20 meters above the bakery.
It seems like you can see forever!

<<20>>
```

</details>

### Step 575: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1012:
North - Too dark to tell (room 1011)
East  - Too dark to tell (room 1017)
South - Too dark to tell (room 1013)
West  - Too dark to tell (room 1007)
Up    - Too dark to tell (room 1032)

<<20>>
```

</details>

### Step 576: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1012  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above the bakery.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 577: `Harnessimp: goto 1013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1013]
  You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 578: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1013]
  You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 579: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1013:
North - Too dark to tell (room 1012)
East  - Too dark to tell (room 1018)
South - Too dark to tell (room 1014)
West  - Too dark to tell (room 1008)
Up    - Too dark to tell (room 1033)

<<20>>
```

</details>

### Step 580: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1013  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Main Street.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 581: `Harnessimp: goto 1014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1014]
  You are flying!
Currently you are about 20 meters above Armoury.
It seems like you can see forever!

<<20>>
```

</details>

### Step 582: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1014]
  You are flying!
Currently you are about 20 meters above Armoury.
It seems like you can see forever!

<<20>>
```

</details>

### Step 583: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1014:
North - Too dark to tell (room 1013)
East  - Too dark to tell (room 1019)
South - Too dark to tell (room 1015)
West  - Too dark to tell (room 1009)
Up    - Too dark to tell (room 1034)

<<20>>
```

</details>

### Step 584: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1014  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 20 meters above Armoury.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 585: `Harnessimp: goto 1015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1015]
  You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 586: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1015]
  You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 587: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1015:
North - Too dark to tell (room 1014)
East  - Too dark to tell (room 1020)
West  - Too dark to tell (room 1010)
Up    - Too dark to tell (room 1035)

<<20>>
```

</details>

### Step 588: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1015  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Poor Alley.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 589: `Harnessimp: goto 1016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1016]
  You are flying!
Currently you are about 10 meters above the temple spire of Midgaard
It seems like you can see forever!

<<20>>
```

</details>

### Step 590: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1016]
  You are flying!
Currently you are about 10 meters above the temple spire of Midgaard
It seems like you can see forever!

<<20>>
```

</details>

### Step 591: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1016:
South - Too dark to tell (room 1017)
West  - Too dark to tell (room 1011)
Up    - Too dark to tell (room 1036)

<<20>>
```

</details>

### Step 592: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1016  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 10 meters above the temple spire of Midgaard
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 2.  To: 1017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1036.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 593: `Harnessimp: goto 1017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1017]
  You are flying!
Currently you are about 40 meters above the Temple Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 594: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1017]
  You are flying!
Currently you are about 40 meters above the Temple Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 595: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1017:
North - Too dark to tell (room 1016)
South - Too dark to tell (room 1018)
West  - Too dark to tell (room 1012)
Up    - Too dark to tell (room 1037)
Down  - Too dark to tell (room 3057)

<<20>>
```

</details>

### Step 596: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1017  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the Temple Square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 3057.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same

<<20>>
```

</details>

### Step 597: `Harnessimp: goto 1018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1018]
  You are flying!
Currently you are about 40 meters above Market Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 598: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1018]
  You are flying!
Currently you are about 40 meters above Market Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 599: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1018:
North - Too dark to tell (room 1017)
South - Too dark to tell (room 1019)
West  - Too dark to tell (room 1013)
Up    - Too dark to tell (room 1038)

<<20>>
```

</details>

### Step 600: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1018  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Market Square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 601: `Harnessimp: goto 1019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1019]
  You are flying!
Currently you are about 40 meters above Market and Commons.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 602: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1019]
  You are flying!
Currently you are about 40 meters above Market and Commons.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 603: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1019:
North - Too dark to tell (room 1018)
South - Too dark to tell (room 1020)
West  - Too dark to tell (room 1014)
Up    - Too dark to tell (room 1039)

<<20>>
```

</details>

### Step 604: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1019  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above Market and Commons.
It seems like you can see forever!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 1018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 605: `Harnessimp: look fairy`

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

### Step 606: `Harnessimp: stat mob fairy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fairy dragon
Vnum: 1000  Format: new  Race: human  Group: 0  Sex: none  Room: 1019
Count: 3  Killed: 0
Str: 11(11)  Int: 15(15)  Wis: 12(12)  Dex: 13(13)  Con: 12(12)
Hp: 50/50  Mana: 129/129  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 80
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic
Master: (none)  Leader: (none)  Pet: (none)
Short description: A fairy dragon
Long  description: A fairy dragon is fluttering around here looking for something to do...
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 607: `Harnessimp: goto 1020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1020]
  You are flying!
Currently you are about 40 meters above ground, overlooking the Common Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 608: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1020]
  You are flying!
Currently you are about 40 meters above ground, overlooking the Common Square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 609: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1020:
North - Too dark to tell (room 1019)
West  - Too dark to tell (room 1015)
Up    - Too dark to tell (room 1040)

<<20>>
```

</details>

### Step 610: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1020  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above ground, overlooking the Common Square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 1040.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 611: `Harnessimp: goto 1021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1021]
  You are flying!
Currently you are about 60 meters above the ground just north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 612: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1021]
  You are flying!
Currently you are about 60 meters above the ground just north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 613: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1021:
East  - Too dark to tell (room 1026)
South - Too dark to tell (room 1022)
Down  - Too dark to tell (room 1001)

<<20>>
```

</details>

### Step 614: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1021  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above the ground just north of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 615: `Harnessimp: goto 1022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1022]
  You are flying!
Currently you are about 40 meters above the west gate of Midgaard.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 616: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1022]
  You are flying!
Currently you are about 40 meters above the west gate of Midgaard.
It seems like you can see forever!
A fairy dragon is fluttering around here looking for something to do...

<<20>>
```

</details>

### Step 617: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1022:
North - Too dark to tell (room 1021)
East  - Too dark to tell (room 1027)
South - Too dark to tell (room 1023)
Down  - Too dark to tell (room 1002)

<<20>>
```

</details>

### Step 618: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1022  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the west gate of Midgaard.
It seems like you can see forever!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 1021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 619: `Harnessimp: look fairy`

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

### Step 620: `Harnessimp: stat mob fairy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fairy dragon
Vnum: 1000  Format: new  Race: human  Group: 0  Sex: none  Room: 1022
Count: 3  Killed: 0
Str: 11(11)  Int: 15(15)  Wis: 12(12)  Dex: 13(13)  Con: 12(12)
Hp: 58/58  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 80
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic
Master: (none)  Leader: (none)  Pet: (none)
Short description: A fairy dragon
Long  description: A fairy dragon is fluttering around here looking for something to do...
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 621: `Harnessimp: goto 1023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1023]
  You are flying!
Currently you are about 60 meters above west gate of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 622: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1023]
  You are flying!
Currently you are about 60 meters above west gate of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 623: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1023:
North - Too dark to tell (room 1022)
East  - Too dark to tell (room 1028)
South - Too dark to tell (room 1024)
Down  - Too dark to tell (room 1003)

<<20>>
```

</details>

### Step 624: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1023  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above west gate of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 625: `Harnessimp: goto 1024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1024]
  You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 626: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1024]
  You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 627: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1024:
North - Too dark to tell (room 1023)
East  - Too dark to tell (room 1029)
South - Too dark to tell (room 1025)
Down  - Too dark to tell (room 1004)

<<20>>
```

</details>

### Step 628: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1024  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 629: `Harnessimp: goto 1025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1025]
  You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 630: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1025]
  You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!

<<20>>
```

</details>

### Step 631: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1025:
North - Too dark to tell (room 1024)
East  - Too dark to tell (room 1030)
Down  - Too dark to tell (room 1005)

<<20>>
```

</details>

### Step 632: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1025  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above wall road.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 633: `Harnessimp: goto 1026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1026]
  You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 634: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1026]
  You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 635: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1026:
East  - Too dark to tell (room 1031)
South - Too dark to tell (room 1027)
West  - Too dark to tell (room 1021)
Down  - Too dark to tell (room 1006)

<<20>>
```

</details>

### Step 636: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1026  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 637: `Harnessimp: goto 1027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1027]
  You are flying!
Currently you are about 40 meters above the magic shop.
It seems like you can see forever!

<<20>>
```

</details>

### Step 638: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1027]
  You are flying!
Currently you are about 40 meters above the magic shop.
It seems like you can see forever!

<<20>>
```

</details>

### Step 639: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1027:
North - Too dark to tell (room 1026)
East  - Too dark to tell (room 1032)
South - Too dark to tell (room 1028)
West  - Too dark to tell (room 1022)
Down  - Too dark to tell (room 1007)

<<20>>
```

</details>

### Step 640: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1027  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the magic shop.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 641: `Harnessimp: goto 1028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1028]
  You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 642: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1028]
  You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 643: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1028:
North - Too dark to tell (room 1027)
East  - Too dark to tell (room 1033)
South - Too dark to tell (room 1029)
West  - Too dark to tell (room 1023)
Down  - Too dark to tell (room 1008)

<<20>>
```

</details>

### Step 644: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1028  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 645: `Harnessimp: goto 1029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1029]
  You are flying!
Currently you are about 40 meters above the mage guild.
It seems like you can see forever!

<<20>>
```

</details>

### Step 646: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1029]
  You are flying!
Currently you are about 40 meters above the mage guild.
It seems like you can see forever!

<<20>>
```

</details>

### Step 647: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1029:
North - Too dark to tell (room 1028)
East  - Too dark to tell (room 1034)
South - Too dark to tell (room 1030)
West  - Too dark to tell (room 1024)
Down  - Too dark to tell (room 1009)

<<20>>
```

</details>

### Step 648: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1029  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the mage guild.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 649: `Harnessimp: goto 1030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1030]
  You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 650: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1030]
  You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 651: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1030:
North - Too dark to tell (room 1029)
East  - Too dark to tell (room 1035)
West  - Too dark to tell (room 1025)
Down  - Too dark to tell (room 1010)

<<20>>
```

</details>

### Step 652: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1030  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 653: `Harnessimp: goto 1031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1031]
  You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 654: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1031]
  You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!

<<20>>
```

</details>

### Step 655: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1031:
East  - Too dark to tell (room 1036)
South - Too dark to tell (room 1032)
West  - Too dark to tell (room 1026)
Down  - Too dark to tell (room 1011)

<<20>>
```

</details>

### Step 656: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1031  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above the ground north of Midgaard.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 1036.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 657: `Harnessimp: goto 1032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1032]
  You are flying!
Currently you are about 40 meters above bakery and cleric guild.
It seems like you can see forever!

<<20>>
```

</details>

### Step 658: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1032]
  You are flying!
Currently you are about 40 meters above bakery and cleric guild.
It seems like you can see forever!

<<20>>
```

</details>

### Step 659: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1032:
North - Too dark to tell (room 1031)
East  - Too dark to tell (room 1037)
South - Too dark to tell (room 1033)
West  - Too dark to tell (room 1027)
Down  - Too dark to tell (room 1012)

<<20>>
```

</details>

### Step 660: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1032  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above bakery and cleric guild.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 661: `Harnessimp: goto 1033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1033]
  You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 662: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1033]
  You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!

<<20>>
```

</details>

### Step 663: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1033:
North - Too dark to tell (room 1032)
East  - Too dark to tell (room 1038)
South - Too dark to tell (room 1034)
West  - Too dark to tell (room 1028)
Down  - Too dark to tell (room 1013)

<<20>>
```

</details>

### Step 664: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1033  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above main street.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 665: `Harnessimp: goto 1034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1034]
  You are flying!
Currently you are about 40 meters above the armoury.
It seems like you can see forever!
A large black winged griffin swoops into an attack.

<<20>>
```

</details>

### Step 666: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1034]
  You are flying!
Currently you are about 40 meters above the armoury.
It seems like you can see forever!
A large black winged griffin swoops into an attack.

<<20>>
```

</details>

### Step 667: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1034:
North - Too dark to tell (room 1033)
East  - Too dark to tell (room 1039)
South - Too dark to tell (room 1035)
West  - Too dark to tell (room 1029)
Down  - Too dark to tell (room 1014)

<<20>>
```

</details>

### Step 668: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1034  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 40 meters above the armoury.
It seems like you can see forever!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 1033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 669: `Harnessimp: look griffin`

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

### Step 670: `Harnessimp: stat mob griffin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle griffin
Vnum: 1001  Format: new  Race: human  Group: 0  Sex: male  Room: 1034
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 104/104  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 300  Gold: 0  Silver: 31  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A griffin
Long  description: A large black winged griffin swoops into an attack.

<<20>>
```

</details>

### Step 671: `Harnessimp: goto 1035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1035]
  You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 672: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1035]
  You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!

<<20>>
```

</details>

### Step 673: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1035:
North - Too dark to tell (room 1034)
East  - Too dark to tell (room 1040)
West  - Too dark to tell (room 1030)
Down  - Too dark to tell (room 1015)

<<20>>
```

</details>

### Step 674: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1035  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above poor alley.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 1.  To: 1040.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 675: `Harnessimp: goto 1036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1036]
  You are flying!
Currently you are about 30 meters above the temple spire.
It seems like you can see forever!

<<20>>
```

</details>

### Step 676: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1036]
  You are flying!
Currently you are about 30 meters above the temple spire.
It seems like you can see forever!

<<20>>
```

</details>

### Step 677: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1036:
South - Too dark to tell (room 1037)
West  - Too dark to tell (room 1031)
Up    - The Bottom of the Rainbow (room 7700)
Down  - Too dark to tell (room 1016)

<<20>>
```

</details>

### Step 678: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1036  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 30 meters above the temple spire.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 2.  To: 1037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 4.  To: 7700.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The rainbow leads onward and upward into the sky.
It looks safe to travel on.
Door: 5.  To: 1016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 679: `Harnessimp: goto 1037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1037]
  You are flying!
Currently you are about 60 meters above the temple square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 680: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1037]
  You are flying!
Currently you are about 60 meters above the temple square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 681: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1037:
North - Too dark to tell (room 1036)
South - Too dark to tell (room 1038)
West  - Too dark to tell (room 1032)
Down  - Too dark to tell (room 1017)

<<20>>
```

</details>

### Step 682: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1037  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above the temple square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1036.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 683: `Harnessimp: goto 1038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1038]
  You are flying!
Currently you are about 60 meters above market square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 684: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1038]
  You are flying!
Currently you are about 60 meters above market square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 685: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1038:
North - Too dark to tell (room 1037)
South - Too dark to tell (room 1039)
West  - Too dark to tell (room 1033)
Down  - Too dark to tell (room 1018)

<<20>>
```

</details>

### Step 686: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1038  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above market square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 687: `Harnessimp: goto 1039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1039]
  You are flying!
Currently you are about 60 meters above market square and commons square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 688: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1039]
  You are flying!
Currently you are about 60 meters above market square and commons square.
It seems like you can see forever!

<<20>>
```

</details>

### Step 689: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1039:
North - Too dark to tell (room 1038)
South - Too dark to tell (room 1040)
West  - Too dark to tell (room 1034)
Down  - Too dark to tell (room 1019)

<<20>>
```

</details>

### Step 690: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1039  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above market square and commons square.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 2.  To: 1040.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 691: `Harnessimp: goto 1040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1040]
  You are flying!
Currently you are about 60 meters above commoners square and the dump.
It seems like you can see forever!

<<20>>
```

</details>

### Step 692: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the air ... [Room 1040]
  You are flying!
Currently you are about 60 meters above commoners square and the dump.
It seems like you can see forever!

<<20>>
```

</details>

### Step 693: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 1040:
North - Too dark to tell (room 1039)
West  - Too dark to tell (room 1035)
Down  - Too dark to tell (room 1020)

<<20>>
```

</details>

### Step 694: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'In the air ...'
Area: 'In the Air'
Vnum: 1040  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are flying!
Currently you are about 60 meters above commoners square and the dump.
It seems like you can see forever!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 1039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 3.  To: 1035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.
Door: 5.  To: 1020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: More of the same.

<<20>>
```

</details>

### Step 695: `Harnessimp: rngstat`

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

### Step 696: `Harnessimp: rngseed 9007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 697: `Harnessimp: goto 6200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6200]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the south leads a strand to a cave-like structure made from
many layers of a spider web.  Another silky strand continues to the north.

<<20>>
```

</details>

### Step 698: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6200]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the south leads a strand to a cave-like structure made from
many layers of a spider web.  Another silky strand continues to the north.

<<20>>
```

</details>

### Step 699: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6200:
North - Too dark to tell (room 6203)
South - Too dark to tell (room 6133)

<<20>>
```

</details>

### Step 700: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the spider web'
Area: 'Arachnos'
Vnum: 6200  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the south leads a strand to a cave-like structure made from
many layers of a spider web.  Another silky strand continues to the north.
Extra description keywords: 'web'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6203.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 701: `Harnessimp: goto 6201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6201]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the north leads a strand to a cave-like structure made from
many layers of a spider web.

<<20>>
```

</details>

### Step 702: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6201]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the north leads a strand to a cave-like structure made from
many layers of a spider web.

<<20>>
```

</details>

### Step 703: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6201:
North - Too dark to tell (room 6134)

<<20>>
```

</details>

### Step 704: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'On the spider web'
Area: 'Arachnos'
Vnum: 6201  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the north leads a strand to a cave-like structure made from
many layers of a spider web.
Extra description keywords: 'web'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6134.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 705: `Harnessimp: goto 6202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6202]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east leads a strand to a cave-like structure made from
many layers of a spider web.

<<20>>
```

</details>

### Step 706: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6202]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east leads a strand to a cave-like structure made from
many layers of a spider web.

<<20>>
```

</details>

### Step 707: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6202:
East  - Too dark to tell (room 6134)

<<20>>
```

</details>

### Step 708: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'On the spider web'
Area: 'Arachnos'
Vnum: 6202  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are balancing carefully on the giant sticky threads that holds the giant
web in place.  To the east leads a strand to a cave-like structure made from
many layers of a spider web.
Extra description keywords: 'web'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6134.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 709: `Harnessimp: goto 6203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6203]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place. A single silky strand lead to the south, while another leads
off into the northern direction.

<<20>>
```

</details>

### Step 710: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the spider web [Room 6203]
  You are balancing carefully on the giant sticky threads that holds the giant
web in place. A single silky strand lead to the south, while another leads
off into the northern direction.

<<20>>
```

</details>

### Step 711: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6203:
North - Webbed Entrance (room 6301)
South - Too dark to tell (room 6200)

<<20>>
```

</details>

### Step 712: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the spider web'
Area: 'Arachnos'
Vnum: 6203  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are balancing carefully on the giant sticky threads that holds the giant
web in place. A single silky strand lead to the south, while another leads
off into the northern direction.
Extra description keywords: 'web'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6301.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6200.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 713: `Harnessimp: goto 6301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Webbed Entrance [Room 6301]
  Sticky, sticky, sticky!  The ground is cluttered with leaves, decayed
remains of webbed crickets, beetle, rats, dogs (?), and even humans.
You begin to wonder about what lies ahead.  The air is damp here,
and even the little light that shines through the canopy seems
absorbed into the webbing.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 714: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Webbed Entrance [Room 6301]
  Sticky, sticky, sticky!  The ground is cluttered with leaves, decayed
remains of webbed crickets, beetle, rats, dogs (?), and even humans.
You begin to wonder about what lies ahead.  The air is damp here,
and even the little light that shines through the canopy seems
absorbed into the webbing.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 715: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6301:
North - Too dark to tell (room 6302)
South - Too dark to tell (room 6203)

<<20>>
```

</details>

### Step 716: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Webbed Entrance'
Area: 'Arachnos'
Vnum: 6301  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
Sticky, sticky, sticky!  The ground is cluttered with leaves, decayed
remains of webbed crickets, beetle, rats, dogs (?), and even humans.
You begin to wonder about what lies ahead.  The air is damp here,
and even the little light that shines through the canopy seems
absorbed into the webbing.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6203.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 717: `Harnessimp: look spider`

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

### Step 718: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider young
Vnum: 6301  Format: new  Race: human  Group: 0  Sex: female  Room: 6301
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 69/69  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the young spider
Long  description: The young spider is ballooning by you.

<<20>>
```

</details>

### Step 719: `Harnessimp: goto 6302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Webby Passage [Room 6302]
  You find that footing here is very good, almost too good.  The
limbs are coated with cobwebs and seem unusually strong for tree
branches.  Paths lead in four directions.  The eastward path goes
down a bit.

<<20>>
```

</details>

### Step 720: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Webby Passage [Room 6302]
  You find that footing here is very good, almost too good.  The
limbs are coated with cobwebs and seem unusually strong for tree
branches.  Paths lead in four directions.  The eastward path goes
down a bit.

<<20>>
```

</details>

### Step 721: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6302:
North - Too dark to tell (room 6304)
East  - Too dark to tell (room 6305)
South - Webbed Entrance (room 6301)
West  - Too dark to tell (room 6303)

<<20>>
```

</details>

### Step 722: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Webby Passage'
Area: 'Arachnos'
Vnum: 6302  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find that footing here is very good, almost too good.  The
limbs are coated with cobwebs and seem unusually strong for tree
branches.  Paths lead in four directions.  The eastward path goes
down a bit.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6304.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6301.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6303.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 723: `Harnessimp: goto 6303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Wasp Hive [Room 6303]
  Drones scuttle about in this room.  The cells on the walls
are honeycomb in shape and many of the maggots and wasps you see
have fang-marks on there bodies.  You sense some order in their markings.
The Queen Wasp is here, thinking that you would make a tasty offering
to her master.

<<20>>
```

</details>

### Step 724: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Wasp Hive [Room 6303]
  Drones scuttle about in this room.  The cells on the walls
are honeycomb in shape and many of the maggots and wasps you see
have fang-marks on there bodies.  You sense some order in their markings.
The Queen Wasp is here, thinking that you would make a tasty offering
to her master.

<<20>>
```

</details>

### Step 725: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6303:
East  - Too dark to tell (room 6302)

<<20>>
```

</details>

### Step 726: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Wasp Hive'
Area: 'Arachnos'
Vnum: 6303  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Drones scuttle about in this room.  The cells on the walls
are honeycomb in shape and many of the maggots and wasps you see
have fang-marks on there bodies.  You sense some order in their markings.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 727: `Harnessimp: look wasp`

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

### Step 728: `Harnessimp: stat mob wasp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wasp queen
Vnum: 6305  Format: new  Race: human  Group: 0  Sex: female  Room: 6303
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 166/166  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: -800  Gold: 1  Silver: 12  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Queen Wasp
Long  description: The Queen Wasp is here, thinking that you would make a tasty offering
to her master.

<<20>>
```

</details>

### Step 729: `Harnessimp: goto 6304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Webby Passage [Room 6304]
  Another webby passage, all sticky and wet.  Tiny ballooning
spiders fill the air.  It seems that these young ones are newborns.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 730: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Webby Passage [Room 6304]
  Another webby passage, all sticky and wet.  Tiny ballooning
spiders fill the air.  It seems that these young ones are newborns.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 731: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6304:
South - Too dark to tell (room 6302)

<<20>>
```

</details>

### Step 732: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Webby Passage'
Area: 'Arachnos'
Vnum: 6304  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Another webby passage, all sticky and wet.  Tiny ballooning
spiders fill the air.  It seems that these young ones are newborns.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 6302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 733: `Harnessimp: look spider`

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

### Step 734: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider young
Vnum: 6301  Format: new  Race: human  Group: 0  Sex: female  Room: 6304
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 70/70  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the young spider
Long  description: The young spider is ballooning by you.

<<20>>
```

</details>

### Step 735: `Harnessimp: goto 6305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Beneath the Busy Path [Room 6305]
  You hear the sounds of crawling arachnids above.  The rhythms of
the footsteps suggest a primitive order in their movement.  The light
seems brighter upwards.

<<20>>
```

</details>

### Step 736: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Beneath the Busy Path [Room 6305]
  You hear the sounds of crawling arachnids above.  The rhythms of
the footsteps suggest a primitive order in their movement.  The light
seems brighter upwards.

<<20>>
```

</details>

### Step 737: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6305:
West  - Too dark to tell (room 6302)
Up    - Too dark to tell (room 6306)

<<20>>
```

</details>

### Step 738: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Beneath the Busy Path'
Area: 'Arachnos'
Vnum: 6305  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You hear the sounds of crawling arachnids above.  The rhythms of
the footsteps suggest a primitive order in their movement.  The light
seems brighter upwards.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 6302.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6306.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 739: `Harnessimp: goto 6306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6306]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as rats, wolves, and humans.
The young spider is ballooning by you.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 740: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6306]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as rats, wolves, and humans.
The young spider is ballooning by you.
The young spider is ballooning by you.

<<20>>
```

</details>

### Step 741: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6306:
South - Too dark to tell (room 6307)
Down  - Too dark to tell (room 6305)

<<20>>
```

</details>

### Step 742: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On the Busy Path'
Area: 'Arachnos'
Vnum: 6306  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as rats, wolves, and humans.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 6307.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6305.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 743: `Harnessimp: look spider`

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

### Step 744: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider young
Vnum: 6301  Format: new  Race: human  Group: 0  Sex: female  Room: 6306
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 63/63  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the young spider
Long  description: The young spider is ballooning by you.

<<20>>
```

</details>

### Step 745: `Harnessimp: goto 6307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6307]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, wolves, and humans.

<<20>>
```

</details>

### Step 746: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6307]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, wolves, and humans.

<<20>>
```

</details>

### Step 747: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6307:
North - Too dark to tell (room 6306)
East  - Too dark to tell (room 6308)

<<20>>
```

</details>

### Step 748: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On the Busy Path'
Area: 'Arachnos'
Vnum: 6307  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, wolves, and humans.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6306.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6308.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 749: `Harnessimp: goto 6308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6308]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, dogs, and humans.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.

<<20>>
```

</details>

### Step 750: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
On the Busy Path [Room 6308]
  Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, dogs, and humans.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.
The slave works here relentlessly.

<<20>>
```

</details>

### Step 751: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6308:
East  - Too dark to tell (room 6309)
West  - Too dark to tell (room 6307)

<<20>>
```

</details>

### Step 752: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On the Busy Path'
Area: 'Arachnos'
Vnum: 6308  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Spiders, spiders, everywhere!  It is almost ant-like in efficiency
with one big difference.  The spiders here are carrying ant-corpses,
as well as cats, dogs, and humans.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6307.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 753: `Harnessimp: look slave`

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

### Step 754: `Harnessimp: stat mob slave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle slave human
Vnum: 6308  Format: new  Race: human  Group: 0  Sex: male  Room: 6308
Count: 5  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 104/104  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 19  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the slave of Arachnos
Long  description: The slave works here relentlessly.

<<20>>
```

</details>

### Step 755: `Harnessimp: goto 6309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Split in the Path [Room 6309]
  As always, there is a split in the road.  One road is strewn
with cricket feelers.  The other is well-kept and suitable for smooth
travelling.  The webbing that was prevalent in earlier rooms is almost
non-existent now.

<<20>>
```

</details>

### Step 756: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Split in the Path [Room 6309]
  As always, there is a split in the road.  One road is strewn
with cricket feelers.  The other is well-kept and suitable for smooth
travelling.  The webbing that was prevalent in earlier rooms is almost
non-existent now.

<<20>>
```

</details>

### Step 757: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6309:
North - Too dark to tell (room 6310)
South - Too dark to tell (room 6320)
West  - Too dark to tell (room 6308)

<<20>>
```

</details>

### Step 758: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A Split in the Path'
Area: 'Arachnos'
Vnum: 6309  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
As always, there is a split in the road.  One road is strewn
with cricket feelers.  The other is well-kept and suitable for smooth
travelling.  The webbing that was prevalent in earlier rooms is almost
non-existent now.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6310.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6308.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 759: `Harnessimp: goto 6310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Fuzzy Tree Limb [Room 6310]
  You are on a "fuzzy" tree limb.  Interesting, since the branches
seem to have "hairs" sprouting from its bark.  As you look
closer you see millions of aphids covering each limb.

<<20>>
```

</details>

### Step 760: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Fuzzy Tree Limb [Room 6310]
  You are on a "fuzzy" tree limb.  Interesting, since the branches
seem to have "hairs" sprouting from its bark.  As you look
closer you see millions of aphids covering each limb.

<<20>>
```

</details>

### Step 761: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6310:
South - Too dark to tell (room 6309)
West  - Too dark to tell (room 6311)

<<20>>
```

</details>

### Step 762: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Fuzzy Tree Limb'
Area: 'Arachnos'
Vnum: 6310  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a "fuzzy" tree limb.  Interesting, since the branches
seem to have "hairs" sprouting from its bark.  As you look
closer you see millions of aphids covering each limb.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6311.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 763: `Harnessimp: goto 6311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tree Trunk [Room 6311]
  You feel that you can rest here safely.  There is evidence of
webbing here, but it is of a finer quality.

<<20>>
```

</details>

### Step 764: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tree Trunk [Room 6311]
  You feel that you can rest here safely.  There is evidence of
webbing here, but it is of a finer quality.

<<20>>
```

</details>

### Step 765: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6311:
East  - Too dark to tell (room 6310)
South - Too dark to tell (room 6312)

<<20>>
```

</details>

### Step 766: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Tree Trunk'
Area: 'Arachnos'
Vnum: 6311  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You feel that you can rest here safely.  There is evidence of
webbing here, but it is of a finer quality.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6310.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6312.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 767: `Harnessimp: goto 6312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tree Lair Entrance [Room 6312]
  It seems the inhabitant of this place does not web her
victims, as evidenced by the remains before you.  The area
is cluttered with desiccated corpses, apparently bitten
but unwebbed, and drained of their life juices.

<<20>>
```

</details>

### Step 768: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tree Lair Entrance [Room 6312]
  It seems the inhabitant of this place does not web her
victims, as evidenced by the remains before you.  The area
is cluttered with desiccated corpses, apparently bitten
but unwebbed, and drained of their life juices.

<<20>>
```

</details>

### Step 769: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6312:
North - Too dark to tell (room 6311)
West  - Too dark to tell (room 6313)

<<20>>
```

</details>

### Step 770: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Tree Lair Entrance'
Area: 'Arachnos'
Vnum: 6312  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
It seems the inhabitant of this place does not web her
victims, as evidenced by the remains before you.  The area
is cluttered with desiccated corpses, apparently bitten
but unwebbed, and drained of their life juices.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6311.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6313.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 771: `Harnessimp: goto 6313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Wolf Spider Lair [Room 6313]
  Very dark, as all lairs of spiders are.  Not much of furnishings
save an exit.  The wolf spider keeps no corpses here, but rather
throws them out at her leisure.
The Wolf Spider is here, licking its bloody fangs.

<<20>>
```

</details>

### Step 772: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Wolf Spider Lair [Room 6313]
  Very dark, as all lairs of spiders are.  Not much of furnishings
save an exit.  The wolf spider keeps no corpses here, but rather
throws them out at her leisure.
The Wolf Spider is here, licking its bloody fangs.

<<20>>
```

</details>

### Step 773: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6313:
East  - Too dark to tell (room 6312)

<<20>>
```

</details>

### Step 774: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Wolf Spider Lair'
Area: 'Arachnos'
Vnum: 6313  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Very dark, as all lairs of spiders are.  Not much of furnishings
save an exit.  The wolf spider keeps no corpses here, but rather
throws them out at her leisure.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6312.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 775: `Harnessimp: look spider`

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

### Step 776: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider wolf
Vnum: 6303  Format: new  Race: human  Group: 0  Sex: female  Room: 6313
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 77/77  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 82  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Wolf Spider
Long  description: The Wolf Spider is here, licking its bloody fangs.

<<20>>
```

</details>

### Step 777: `Harnessimp: goto 6320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Webless Path [Room 6320]
  Strange.  No webbing here.  In fact, no sounds whatsoever.
The path continues northward, where you find that you may have to
tightrope your way across a ravine.

<<20>>
```

</details>

### Step 778: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Webless Path [Room 6320]
  Strange.  No webbing here.  In fact, no sounds whatsoever.
The path continues northward, where you find that you may have to
tightrope your way across a ravine.

<<20>>
```

</details>

### Step 779: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6320:
North - Too dark to tell (room 6309)
West  - Too dark to tell (room 6321)

<<20>>
```

</details>

### Step 780: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Webless Path'
Area: 'Arachnos'
Vnum: 6320  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Strange.  No webbing here.  In fact, no sounds whatsoever.
The path continues northward, where you find that you may have to
tightrope your way across a ravine.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6309.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6321.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 781: `Harnessimp: goto 6321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Above the Ravine [Room 6321]
  Stranger still.  Your feet get a real firm grip on the spiderline.
You are above a deep ravine.  This line connects you between two trees.
Below you can see a prismatic web with lots of animal bones caught in it:
some bear and small deer bones in fact.  No human skeletons are visible
(yet).
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 782: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Above the Ravine [Room 6321]
  Stranger still.  Your feet get a real firm grip on the spiderline.
You are above a deep ravine.  This line connects you between two trees.
Below you can see a prismatic web with lots of animal bones caught in it:
some bear and small deer bones in fact.  No human skeletons are visible
(yet).
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 783: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6321:
East  - Too dark to tell (room 6320)
South - Too dark to tell (room 6323)
Down  - Too dark to tell (room 6322)

<<20>>
```

</details>

### Step 784: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Above the Ravine'
Area: 'Arachnos'
Vnum: 6321  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Stranger still.  Your feet get a real firm grip on the spiderline.
You are above a deep ravine.  This line connects you between two trees.
Below you can see a prismatic web with lots of animal bones caught in it:
some bear and small deer bones in fact.  No human skeletons are visible
(yet).
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6320.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6323.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6322.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 785: `Harnessimp: look spider`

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

### Step 786: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider drone
Vnum: 6306  Format: new  Race: human  Group: 0  Sex: male  Room: 6321
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 78/78  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drone spider
Long  description: The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 787: `Harnessimp: goto 6322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Rainbow Web [Room 6322]
  This is the rainbow web--each strand, each link, a hue of violently
sharp colors and contrasts.  The resident here seems to have a command
of light as well.

<<20>>
```

</details>

### Step 788: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Rainbow Web [Room 6322]
  This is the rainbow web--each strand, each link, a hue of violently
sharp colors and contrasts.  The resident here seems to have a command
of light as well.

<<20>>
```

</details>

### Step 789: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6322:
Up    - Too dark to tell (room 6321)

<<20>>
```

</details>

### Step 790: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Rainbow Web'
Area: 'Arachnos'
Vnum: 6322  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the rainbow web--each strand, each link, a hue of violently
sharp colors and contrasts.  The resident here seems to have a command
of light as well.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 6321.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 791: `Harnessimp: goto 6323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Web Forest [Room 6323]
  The trees here take on a different appearance--they are not trees
anymore, but disjointed make-shift silken made shafts, sticky to the touch,
and webby in texture.  This is another world it would appear.

<<20>>
```

</details>

### Step 792: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Web Forest [Room 6323]
  The trees here take on a different appearance--they are not trees
anymore, but disjointed make-shift silken made shafts, sticky to the touch,
and webby in texture.  This is another world it would appear.

<<20>>
```

</details>

### Step 793: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6323:
North - Too dark to tell (room 6321)
Down  - Too dark to tell (room 6324)

<<20>>
```

</details>

### Step 794: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Web Forest'
Area: 'Arachnos'
Vnum: 6323  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The trees here take on a different appearance--they are not trees
anymore, but disjointed make-shift silken made shafts, sticky to the touch,
and webby in texture.  This is another world it would appear.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6321.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6324.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 795: `Harnessimp: goto 6324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Slave Pit [Room 6324]
  You have entered the slave pit.  A voice blares in the distance,
"Get back to work, maggots!"  Rails upon rails of mined gold and silver
clutter the trail beneath you.

<<20>>
```

</details>

### Step 796: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Slave Pit [Room 6324]
  You have entered the slave pit.  A voice blares in the distance,
"Get back to work, maggots!"  Rails upon rails of mined gold and silver
clutter the trail beneath you.

<<20>>
```

</details>

### Step 797: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6324:
North - Too dark to tell (room 6325)
Up    - Too dark to tell (room 6323)

<<20>>
```

</details>

### Step 798: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Slave Pit'
Area: 'Arachnos'
Vnum: 6324  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have entered the slave pit.  A voice blares in the distance,
"Get back to work, maggots!"  Rails upon rails of mined gold and silver
clutter the trail beneath you.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6325.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6323.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 799: `Harnessimp: goto 6325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Tether Path [Room 6325]
  Another tether path just like the rest of them.  Surprisingly well
-lit by the golden orbs that hang from the sides, you can see the paths
become finer and finer in quality.

<<20>>
```

</details>

### Step 800: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Tether Path [Room 6325]
  Another tether path just like the rest of them.  Surprisingly well
-lit by the golden orbs that hang from the sides, you can see the paths
become finer and finer in quality.

<<20>>
```

</details>

### Step 801: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6325:
East  - Too dark to tell (room 6326)
West  - Too dark to tell (room 6324)

<<20>>
```

</details>

### Step 802: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Tether Path'
Area: 'Arachnos'
Vnum: 6325  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Another tether path just like the rest of them.  Surprisingly well
-lit by the golden orbs that hang from the sides, you can see the paths
become finer and finer in quality.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6326.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6324.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 803: `Harnessimp: goto 6326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Road Crossing [Room 6326]
  Another shifty little strand of webs, almost ethereal in nature.
(Invis) The quasit blinks in and out, grinning at you.

<<20>>
```

</details>

### Step 804: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Road Crossing [Room 6326]
  Another shifty little strand of webs, almost ethereal in nature.
(Invis) The quasit blinks in and out, grinning at you.

<<20>>
```

</details>

### Step 805: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6326:
West  - Too dark to tell (room 6325)
Up    - Too dark to tell (room 6327)

<<20>>
```

</details>

### Step 806: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A Road Crossing'
Area: 'Arachnos'
Vnum: 6326  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Another shifty little strand of webs, almost ethereal in nature.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 6325.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6327.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 807: `Harnessimp: goto 6327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Leader Strand [Room 6327]
  This strand is weightier, more sturdy.  It shimmers as you step on
it.  You are definitely not in the Midgaardian realms anymore.  Just
where you are you can't tell.  It feels like you're moving through
ether.  You can still get back down to more surer lands.

<<20>>
```

</details>

### Step 808: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Leader Strand [Room 6327]
  This strand is weightier, more sturdy.  It shimmers as you step on
it.  You are definitely not in the Midgaardian realms anymore.  Just
where you are you can't tell.  It feels like you're moving through
ether.  You can still get back down to more surer lands.

<<20>>
```

</details>

### Step 809: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6327:
North - Too dark to tell (room 6328)
Down  - Too dark to tell (room 6326)

<<20>>
```

</details>

### Step 810: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Leader Strand'
Area: 'Arachnos'
Vnum: 6327  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This strand is weightier, more sturdy.  It shimmers as you step on
it.  You are definitely not in the Midgaardian realms anymore.  Just
where you are you can't tell.  It feels like you're moving through
ether.  You can still get back down to more surer lands.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6328.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6326.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 811: `Harnessimp: look quasit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 812: `Harnessimp: stat mob quasit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle quasit
Vnum: 6309  Format: new  Race: human  Group: 0  Sex: male  Room: 6326
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 125/125  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 43  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the quasit
Long  description: The quasit blinks in and out, grinning at you.

<<20>>
```

</details>

### Step 813: `Harnessimp: goto 6328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Entrance of the Ethereal Web [Room 6328]
  You are at the entrance to ethereal web.  Flickering in and out,
in and out, each strand reveals a different hue from black to green
to blue.

<<20>>
```

</details>

### Step 814: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Entrance of the Ethereal Web [Room 6328]
  You are at the entrance to ethereal web.  Flickering in and out,
in and out, each strand reveals a different hue from black to green
to blue.

<<20>>
```

</details>

### Step 815: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6328:
South - Too dark to tell (room 6327)
Down  - Too dark to tell (room 6331)

<<20>>
```

</details>

### Step 816: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Entrance of the Ethereal Web'
Area: 'Arachnos'
Vnum: 6328  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are at the entrance to ethereal web.  Flickering in and out,
in and out, each strand reveals a different hue from black to green
to blue.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6327.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6331.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 817: `Harnessimp: goto 6330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Young Wormkin's Crib [Room 6330]
  A playpen of sorts, with maggots of wasps and other baby vermin
lying about.  You feel that humans have been played with here too,
and eaten later.  You sense that the maker of this place has
an appetite for dragon meat, and uses this room as a breeding
area.
A wormkin with no teeth plays here.
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 818: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Young Wormkin's Crib [Room 6330]
  A playpen of sorts, with maggots of wasps and other baby vermin
lying about.  You feel that humans have been played with here too,
and eaten later.  You sense that the maker of this place has
an appetite for dragon meat, and uses this room as a breeding
area.
A wormkin with no teeth plays here.
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 819: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6330:
South - Too dark to tell (room 6331)

<<20>>
```

</details>

### Step 820: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Young Wormkin's Crib'
Area: 'Arachnos'
Vnum: 6330  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A playpen of sorts, with maggots of wasps and other baby vermin
lying about.  You feel that humans have been played with here too,
and eaten later.  You sense that the maker of this place has
an appetite for dragon meat, and uses this room as a breeding
area.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 6331.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 821: `Harnessimp: look spider`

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

### Step 822: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider drone
Vnum: 6306  Format: new  Race: human  Group: 0  Sex: male  Room: 6330
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 80/80  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drone spider
Long  description: The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 823: `Harnessimp: look dragon`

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

### Step 824: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon wormkin young
Vnum: 6316  Format: new  Race: dragon  Group: 0  Sex: male  Room: 6330
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 129/129  Mana: 130/130  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 33  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: the young dragon wormkin
Long  description: A wormkin with no teeth plays here.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 825: `Harnessimp: goto 6331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Base of the Web [Room 6331]
  Large strands connect at this point.  The node shimmers and
flickers within the ether.  You see many flying creatures--
insects, pegasi, and dragon wormkins--navigate the dangerous
passages of the web.  Exits go in many directions.
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 826: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Base of the Web [Room 6331]
  Large strands connect at this point.  The node shimmers and
flickers within the ether.  You see many flying creatures--
insects, pegasi, and dragon wormkins--navigate the dangerous
passages of the web.  Exits go in many directions.
The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 827: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6331:
North - Too dark to tell (room 6330)
East  - Too dark to tell (room 6332)
South - Too dark to tell (room 6333)

<<20>>
```

</details>

### Step 828: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Base of the Web'
Area: 'Arachnos'
Vnum: 6331  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Large strands connect at this point.  The node shimmers and
flickers within the ether.  You see many flying creatures--
insects, pegasi, and dragon wormkins--navigate the dangerous
passages of the web.  Exits go in many directions.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6330.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6332.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6333.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 829: `Harnessimp: look spider`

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

### Step 830: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider drone
Vnum: 6306  Format: new  Race: human  Group: 0  Sex: male  Room: 6331
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 79/79  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drone spider
Long  description: The drone spider walks around doing her master's bidding.

<<20>>
```

</details>

### Step 831: `Harnessimp: goto 6332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Through the Trees [Room 6332]
  This part of the web intersects through the branches of some
trees.  Various leaves and other debris that the many drones
have not picked up yet lie here.
The orc is stuck in the web and he can't get out.

<<20>>
```

</details>

### Step 832: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Through the Trees [Room 6332]
  This part of the web intersects through the branches of some
trees.  Various leaves and other debris that the many drones
have not picked up yet lie here.
The orc is stuck in the web and he can't get out.

<<20>>
```

</details>

### Step 833: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6332:
West  - Too dark to tell (room 6331)

<<20>>
```

</details>

### Step 834: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Through the Trees'
Area: 'Arachnos'
Vnum: 6332  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This part of the web intersects through the branches of some
trees.  Various leaves and other debris that the many drones
have not picked up yet lie here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 6331.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 835: `Harnessimp: look orc`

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

### Step 836: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle orc
Vnum: 6304  Format: new  Race: orc  Group: 0  Sex: male  Room: 6332
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -400  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: The orc is stuck in the web and he can't get out.

<<20>>
```

</details>

### Step 837: `Harnessimp: goto 6333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Above the Clouds [Room 6333]
  You can see all of Midgaard in this ethereal web.  Many
of the larger dragons that do wish to fly seem to fly
away from the sticky strands of the web.

<<20>>
```

</details>

### Step 838: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Above the Clouds [Room 6333]
  You can see all of Midgaard in this ethereal web.  Many
of the larger dragons that do wish to fly seem to fly
away from the sticky strands of the web.

<<20>>
```

</details>

### Step 839: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6333:
North - Too dark to tell (room 6331)
South - Too dark to tell (room 6334)
West  - Too dark to tell (room 6335)

<<20>>
```

</details>

### Step 840: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Above the Clouds'
Area: 'Arachnos'
Vnum: 6333  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You can see all of Midgaard in this ethereal web.  Many
of the larger dragons that do wish to fly seem to fly
away from the sticky strands of the web.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6331.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6334.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6335.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 841: `Harnessimp: look spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 842: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider
Vnum: 7003  Format: new  Race: human  Group: 0  Sex: male  Room: 7050
Count: 6  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 17/17  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the small spider
Long  description: The small hairy spider.

<<20>>
```

</details>

### Step 843: `Harnessimp: goto 6334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On A Cloud [Room 6334]
  Rather thick in consistency.  You realize this is not
a typical cloud, but it might be the nest of an aerial creature.
The ethereal spider strides here, traveling to different worlds.

<<20>>
```

</details>

### Step 844: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On A Cloud [Room 6334]
  Rather thick in consistency.  You realize this is not
a typical cloud, but it might be the nest of an aerial creature.
The ethereal spider strides here, traveling to different worlds.

<<20>>
```

</details>

### Step 845: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6334:
North - Too dark to tell (room 6333)

<<20>>
```

</details>

### Step 846: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'On A Cloud'
Area: 'Arachnos'
Vnum: 6334  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Rather thick in consistency.  You realize this is not
a typical cloud, but it might be the nest of an aerial creature.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6333.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 847: `Harnessimp: goto 6335`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6335]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.
The ethereal spider strides here, traveling to different worlds.

<<20>>
```

</details>

### Step 848: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6335]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.
The ethereal spider strides here, traveling to different worlds.

<<20>>
```

</details>

### Step 849: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6335:
East  - Too dark to tell (room 6333)
West  - Too dark to tell (room 6336)

<<20>>
```

</details>

### Step 850: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A Link in the Ethereal Web'
Area: 'Arachnos'
Vnum: 6335  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6333.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6336.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 851: `Harnessimp: look spider`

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

### Step 852: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider ethereal
Vnum: 6307  Format: new  Race: human  Group: 0  Sex: female  Room: 6335
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 131/131  Mana: 137/137  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 51  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ethereal spider
Long  description: The ethereal spider strides here, traveling to different worlds.

<<20>>
```

</details>

### Step 853: `Harnessimp: goto 6336`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Tenuous Strand [Room 6336]
  Very windy here since it goes up into the sky somewhat.
Still, it's safe enough to move around.

<<20>>
```

</details>

### Step 854: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Tenuous Strand [Room 6336]
  Very windy here since it goes up into the sky somewhat.
Still, it's safe enough to move around.

<<20>>
```

</details>

### Step 855: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6336:
East  - Too dark to tell (room 6335)
South - Too dark to tell (room 6340)
West  - Too dark to tell (room 6341)

<<20>>
```

</details>

### Step 856: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Tenuous Strand'
Area: 'Arachnos'
Vnum: 6336  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Very windy here since it goes up into the sky somewhat.
Still, it's safe enough to move around.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6335.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6340.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6341.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 857: `Harnessimp: goto 6340`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Elder Wormkin's Room [Room 6340]
  A more mature wormkin it seems resides here.  Various tomes of
arcane lore clutter the area, along with shards of armor and weaponry.
A wormkin that has grown a bit stares at you inquisitively.

<<20>>
```

</details>

### Step 858: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Elder Wormkin's Room [Room 6340]
  A more mature wormkin it seems resides here.  Various tomes of
arcane lore clutter the area, along with shards of armor and weaponry.
A wormkin that has grown a bit stares at you inquisitively.

<<20>>
```

</details>

### Step 859: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6340:
North - Too dark to tell (room 6336)

<<20>>
```

</details>

### Step 860: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The Elder Wormkin's Room'
Area: 'Arachnos'
Vnum: 6340  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A more mature wormkin it seems resides here.  Various tomes of
arcane lore clutter the area, along with shards of armor and weaponry.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6336.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 861: `Harnessimp: look dragon`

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

### Step 862: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon wormkin medium
Vnum: 6317  Format: new  Race: dragon  Group: 0  Sex: male  Room: 6340
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 181/181  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 13  Class: mobile  Align: 100  Gold: 1  Silver: 255  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: the medium dragon wormkin
Long  description: A wormkin that has grown a bit stares at you inquisitively.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 863: `Harnessimp: goto 6341`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Another Tree Limb [Room 6341]
  Once again the web crosses another tree limb.  To the side you
see the possible entrance to another creatures lair.

<<20>>
```

</details>

### Step 864: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Another Tree Limb [Room 6341]
  Once again the web crosses another tree limb.  To the side you
see the possible entrance to another creatures lair.

<<20>>
```

</details>

### Step 865: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6341:
East  - Too dark to tell (room 6336)
South - Too dark to tell (room 6342)
West  - Too dark to tell (room 6345)

<<20>>
```

</details>

### Step 866: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Another Tree Limb'
Area: 'Arachnos'
Vnum: 6341  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Once again the web crosses another tree limb.  To the side you
see the possible entrance to another creatures lair.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6336.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6342.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6345.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 867: `Harnessimp: goto 6342`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Bird Spider's Lair [Room 6342]
  This is a big game hunter among most spiders.  Crush jewels
and other weapons suggest the inhabitant must have powerful jaws.
Beware!
The Bird Spider snaps its powerful jaws.

<<20>>
```

</details>

### Step 868: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Bird Spider's Lair [Room 6342]
  This is a big game hunter among most spiders.  Crush jewels
and other weapons suggest the inhabitant must have powerful jaws.
Beware!
The Bird Spider snaps its powerful jaws.

<<20>>
```

</details>

### Step 869: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6342:
North - Too dark to tell (room 6341)

<<20>>
```

</details>

### Step 870: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Bird Spider's Lair'
Area: 'Arachnos'
Vnum: 6342  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a big game hunter among most spiders.  Crush jewels
and other weapons suggest the inhabitant must have powerful jaws.
Beware!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6341.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 871: `Harnessimp: look spider`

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

### Step 872: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider bird
Vnum: 6310  Format: new  Race: human  Group: 0  Sex: female  Room: 6342
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 199/199  Mana: 131/131  Move: 100/100  Practices: 0
Lv: 14  Class: mobile  Align: -800  Gold: 0  Silver: 55  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d12  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Bird Spider
Long  description: The Bird Spider snaps its powerful jaws.

<<20>>
```

</details>

### Step 873: `Harnessimp: goto 6345`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6345]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.

<<20>>
```

</details>

### Step 874: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6345]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.

<<20>>
```

</details>

### Step 875: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6345:
East  - Too dark to tell (room 6341)
South - Too dark to tell (room 6350)
West  - Too dark to tell (room 6346)

<<20>>
```

</details>

### Step 876: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Link in the Ethereal Web'
Area: 'Arachnos'
Vnum: 6345  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6341.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6350.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6346.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 877: `Harnessimp: goto 6346`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Quiet Tree Top [Room 6346]
  Here is a quiet tree top.

<<20>>
```

</details>

### Step 878: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Quiet Tree Top [Room 6346]
  Here is a quiet tree top.

<<20>>
```

</details>

### Step 879: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6346:
East  - Too dark to tell (room 6345)
West  - Too dark to tell (room 6347)

<<20>>
```

</details>

### Step 880: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Quiet Tree Top'
Area: 'Arachnos'
Vnum: 6346  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here is a quiet tree top.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6345.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6347.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 881: `Harnessimp: goto 6347`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On The Web [Room 6347]
  RRRRRRRRRRROOOOOOOOOOOOOAAAAAAAAAAAAAARR!  You hear the roar
of a powerful beast.  Dragon, you think.  You shiver in your boots
as you tiptoe on this section of the web.

<<20>>
```

</details>

### Step 882: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On The Web [Room 6347]
  RRRRRRRRRRROOOOOOOOOOOOOAAAAAAAAAAAAAARR!  You hear the roar
of a powerful beast.  Dragon, you think.  You shiver in your boots
as you tiptoe on this section of the web.

<<20>>
```

</details>

### Step 883: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6347:
East  - Too dark to tell (room 6346)
South - Too dark to tell (room 6355)

<<20>>
```

</details>

### Step 884: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'On The Web'
Area: 'Arachnos'
Vnum: 6347  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
RRRRRRRRRRROOOOOOOOOOOOOAAAAAAAAAAAAAARR!  You hear the roar
of a powerful beast.  Dragon, you think.  You shiver in your boots
as you tiptoe on this section of the web.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6346.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6355.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 885: `Harnessimp: goto 6350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Ki-Rin Chamber [Room 6350]
  A wise ki-rin was entrapped here many years ago.  It is from her
that the ruler of this realm steals his magical strength.
The Ki-Rin smiles good-naturedly to you.

<<20>>
```

</details>

### Step 886: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Ki-Rin Chamber [Room 6350]
  A wise ki-rin was entrapped here many years ago.  It is from her
that the ruler of this realm steals his magical strength.
The Ki-Rin smiles good-naturedly to you.

<<20>>
```

</details>

### Step 887: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6350:
North - Too dark to tell (room 6345)

<<20>>
```

</details>

### Step 888: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The Ki-Rin Chamber'
Area: 'Arachnos'
Vnum: 6350  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A wise ki-rin was entrapped here many years ago.  It is from her
that the ruler of this realm steals his magical strength.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6345.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 889: `Harnessimp: look ki-rin`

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

### Step 890: `Harnessimp: stat mob ki-rin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle ki-rin
Vnum: 6315  Format: new  Race: human  Group: 0  Sex: female  Room: 6350
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 629/629  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 26  Class: mobile  Align: 1000  Gold: 8  Silver: 45  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d7  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 4
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Ki-Rin
Long  description: The Ki-Rin smiles good-naturedly to you.

<<20>>
```

</details>

### Step 891: `Harnessimp: goto 6355`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6355]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  To
the north you sense the heavy breathing of a fiery animal.

<<20>>
```

</details>

### Step 892: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6355]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  To
the north you sense the heavy breathing of a fiery animal.

<<20>>
```

</details>

### Step 893: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6355:
North - Too dark to tell (room 6347)
West  - Too dark to tell (room 6360)
Up    - Too dark to tell (room 6365)

<<20>>
```

</details>

### Step 894: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A Link in the Ethereal Web'
Area: 'Arachnos'
Vnum: 6355  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  To
the north you sense the heavy breathing of a fiery animal.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6347.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6360.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6365.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 895: `Harnessimp: goto 6360`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Yevaud's Lair [Room 6360]
  Yevaud, the Usurper of Midgaard, resides here.  A voice cries
out, "BEWARE, the Usurper of Midgaard lives here!  FLEE while you can!"
But even Yevaud has his master...or so you deduce.
Yevaud the Usurper of Midgaard is here, grinning evilly at you.

<<20>>
```

</details>

### Step 896: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Yevaud's Lair [Room 6360]
  Yevaud, the Usurper of Midgaard, resides here.  A voice cries
out, "BEWARE, the Usurper of Midgaard lives here!  FLEE while you can!"
But even Yevaud has his master...or so you deduce.
Yevaud the Usurper of Midgaard is here, grinning evilly at you.

<<20>>
```

</details>

### Step 897: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6360:
East  - Too dark to tell (room 6355)

<<20>>
```

</details>

### Step 898: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Yevaud's Lair'
Area: 'Arachnos'
Vnum: 6360  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Yevaud, the Usurper of Midgaard, resides here.  A voice cries
out, "BEWARE, the Usurper of Midgaard lives here!  FLEE while you can!"
But even Yevaud has his master...or so you deduce.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6355.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 899: `Harnessimp: look dragon`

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

### Step 900: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon Yevaud
Vnum: 6302  Format: new  Race: dragon  Group: 0  Sex: male  Room: 6360
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 533/533  Mana: 156/156  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 2  Silver: 333  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 40
Hit: 2  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 8
Act: npc sentinel scavenger stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: Yevaud
Long  description: Yevaud the Usurper of Midgaard is here, grinning evilly at you.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 901: `Harnessimp: goto 6365`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6365]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  A single
spider line lies to the north, while ghastly seemings are due
southward.  The grim entrance of Arachnos' Lair is downward.

<<20>>
```

</details>

### Step 902: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Link in the Ethereal Web [Room 6365]
  This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  A single
spider line lies to the north, while ghastly seemings are due
southward.  The grim entrance of Arachnos' Lair is downward.

<<20>>
```

</details>

### Step 903: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6365:
North - Too dark to tell (room 6371)
South - Too dark to tell (room 6366)
Up    - Too dark to tell (room 6390)
Down  - Too dark to tell (room 6355)

<<20>>
```

</details>

### Step 904: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A Link in the Ethereal Web'
Area: 'Arachnos'
Vnum: 6365  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is another link in the ethereal web.  Various creatures
seem to get caught (or hypnotized) by its sticky strands.  A single
spider line lies to the north, while ghastly seemings are due
southward.  The grim entrance of Arachnos' Lair is downward.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6366.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6390.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6355.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 905: `Harnessimp: goto 6366`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Donjonkeep [Room 6366]
  A dark path at the end of the web strand, you see ahead
a torch lit chamber where the souls of unavenged adventurers
come and gnash their teeth.  The howls and screams of many echo
through the hall ways.  You see one definite path ahead.

<<20>>
```

</details>

### Step 906: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entrance to the Donjonkeep [Room 6366]
  A dark path at the end of the web strand, you see ahead
a torch lit chamber where the souls of unavenged adventurers
come and gnash their teeth.  The howls and screams of many echo
through the hall ways.  You see one definite path ahead.

<<20>>
```

</details>

### Step 907: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6366:
East  - Too dark to tell (room 6367)

<<20>>
```

</details>

### Step 908: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Donjonkeep'
Area: 'Arachnos'
Vnum: 6366  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A dark path at the end of the web strand, you see ahead
a torch lit chamber where the souls of unavenged adventurers
come and gnash their teeth.  The howls and screams of many echo
through the hall ways.  You see one definite path ahead.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6367.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 909: `Harnessimp: goto 6367`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Guardian's Room [Room 6367]
  A chair sits here for a tireless guardian who ensures that no
soul escapes.  The room is undecorated.
The guardian is obviously not doing his job.

<<20>>
```

</details>

### Step 910: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Guardian's Room [Room 6367]
  A chair sits here for a tireless guardian who ensures that no
soul escapes.  The room is undecorated.
The guardian is obviously not doing his job.

<<20>>
```

</details>

### Step 911: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6367:
East  - Too dark to tell (room 6368)
West  - Too dark to tell (room 6366)

<<20>>
```

</details>

### Step 912: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Guardian's Room'
Area: 'Arachnos'
Vnum: 6367  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A chair sits here for a tireless guardian who ensures that no
soul escapes.  The room is undecorated.
Extra description keywords: 'chair'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6368.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6366.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 913: `Harnessimp: look guardian`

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

### Step 914: `Harnessimp: stat mob guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle guardian
Vnum: 6313  Format: new  Race: human  Group: 0  Sex: male  Room: 6367
Count: 1  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 269/269  Mana: 133/133  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 250  Gold: 0  Silver: 109  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 70
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The guardian
Long  description: The guardian is obviously not doing his job.

<<20>>
```

</details>

### Step 915: `Harnessimp: goto 6368`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Realm of the Hopeless [Room 6368]
  Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.

<<20>>
```

</details>

### Step 916: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Realm of the Hopeless [Room 6368]
  Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.

<<20>>
```

</details>

### Step 917: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6368:
East  - Too dark to tell (room 6369)
West  - Too dark to tell (room 6367)

<<20>>
```

</details>

### Step 918: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Realm of the Hopeless'
Area: 'Arachnos'
Vnum: 6368  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6369.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6367.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 919: `Harnessimp: goto 6369`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Realm of the Hopeless [Room 6369]
  Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.

<<20>>
```

</details>

### Step 920: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Realm of the Hopeless [Room 6369]
  Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.

<<20>>
```

</details>

### Step 921: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6369:
East  - Too dark to tell (room 6370)
West  - Too dark to tell (room 6368)

<<20>>
```

</details>

### Step 922: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Realm of the Hopeless'
Area: 'Arachnos'
Vnum: 6369  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here you see many misguided souls who think they still live.
They search for those who killed them without warrant, and seek the
free souls of living beings to inhabit and perhaps adventure once
more.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6368.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 923: `Harnessimp: goto 6370`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Donjonkeep [Room 6370]
  No souls have ever lived in this place.  The wails of slaves
and the howls of wolves are the only way you can describe the sounds
you hear.  The walls are thin and wispy.  The only light you receive
is the shimmering from the strand of the ethereal web you used to get
here.
The Donjonkeeper eyes you and wonders how pure your soul is.

<<20>>
```

</details>

### Step 924: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Donjonkeep [Room 6370]
  No souls have ever lived in this place.  The wails of slaves
and the howls of wolves are the only way you can describe the sounds
you hear.  The walls are thin and wispy.  The only light you receive
is the shimmering from the strand of the ethereal web you used to get
here.
The Donjonkeeper eyes you and wonders how pure your soul is.

<<20>>
```

</details>

### Step 925: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6370:
East  - Too dark to tell (room 6371)
West  - Too dark to tell (room 6369)

<<20>>
```

</details>

### Step 926: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Donjonkeep'
Area: 'Arachnos'
Vnum: 6370  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
No souls have ever lived in this place.  The wails of slaves
and the howls of wolves are the only way you can describe the sounds
you hear.  The walls are thin and wispy.  The only light you receive
is the shimmering from the strand of the ethereal web you used to get
here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6369.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 927: `Harnessimp: look donjonkeeper`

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

### Step 928: `Harnessimp: stat mob donjonkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle donjonkeeper
Vnum: 6312  Format: new  Race: human  Group: 0  Sex: male  Room: 6370
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 571/571  Mana: 173/173  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 1000  Gold: 1  Silver: 228  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 4
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Donjonkeeper
Long  description: The Donjonkeeper eyes you and wonders how pure your soul is.

<<20>>
```

</details>

### Step 929: `Harnessimp: goto 6371`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Single Spider Line [Room 6371]
  A single spider line supports you once more.  As you look
across the ether you seen a single shack up ahead with a light in
the window.  You sense a great evil coming from the east and feel
inclined to go back on the ethereal web and take your chances there.

<<20>>
```

</details>

### Step 930: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Single Spider Line [Room 6371]
  A single spider line supports you once more.  As you look
across the ether you seen a single shack up ahead with a light in
the window.  You sense a great evil coming from the east and feel
inclined to go back on the ethereal web and take your chances there.

<<20>>
```

</details>

### Step 931: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6371:
East  - Too dark to tell (room 6372)
West  - Too dark to tell (room 6370)

<<20>>
```

</details>

### Step 932: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Single Spider Line'
Area: 'Arachnos'
Vnum: 6371  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A single spider line supports you once more.  As you look
across the ether you seen a single shack up ahead with a light in
the window.  You sense a great evil coming from the east and feel
inclined to go back on the ethereal web and take your chances there.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6372.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 933: `Harnessimp: goto 6372`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Single Spider Line [Room 6372]
  A single spider line supports you once more.  The shack comes
closer into view and you are even more inclined to go back now.

<<20>>
```

</details>

### Step 934: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Single Spider Line [Room 6372]
  A single spider line supports you once more.  The shack comes
closer into view and you are even more inclined to go back now.

<<20>>
```

</details>

### Step 935: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6372:
East  - Too dark to tell (room 6373)
West  - Too dark to tell (room 6371)

<<20>>
```

</details>

### Step 936: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Single Spider Line'
Area: 'Arachnos'
Vnum: 6372  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A single spider line supports you once more.  The shack comes
closer into view and you are even more inclined to go back now.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6373.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 937: `Harnessimp: goto 6373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Hermit's Corner [Room 6373]
  Here you see evidence of a vagrant's abode.  The shack is to the
east, if you dare enter it.  You get the sneaking feeling you should
go back now.  The skies above you darken and roar with the laughter
of thunder.
The Hermit sits here and warns, "Go back before it's too late!"

<<20>>
```

</details>

### Step 938: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Hermit's Corner [Room 6373]
  Here you see evidence of a vagrant's abode.  The shack is to the
east, if you dare enter it.  You get the sneaking feeling you should
go back now.  The skies above you darken and roar with the laughter
of thunder.
The Hermit sits here and warns, "Go back before it's too late!"

<<20>>
```

</details>

### Step 939: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6373:
East  - Mahatma's Inescapable Trap (room 6380)
West  - Too dark to tell (room 6372)

<<20>>
```

</details>

### Step 940: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Hermit's Corner'
Area: 'Arachnos'
Vnum: 6373  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here you see evidence of a vagrant's abode.  The shack is to the
east, if you dare enter it.  You get the sneaking feeling you should
go back now.  The skies above you darken and roar with the laughter
of thunder.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6380.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6372.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 941: `Harnessimp: look hermit`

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

### Step 942: `Harnessimp: stat mob hermit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle hermit
Vnum: 6311  Format: new  Race: human  Group: 0  Sex: male  Room: 6373
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 93/93  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -400  Gold: 0  Silver: 30  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Hermit
Long  description: The Hermit sits here and warns, "Go back before it's too late!"

<<20>>
```

</details>

### Step 943: `Harnessimp: goto 6380`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mahatma's Inescapable Trap [Room 6380]
  Mahatma, that silly thief, is here, and he steals everything you
have.  He says, 'Here, have a quick trip to the Temple of Midgaard.'
He plunges a black dagger into your back ...
The lightning has stopped.

<<20>>
```

</details>

### Step 944: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mahatma's Inescapable Trap [Room 6380]
  Mahatma, that silly thief, is here, and he steals everything you
have.  He says, 'Here, have a quick trip to the Temple of Midgaard.'
He plunges a black dagger into your back ...

<<20>>
```

</details>

### Step 945: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6380:
None.

<<20>>
```

</details>

### Step 946: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Mahatma's Inescapable Trap'
Area: 'Arachnos'
Vnum: 6380  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
Mahatma, that silly thief, is here, and he steals everything you
have.  He says, 'Here, have a quick trip to the Temple of Midgaard.'
He plunges a black dagger into your back ...
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 947: `Harnessimp: goto 6390`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Entrance to the Arachnos' Lair [Room 6390]
  All strands inevitably lead here, the center of the web, the
entrance to Arachnos' Lair.

<<20>>
```

</details>

### Step 948: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Entrance to the Arachnos' Lair [Room 6390]
  All strands inevitably lead here, the center of the web, the
entrance to Arachnos' Lair.

<<20>>
```

</details>

### Step 949: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6390:
North - Too dark to tell (room 6391)
Down  - Too dark to tell (room 6365)

<<20>>
```

</details>

### Step 950: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Entrance to the Arachnos' Lair'
Area: 'Arachnos'
Vnum: 6390  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
All strands inevitably lead here, the center of the web, the
entrance to Arachnos' Lair.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6391.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6365.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 951: `Harnessimp: goto 6391`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Sticky Chamber [Room 6391]
  You can still bail out since your knees are shaking from the
anticipation (or is it fear?).  The sky is clear on this strand of
web, surprisingly unsticky.  The strand does not vibrate like the
others.  A few ballooning spiders pass by, cackling "You're gonna
die, you're gonna fry.  Good bye!"

<<20>>
```

</details>

### Step 952: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Sticky Chamber [Room 6391]
  You can still bail out since your knees are shaking from the
anticipation (or is it fear?).  The sky is clear on this strand of
web, surprisingly unsticky.  The strand does not vibrate like the
others.  A few ballooning spiders pass by, cackling "You're gonna
die, you're gonna fry.  Good bye!"

<<20>>
```

</details>

### Step 953: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6391:
North - Too dark to tell (room 6392)
South - Too dark to tell (room 6390)

<<20>>
```

</details>

### Step 954: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Sticky Chamber'
Area: 'Arachnos'
Vnum: 6391  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You can still bail out since your knees are shaking from the
anticipation (or is it fear?).  The sky is clear on this strand of
web, surprisingly unsticky.  The strand does not vibrate like the
others.  A few ballooning spiders pass by, cackling "You're gonna
die, you're gonna fry.  Good bye!"
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6392.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6390.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 955: `Harnessimp: goto 6392`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Great Door [Room 6392]
  Before you you see a large, web-like door.  Various designs
of ancient runes and names of Midgaard heroes are etched into
the webwork.  Perhaps lists of victims?  You can't tell.

<<20>>
```

</details>

### Step 956: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Great Door [Room 6392]
  Before you you see a large, web-like door.  Various designs
of ancient runes and names of Midgaard heroes are etched into
the webwork.  Perhaps lists of victims?  You can't tell.

<<20>>
```

</details>

### Step 957: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6392:
South - Too dark to tell (room 6391)

<<20>>
```

</details>

### Step 958: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Great Door'
Area: 'Arachnos'
Vnum: 6392  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Before you you see a large, web-like door.  Various designs
of ancient runes and names of Midgaard heroes are etched into
the webwork.  Perhaps lists of victims?  You can't tell.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6399.  Key: 0.  Exit flags: 3.
Keyword: 'door north'.  Description: (none).
Door: 2.  To: 6391.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 959: `Harnessimp: goto 6399`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Lair of Arachnos [Room 6399]
  This is the lair of the Empress Spider, Arachnos.  A lavishly
adorned rainbow web, her lair allows her to move to any universe
she wishes by using her magical strands to the Prime Material Plane.
Coffers upon coffers of gold, magical jewels and gems await.  Unfor-
tunately Arachnos is a baggy spider too, and webs all her treasures
to her beautiful silken body.
(Invis) Arachnos the Empress of Spiders welcomes you with an evil smile.

<<20>>
```

</details>

### Step 960: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Lair of Arachnos [Room 6399]
  This is the lair of the Empress Spider, Arachnos.  A lavishly
adorned rainbow web, her lair allows her to move to any universe
she wishes by using her magical strands to the Prime Material Plane.
Coffers upon coffers of gold, magical jewels and gems await.  Unfor-
tunately Arachnos is a baggy spider too, and webs all her treasures
to her beautiful silken body.
(Invis) Arachnos the Empress of Spiders welcomes you with an evil smile.

<<20>>
```

</details>

### Step 961: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6399:
None.

<<20>>
```

</details>

### Step 962: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Lair of Arachnos'
Area: 'Arachnos'
Vnum: 6399  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the lair of the Empress Spider, Arachnos.  A lavishly
adorned rainbow web, her lair allows her to move to any universe
she wishes by using her magical strands to the Prime Material Plane.
Coffers upon coffers of gold, magical jewels and gems await.  Unfor-
tunately Arachnos is a baggy spider too, and webs all her treasures
to her beautiful silken body.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 6392.  Key: 0.  Exit flags: 3.
Keyword: 'door south'.  Description: (none).

<<20>>
```

</details>

### Step 963: `Harnessimp: look spider`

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

### Step 964: `Harnessimp: stat mob spider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle spider empress arachnos
Vnum: 6314  Format: new  Race: human  Group: 0  Sex: female  Room: 6399
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 626/626  Mana: 160/160  Move: 100/100  Practices: 0
Lv: 26  Class: mobile  Align: -1000  Gold: 2  Silver: 234  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d7  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 12
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: Arachnos
Long  description: Arachnos the Empress of Spiders welcomes you with an evil smile.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 965: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1228, port 1228.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 966: `Harnessimp: rngseed 9008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 967: `Harnessimp: goto 7700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Bottom of the Rainbow [Room 7700]
  You are standing before a shimmering rainbow arching high up into the
sky.  You feel somehow separated from the natural world, even though the
temple spire is only a few meters below you.

<<20>>
```

</details>

### Step 968: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Bottom of the Rainbow [Room 7700]
  You are standing before a shimmering rainbow arching high up into the
sky.  You feel somehow separated from the natural world, even though the
temple spire is only a few meters below you.

<<20>>
```

</details>

### Step 969: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7700:
Up    - Too dark to tell (room 7701)
Down  - Too dark to tell (room 1036)

<<20>>
```

</details>

### Step 970: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Bottom of the Rainbow'
Area: 'Astral Plane'
Vnum: 7700  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing before a shimmering rainbow arching high up into the
sky.  You feel somehow separated from the natural world, even though the
temple spire is only a few meters below you.
Extra description keywords: 'rainbow'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7701.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends above you, fading out of existence only meters away.
Door: 5.  To: 1036.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can see the Temple of Midgaard below you.

<<20>>
```

</details>

### Step 971: `Harnessimp: goto 7701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7701]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you can barely make out the Temple
of Midgaard, which is now quite far away.

<<20>>
```

</details>

### Step 972: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7701]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you can barely make out the Temple
of Midgaard, which is now quite far away.

<<20>>
```

</details>

### Step 973: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7701:
Up    - Too dark to tell (room 7702)
Down  - The Bottom of the Rainbow (room 7700)

<<20>>
```

</details>

### Step 974: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the Rainbow'
Area: 'Astral Plane'
Vnum: 7701  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you can barely make out the Temple
of Midgaard, which is now quite far away.
Extra description keywords: 'rainbow'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7702.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends far above you, slowly fading into darkness.
Door: 5.  To: 7700.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends below you towards Midgaard.

<<20>>
```

</details>

### Step 975: `Harnessimp: goto 7702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7702]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you see the City of Midgaard and the
land surrounding it.  It seems to be miles below you.

<<20>>
```

</details>

### Step 976: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7702]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you see the City of Midgaard and the
land surrounding it.  It seems to be miles below you.

<<20>>
```

</details>

### Step 977: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7702:
Up    - Too dark to tell (room 7703)
Down  - Too dark to tell (room 7701)

<<20>>
```

</details>

### Step 978: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the Rainbow'
Area: 'Astral Plane'
Vnum: 7702  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the rainbow, surrounded by many beams of multicoloured
light.  Through the bottom of the rainbow you see the City of Midgaard and the
land surrounding it.  It seems to be miles below you.
Extra description keywords: 'rainbow'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7703.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends far above you, slowly fading into darkness.
Door: 5.  To: 7701.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends below you towards the land you once knew as home.

<<20>>
```

</details>

### Step 979: `Harnessimp: goto 7703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7703]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  The rainbow extends above and below you as far as you can see.

<<20>>
```

</details>

### Step 980: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7703]
  You are standing on the rainbow, surrounded by many beams of multicoloured
light.  The rainbow extends above and below you as far as you can see.

<<20>>
```

</details>

### Step 981: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7703:
Up    - Too dark to tell (room 7704)
Down  - Too dark to tell (room 7702)

<<20>>
```

</details>

### Step 982: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'On the Rainbow'
Area: 'Astral Plane'
Vnum: 7703  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the rainbow, surrounded by many beams of multicoloured
light.  The rainbow extends above and below you as far as you can see.
Extra description keywords: 'rainbow'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7704.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends far above you.  You see a glowing white light at the
rainbow's end.
Door: 5.  To: 7702.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends far below you, slowly fading into darkness.

<<20>>
```

</details>

### Step 983: `Harnessimp: goto 7704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7704]
  You are nearing the end of the rainbow.  The beams of multicoloured
light have begun to merge and solidify.  All around you you see glowing
starlike motes of dust.  Ahead of you is a bridge.

<<20>>
```

</details>

### Step 984: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow [Room 7704]
  You are nearing the end of the rainbow.  The beams of multicoloured
light have begun to merge and solidify.  All around you you see glowing
starlike motes of dust.  Ahead of you is a bridge.

<<20>>
```

</details>

### Step 985: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7704:
Up    - The Glowing Bridge at the Rainbow's End (room 7705)
Down  - Too dark to tell (room 7703)

<<20>>
```

</details>

### Step 986: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'On the Rainbow'
Area: 'Astral Plane'
Vnum: 7704  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are nearing the end of the rainbow.  The beams of multicoloured
light have begun to merge and solidify.  All around you you see glowing
starlike motes of dust.  Ahead of you is a bridge.
Extra description keywords: 'rainbow motes star stars dust bridge'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7705.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends above you, merging into a brilliant glowing
bridge.
Door: 5.  To: 7703.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The rainbow extends far below you, slowly fading into darkness.

<<20>>
```

</details>

### Step 987: `Harnessimp: goto 7705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Glowing Bridge at the Rainbow's End [Room 7705]
  After a long climb you have reached the end of the rainbow.  The brilliant
colours have twisted and merged into a beautiful glowing bridge that leads
toward a massive white gate to the north.  All around you is a soft, peaceful
glow interrupted only by the passing of starlike dust motes before your eyes.

<<20>>
```

</details>

### Step 988: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Glowing Bridge at the Rainbow's End [Room 7705]
  After a long climb you have reached the end of the rainbow.  The brilliant
colours have twisted and merged into a beautiful glowing bridge that leads
toward a massive white gate to the north.  All around you is a soft, peaceful
glow interrupted only by the passing of starlike dust motes before your eyes.

<<20>>
```

</details>

### Step 989: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7705:
North - The Astral Gate (room 7706)
Down  - Too dark to tell (room 7704)

<<20>>
```

</details>

### Step 990: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The Glowing Bridge at the Rainbow's End'
Area: 'Astral Plane'
Vnum: 7705  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
After a long climb you have reached the end of the rainbow.  The brilliant
colours have twisted and merged into a beautiful glowing bridge that leads
toward a massive white gate to the north.  All around you is a soft, peaceful
glow interrupted only by the passing of starlike dust motes before your eyes.
Extra description keywords: 'rainbow motes star stars dust bridge gate'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7706.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The bridge leads on to a massive white gate.  You see a large grey figure
standing there.
Door: 5.  To: 7704.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The bridge disassociates into a beautiful spectrum of colours that
drop out of sight below you.

<<20>>
```

</details>

### Step 991: `Harnessimp: goto 7706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Astral Gate [Room 7706]
  Here the bridge ends before a massive, pearly-coloured gate beyond which
you can see a field of blackness filled with silvery snake-like tendrils,
stars, and occasional flashes of of light.
(White Aura) A grey figure guards the entrance to the astral plane.

<<20>>
```

</details>

### Step 992: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Astral Gate [Room 7706]
  Here the bridge ends before a massive, pearly-coloured gate beyond which
you can see a field of blackness filled with silvery snake-like tendrils,
stars, and occasional flashes of of light.
(White Aura) A grey figure guards the entrance to the astral plane.

<<20>>
```

</details>

### Step 993: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7706:
South - The Glowing Bridge at the Rainbow's End (room 7705)

<<20>>
```

</details>

### Step 994: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Astral Gate'
Area: 'Astral Plane'
Vnum: 7706  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here the bridge ends before a massive, pearly-coloured gate beyond which
you can see a field of blackness filled with silvery snake-like tendrils,
stars, and occasional flashes of of light.
Extra description keywords: 'gate plaque'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7707.  Key: -1.  Exit flags: 3.
Keyword: 'gate'.  Description: Through the gate you see a massive field of blackness that extends as far
as you can see.
Door: 2.  To: 7705.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The bridge extends towards the rainbow, which drops out of sight
below you.

<<20>>
```

</details>

### Step 995: `Harnessimp: look astral`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You see a slate grey vaguely humanoid shape, devoid of any true features.
It stands before you with arms folded, seemingly uninterested in you.
The Astral Guardian is in excellent condition.

The Astral Guardian is using:
<wielded>           a massive slate-grey sledgehammer

<<20>>
```

</details>

### Step 996: `Harnessimp: stat mob astral`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle astral guardian
Vnum: 7700  Format: new  Race: human  Group: 0  Sex: none  Room: 7706
Count: 1  Killed: 0
Str: 23(23)  Int: 19(19)  Wis: 20(20)  Dex: 20(19)  Con: 22(22)
Hp: 1569/1569  Mana: 167/167  Move: 100/100  Practices: 0
Lv: 37  Class: mobile  Align: 0  Gold: 36  Silver: 2535  Exp: 0
Armor: pierce: -160  bash: -160  slash: -160  magic: 10
Hit: 3  Dam: 25  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 3d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 81
Act: npc sentinel warrior
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sanctuary prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Astral Guardian
Long  description: A grey figure guards the entrance to the astral plane.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 37.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 37.

<<20>>
```

</details>

### Step 997: `Harnessimp: goto 7707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Into the Astral Plane [Room 7707]
  You step through the gate, and into another reality...

   You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, although it is not too late to return
through the gate to the south.

<<20>>
```

</details>

### Step 998: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Into the Astral Plane [Room 7707]
  You step through the gate, and into another reality...

   You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, although it is not too late to return
through the gate to the south.

<<20>>
```

</details>

### Step 999: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7707:
North - Too dark to tell (room 7708)
East  - Too dark to tell (room 7709)
West  - Too dark to tell (room 7710)
Up    - Too dark to tell (room 7711)
Down  - Too dark to tell (room 7712)

<<20>>
```

</details>

### Step 1000: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (28 lines).

<details><summary>output</summary>

```text
Name: 'Into the Astral Plane'
Area: 'Astral Plane'
Vnum: 7707  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You step through the gate, and into another reality...

   You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, although it is not too late to return
through the gate to the south.
Extra description keywords: 'gate'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7708.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7706.  Key: -1.  Exit flags: 3.
Keyword: 'gate'.  Description: The astral gate leads back to your world.
Door: 3.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1001: `Harnessimp: goto 7708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7708]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1002: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7708]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1003: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7708:
East  - Too dark to tell (room 7714)
South - Too dark to tell (room 7713)
West  - Too dark to tell (room 7710)
Up    - Too dark to tell (room 7712)
Down  - Too dark to tell (room 7707)

<<20>>
```

</details>

### Step 1004: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Exploring the Astral Plane'
Area: 'Astral Plane'
Vnum: 7708  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7707.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1005: `Harnessimp: goto 7709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7709]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1006: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7709]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1007: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7709:
North - Too dark to tell (room 7714)
South - Too dark to tell (room 7716)
West  - Too dark to tell (room 7710)
Up    - Too dark to tell (room 7711)
Down  - Too dark to tell (room 7707)

<<20>>
```

</details>

### Step 1008: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Exploring the Astral Plane'
Area: 'Astral Plane'
Vnum: 7709  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7707.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1009: `Harnessimp: goto 7710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7710]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1010: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7710]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1011: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7710:
East  - Too dark to tell (room 7713)
South - Too dark to tell (room 7708)
West  - Too dark to tell (room 7715)
Up    - Too dark to tell (room 7709)
Down  - Too dark to tell (room 7707)

<<20>>
```

</details>

### Step 1012: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Exploring the Astral Plane'
Area: 'Astral Plane'
Vnum: 7710  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7708.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7707.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1013: `Harnessimp: goto 7711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7711]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1014: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7711]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1015: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7711:
North - Too dark to tell (room 7712)
East  - Too dark to tell (room 7716)
South - Too dark to tell (room 7717)
West  - Too dark to tell (room 7709)
Down  - Too dark to tell (room 7707)

<<20>>
```

</details>

### Step 1016: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Exploring the Astral Plane'
Area: 'Astral Plane'
Vnum: 7711  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7707.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1017: `Harnessimp: goto 7712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7712]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1018: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Exploring the Astral Plane [Room 7712]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.

<<20>>
```

</details>

### Step 1019: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7712:
North - Too dark to tell (room 7707)
East  - Too dark to tell (room 7708)
West  - Too dark to tell (room 7715)
Up    - Too dark to tell (room 7717)
Down  - Too dark to tell (room 7711)

<<20>>
```

</details>

### Step 1020: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Exploring the Astral Plane'
Area: 'Astral Plane'
Vnum: 7712  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is very disorienting, and it is difficult to maintain your
bearings and sense of direction.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7707.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7708.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1021: `Harnessimp: goto 7713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7713]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1022: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7713]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1023: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7713:
North - Too dark to tell (room 7720)
East  - Too dark to tell (room 7715)
South - Too dark to tell (room 7710)
West  - Too dark to tell (room 7718)
Up    - Too dark to tell (room 7714)
Down  - Too dark to tell (room 7708)

<<20>>
```

</details>

### Step 1024: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'Roaming the Astral Plane'
Area: 'Astral Plane'
Vnum: 7713  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7718.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7708.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1025: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1026: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7722
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 130/130  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1027: `Harnessimp: goto 7714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7714]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1028: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7714]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1029: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7714:
North - Too dark to tell (room 7717)
East  - Too dark to tell (room 7719)
South - Too dark to tell (room 7709)
West  - Too dark to tell (room 7713)
Up    - Too dark to tell (room 7718)
Down  - Too dark to tell (room 7708)

<<20>>
```

</details>

### Step 1030: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'Roaming the Astral Plane'
Area: 'Astral Plane'
Vnum: 7714  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7718.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7708.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1031: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1032: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7714
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 132/132  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 8  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1033: `Harnessimp: goto 7715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7715]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1034: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7715]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1035: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7715:
North - Too dark to tell (room 7722)
East  - Too dark to tell (room 7712)
South - Too dark to tell (room 7716)
West  - Too dark to tell (room 7720)
Up    - Too dark to tell (room 7713)
Down  - Too dark to tell (room 7710)

<<20>>
```

</details>

### Step 1036: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Roaming the Astral Plane'
Area: 'Astral Plane'
Vnum: 7715  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1037: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1038: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7715
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 130/130  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1039: `Harnessimp: goto 7716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7716]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1040: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7716]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1041: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7716:
North - Too dark to tell (room 7719)
East  - Too dark to tell (room 7715)
South - Too dark to tell (room 7721)
West  - Too dark to tell (room 7709)
Up    - Too dark to tell (room 7711)
Down  - Too dark to tell (room 7717)

<<20>>
```

</details>

### Step 1042: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Roaming the Astral Plane'
Area: 'Astral Plane'
Vnum: 7716  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1043: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1044: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7716
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 126/126  Mana: 130/130  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 18  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1045: `Harnessimp: goto 7717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7717]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1046: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Roaming the Astral Plane [Room 7717]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1047: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7717:
North - Too dark to tell (room 7712)
East  - Too dark to tell (room 7711)
South - Too dark to tell (room 7716)
West  - Too dark to tell (room 7722)
Up    - Too dark to tell (room 7721)
Down  - Too dark to tell (room 7714)

<<20>>
```

</details>

### Step 1048: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Roaming the Astral Plane'
Area: 'Astral Plane'
Vnum: 7717  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is somewhat disorienting, though your instincts say you are
close to home.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1049: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1050: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7717
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 127/127  Mana: 133/133  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 15  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1051: `Harnessimp: goto 7718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7718]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.

<<20>>
```

</details>

### Step 1052: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7718]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.

<<20>>
```

</details>

### Step 1053: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7718:
North - Too dark to tell (room 7709)
East  - Too dark to tell (room 7736)
South - Too dark to tell (room 7719)
West  - Too dark to tell (room 7713)
Up    - Too dark to tell (room 7733)
Down  - Too dark to tell (room 7714)

<<20>>
```

</details>

### Step 1054: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Wandering the Astral Plane'
Area: 'Astral Plane'
Vnum: 7718  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7736.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 2.  To: 7719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1055: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1056: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7722
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 130/130  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1057: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands almost as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.
A githyanki hunter is in excellent condition.

A githyanki hunter is using:
<wielded>           a silvery dagger

<<20>>
```

</details>

### Step 1058: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki hunter
Vnum: 7705  Format: new  Race: human  Group: 0  Sex: male  Room: 7718
Count: 4  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 127/127  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 0  Silver: 71  Exp: 0
Armor: pierce: -5  bash: -5  slash: -5  magic: 55
Hit: 2  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden infrared sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki hunter
Long  description: A githyanki hunter searches for signs of the githzerai.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 1059: `Harnessimp: goto 7719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7719]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1060: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7719]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1061: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7719:
North - Too dark to tell (room 7714)
East  - Too dark to tell (room 7718)
South - Too dark to tell (room 7710)
West  - Too dark to tell (room 7716)
Up    - Too dark to tell (room 7734)
Down  - Too dark to tell (room 7738)

<<20>>
```

</details>

### Step 1062: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Wandering the Astral Plane'
Area: 'Astral Plane'
Vnum: 7719  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7714.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7718.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7710.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7738.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.

<<20>>
```

</details>

### Step 1063: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1064: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7719
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 127/127  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 16  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1065: `Harnessimp: goto 7720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7720]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
The soulless one wanders mindlessly.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1066: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7720]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
The soulless one wanders mindlessly.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1067: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7720:
North - Too dark to tell (room 7711)
East  - Too dark to tell (room 7740)
South - Too dark to tell (room 7721)
West  - Too dark to tell (room 7713)
Up    - Too dark to tell (room 7715)
Down  - Too dark to tell (room 7735)

<<20>>
```

</details>

### Step 1068: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Wandering the Astral Plane'
Area: 'Astral Plane'
Vnum: 7720  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7711.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7740.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 2.  To: 7721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7713.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1069: `Harnessimp: look stalker`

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

### Step 1070: `Harnessimp: stat mob stalker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle stalker invisible
Vnum: 7703  Format: new  Race: human  Group: 0  Sex: none  Room: 7720
Count: 4  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 272/272  Mana: 141/141  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 200  Gold: 0  Silver: 40  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: An invisible stalker
Long  description: You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1071: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1072: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7720
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 131/131  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1073: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands almost as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.
A githyanki hunter is in excellent condition.

A githyanki hunter is using:
<wielded>           a silvery dagger

<<20>>
```

</details>

### Step 1074: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki hunter
Vnum: 7705  Format: new  Race: human  Group: 0  Sex: male  Room: 7720
Count: 4  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 130/130  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 0  Silver: 50  Exp: 0
Armor: pierce: -5  bash: -5  slash: -5  magic: 55
Hit: 2  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden infrared sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki hunter
Long  description: A githyanki hunter searches for signs of the githzerai.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 1075: `Harnessimp: goto 7721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7721]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1076: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7721]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1077: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7721:
North - Too dark to tell (room 7720)
East  - Too dark to tell (room 7716)
South - Too dark to tell (room 7742)
West  - Too dark to tell (room 7733)
Up    - Too dark to tell (room 7712)
Down  - Too dark to tell (room 7717)

<<20>>
```

</details>

### Step 1078: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Wandering the Astral Plane'
Area: 'Astral Plane'
Vnum: 7721  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7716.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7742.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 3.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1079: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1080: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7721
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 135/135  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1081: `Harnessimp: goto 7722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7722]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1082: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Wandering the Astral Plane [Room 7722]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1083: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7722:
North - Too dark to tell (room 7744)
South - Too dark to tell (room 7717)
West  - Too dark to tell (room 7715)
Up    - Too dark to tell (room 7734)
Down  - Too dark to tell (room 7712)

<<20>>
```

</details>

### Step 1084: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'Wandering the Astral Plane'
Area: 'Astral Plane'
Vnum: 7722  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is highly disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7744.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 2.  To: 7717.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7715.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7712.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1085: `Harnessimp: look soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This unfortunate being has had its very soul torn from its body.  It now roams
mindlessly, unaware of its surroundings.
A poor soulless being is in excellent condition.

A poor soulless being is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1086: `Harnessimp: stat mob soulless`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle soulless one
Vnum: 7704  Format: new  Race: human  Group: 0  Sex: none  Room: 7722
Count: 10  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 130/130  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 0  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A poor soulless being
Long  description: The soulless one wanders mindlessly.

<<20>>
```

</details>

### Step 1087: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands almost as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.
A githyanki hunter is in excellent condition.

A githyanki hunter is using:
<wielded>           a silvery dagger

<<20>>
```

</details>

### Step 1088: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki hunter
Vnum: 7705  Format: new  Race: human  Group: 0  Sex: male  Room: 7722
Count: 4  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 131/131  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 0  Silver: 74  Exp: 0
Armor: pierce: -5  bash: -5  slash: -5  magic: 55
Hit: 2  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden infrared sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki hunter
Long  description: A githyanki hunter searches for signs of the githzerai.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 1089: `Harnessimp: goto 7723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7723]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1090: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7723]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1091: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7723:
North - Too dark to tell (room 7724)
East  - Too dark to tell (room 7732)
South - Too dark to tell (room 7735)
West  - Too dark to tell (room 7737)
Up    - Too dark to tell (room 7728)
Down  - Too dark to tell (room 7726)

<<20>>
```

</details>

### Step 1092: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Travelling the Astral Plane'
Area: 'Astral Plane'
Vnum: 7723  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7737.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 4.  To: 7728.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1093: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki warrior is in excellent condition.

A githyanki warrior is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1094: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki warrior
Vnum: 7706  Format: new  Race: human  Group: 0  Sex: male  Room: 7723
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 217/217  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 0  Silver: 95  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 48
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki warrior
Long  description: You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1095: `Harnessimp: goto 7724`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7724]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1096: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7724]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
A githyanki hunter searches for signs of the githzerai.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1097: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7724:
North - Too dark to tell (room 7725)
East  - Too dark to tell (room 7723)
South - Too dark to tell (room 7733)
West  - Too dark to tell (room 7730)
Up    - Too dark to tell (room 7729)
Down  - Too dark to tell (room 7739)

<<20>>
```

</details>

### Step 1098: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Travelling the Astral Plane'
Area: 'Astral Plane'
Vnum: 7724  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7739.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.

<<20>>
```

</details>

### Step 1099: `Harnessimp: look stalker`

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

### Step 1100: `Harnessimp: stat mob stalker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle stalker invisible
Vnum: 7703  Format: new  Race: human  Group: 0  Sex: none  Room: 7724
Count: 4  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 275/275  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 200  Gold: 0  Silver: 34  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: An invisible stalker
Long  description: You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1101: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands almost as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.
A githyanki hunter is in excellent condition.

A githyanki hunter is using:
<wielded>           a silvery dagger

<<20>>
```

</details>

### Step 1102: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki hunter
Vnum: 7705  Format: new  Race: human  Group: 0  Sex: male  Room: 7724
Count: 4  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 129/129  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 0  Silver: 43  Exp: 0
Armor: pierce: -5  bash: -5  slash: -5  magic: 55
Hit: 2  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden infrared sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki hunter
Long  description: A githyanki hunter searches for signs of the githzerai.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 1103: `Harnessimp: goto 7725`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7725]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.

<<20>>
```

</details>

### Step 1104: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7725]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.

<<20>>
```

</details>

### Step 1105: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7725:
North - Too dark to tell (room 7730)
East  - Too dark to tell (room 7734)
South - Too dark to tell (room 7728)
West  - Too dark to tell (room 7724)
Up    - Too dark to tell (room 7727)
Down  - Too dark to tell (room 7741)

<<20>>
```

</details>

### Step 1106: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Travelling the Astral Plane'
Area: 'Astral Plane'
Vnum: 7725  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7728.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7741.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.

<<20>>
```

</details>

### Step 1107: `Harnessimp: goto 7726`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7726]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1108: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7726]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
(Invis) You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1109: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7726:
North - Too dark to tell (room 7723)
East  - Too dark to tell (room 7731)
South - Too dark to tell (room 7743)
West  - Too dark to tell (room 7727)
Up    - Too dark to tell (room 7729)
Down  - Too dark to tell (room 7735)

<<20>>
```

</details>

### Step 1110: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Travelling the Astral Plane'
Area: 'Astral Plane'
Vnum: 7726  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7743.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 3.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1111: `Harnessimp: look stalker`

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

### Step 1112: `Harnessimp: stat mob stalker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle stalker invisible
Vnum: 7703  Format: new  Race: human  Group: 0  Sex: none  Room: 7726
Count: 4  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 263/263  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 200  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: An invisible stalker
Long  description: You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1113: `Harnessimp: goto 7727`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7727]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1114: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Travelling the Astral Plane [Room 7727]
  You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1115: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7727:
North - Too dark to tell (room 7725)
East  - Too dark to tell (room 7731)
South - Too dark to tell (room 7733)
West  - Too dark to tell (room 7732)
Up    - Too dark to tell (room 7744)
Down  - Too dark to tell (room 7726)

<<20>>
```

</details>

### Step 1116: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Travelling the Astral Plane'
Area: 'Astral Plane'
Vnum: 7727  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself floating in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting.  Nearby you see a large silvery
strand of light.
   Most exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7744.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a tangible strand of silvery light.
Door: 5.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1117: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki warrior is in excellent condition.

A githyanki warrior is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1118: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki warrior
Vnum: 7706  Format: new  Race: human  Group: 0  Sex: male  Room: 7727
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 217/217  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 0  Silver: 70  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 48
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki warrior
Long  description: You see a humanoid figure clad in splinted armor.

<<20>>
```

</details>

### Step 1119: `Harnessimp: goto 7728`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7728]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1120: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7728]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1121: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7728:
North - Too dark to tell (room 7723)
East  - Too dark to tell (room 7725)
South - Too dark to tell (room 7734)
West  - Too dark to tell (room 7747)
Up    - Too dark to tell (room 7709)
Down  - Too dark to tell (room 7745)

<<20>>
```

</details>

### Step 1122: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Traversing the Astral Plane'
Area: 'Astral Plane'
Vnum: 7728  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 4.  To: 7709.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.

<<20>>
```

</details>

### Step 1123: `Harnessimp: goto 7729`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7729]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1124: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7729]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1125: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7729:
North - Too dark to tell (room 7735)
East  - Too dark to tell (room 7746)
South - Too dark to tell (room 7726)
West  - Too dark to tell (room 7724)
Up    - Too dark to tell (room 7749)
Down  - Too dark to tell (room 7730)

<<20>>
```

</details>

### Step 1126: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Traversing the Astral Plane'
Area: 'Astral Plane'
Vnum: 7729  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 2.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 5.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1127: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1128: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki lich queen
Vnum: 7713  Format: new  Race: human  Group: 0  Sex: female  Room: 7777
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 894/894  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -750  Gold: 29  Silver: 935  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 5  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 39
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic detect_hidden sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lich-queen
Long  description: The evil lich-queen of the Gith reaches out to destroy you.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1129: `Harnessimp: goto 7730`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7730]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1130: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7730]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1131: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7730:
North - Too dark to tell (room 7747)
East  - Too dark to tell (room 7745)
South - Too dark to tell (room 7729)
West  - Too dark to tell (room 7724)
Up    - Too dark to tell (room 7733)
Down  - Too dark to tell (room 7725)

<<20>>
```

</details>

### Step 1132: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Traversing the Astral Plane'
Area: 'Astral Plane'
Vnum: 7730  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 1.  To: 7745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 2.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1133: `Harnessimp: look stalker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1134: `Harnessimp: stat mob stalker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle stalker invisible
Vnum: 7703  Format: new  Race: human  Group: 0  Sex: none  Room: 7745
Count: 4  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 266/266  Mana: 136/136  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 200  Gold: 0  Silver: 27  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: An invisible stalker
Long  description: You see a wavy distortion in the air.

<<20>>
```

</details>

### Step 1135: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands a full foot taller
than a normal man.  His features are obscured by a suit of ornately designed
splinted armor -- you only hear the hissing of his breath and the scraping
of his sword against its scabbard as it is unsheathed.
A githyanki knight is in excellent condition.

A githyanki knight is using:
<worn on torso>     a splint mail vest
<worn on legs>      a splint mail skirt
<worn on arms>      a pair of splint mail sleeves
<wielded>           a thin two-handed sword

<<20>>
```

</details>

### Step 1136: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki knight
Vnum: 7708  Format: new  Race: human  Group: 0  Sex: male  Room: 7730
Count: 2  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 575/575  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -500  Gold: 3  Silver: 90  Exp: 0
Armor: pierce: -129  bash: -129  slash: -129  magic: 40
Hit: 3  Dam: 12  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 4  Carry weight: 97
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki knight
Long  description: A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1137: `Harnessimp: goto 7731`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7731]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1138: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7731]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1139: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7731:
North - Too dark to tell (room 7732)
East  - Too dark to tell (room 7746)
South - Too dark to tell (room 7734)
West  - Too dark to tell (room 7748)
Up    - Too dark to tell (room 7727)
Down  - Too dark to tell (room 7726)

<<20>>
```

</details>

### Step 1140: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Traversing the Astral Plane'
Area: 'Astral Plane'
Vnum: 7731  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 2.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 4.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1141: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1142: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki lich queen
Vnum: 7713  Format: new  Race: human  Group: 0  Sex: female  Room: 7777
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 894/894  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -750  Gold: 29  Silver: 935  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 5  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 39
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic detect_hidden sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lich-queen
Long  description: The evil lich-queen of the Gith reaches out to destroy you.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1143: `Harnessimp: goto 7732`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7732]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1144: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Traversing the Astral Plane [Room 7732]
  You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1145: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7732:
North - Too dark to tell (room 7749)
East  - Too dark to tell (room 7723)
South - Too dark to tell (room 7748)
West  - Too dark to tell (room 7731)
Up    - Too dark to tell (room 7727)
Down  - Too dark to tell (room 7735)

<<20>>
```

</details>

### Step 1146: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Traversing the Astral Plane'
Area: 'Astral Plane'
Vnum: 7732  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself deep within in a dark field filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is extremely disorienting, and you are having trouble
keeping your sense of direction.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 1.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into the depths.
Door: 3.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1147: `Harnessimp: goto 7733`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7733]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1148: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7733]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1149: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7733:
North - Too dark to tell (room 7718)
South - Too dark to tell (room 7721)
West  - Too dark to tell (room 7724)
Up    - Too dark to tell (room 7730)
Down  - Too dark to tell (room 7727)

<<20>>
```

</details>

### Step 1150: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'Lost in the Astral Plane'
Area: 'Astral Plane'
Vnum: 7733  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7718.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1151: `Harnessimp: look nightmare`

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

### Step 1152: `Harnessimp: stat mob nightmare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle nightmare
Vnum: 7701  Format: new  Race: human  Group: 0  Sex: none  Room: 7733
Count: 2  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 302/302  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: -950  Gold: 0  Silver: 170  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: A pitch-black nightmare
Long  description: A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1153: `Harnessimp: goto 7734`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7734]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
(Translucent) A ghost wanders here, intent on destroying all life.
A small githyanki laughs at you through fanged teeth.
A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1154: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7734]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
(Translucent) A ghost wanders here, intent on destroying all life.
A small githyanki laughs at you through fanged teeth.
A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1155: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7734:
North - Too dark to tell (room 7719)
East  - Too dark to tell (room 7728)
West  - Too dark to tell (room 7722)
Up    - Too dark to tell (room 7725)
Down  - Too dark to tell (room 7731)

<<20>>
```

</details>

### Step 1156: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'Lost in the Astral Plane'
Area: 'Astral Plane'
Vnum: 7734  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 1.  To: 7728.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1157: `Harnessimp: look nightmare`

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

### Step 1158: `Harnessimp: stat mob nightmare`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle nightmare
Vnum: 7701  Format: new  Race: human  Group: 0  Sex: none  Room: 7734
Count: 2  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 305/305  Mana: 143/143  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: -950  Gold: 1  Silver: 271  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: A pitch-black nightmare
Long  description: A nightmare is here, kicking at you with its flaming hooves.

<<20>>
```

</details>

### Step 1159: `Harnessimp: goto 7735`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7735]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1160: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Lost in the Astral Plane [Room 7735]
  You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.

<<20>>
```

</details>

### Step 1161: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7735:
East  - Too dark to tell (room 7732)
South - Too dark to tell (room 7726)
West  - Too dark to tell (room 7720)
Up    - Too dark to tell (room 7729)
Down  - Too dark to tell (room 7723)

<<20>>
```

</details>

### Step 1162: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'Lost in the Astral Plane'
Area: 'Astral Plane'
Vnum: 7735  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself in in a field of blackness, filled with tiny tendrils
of silvery light and insubstantial shining motes of dust.  The weightlessness
of this environment is incredibly disorienting, and you are having trouble
keeping your senses straight.
   All exits lead off into the astral field.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 2.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 3.  To: 7720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 4.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.
Door: 5.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads off into infinity.

<<20>>
```

</details>

### Step 1163: `Harnessimp: goto 7736`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7736]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1164: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7736]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1165: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7736:
North - Too dark to tell (room 7718)
Down  - Too dark to tell (room 7737)

<<20>>
```

</details>

### Step 1166: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7736  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7718.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.
Door: 5.  To: 7737.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.

<<20>>
```

</details>

### Step 1167: `Harnessimp: goto 7737`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7737]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1168: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7737]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1169: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7737:
East  - Too dark to tell (room 7736)
West  - Too dark to tell (room 7723)

<<20>>
```

</details>

### Step 1170: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7737  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7736.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.
Door: 3.  To: 7723.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.

<<20>>
```

</details>

### Step 1171: `Harnessimp: goto 7738`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7738]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1172: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7738]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1173: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7738:
North - Too dark to tell (room 7739)
Up    - Too dark to tell (room 7719)

<<20>>
```

</details>

### Step 1174: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7738  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7739.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.
Door: 4.  To: 7719.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.

<<20>>
```

</details>

### Step 1175: `Harnessimp: goto 7739`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7739]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1176: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7739]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1177: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7739:
North - Too dark to tell (room 7738)
South - Too dark to tell (room 7724)

<<20>>
```

</details>

### Step 1178: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7739  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7738.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.
Door: 2.  To: 7724.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.

<<20>>
```

</details>

### Step 1179: `Harnessimp: goto 7740`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7740]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1180: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7740]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1181: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7740:
North - Too dark to tell (room 7720)
South - Too dark to tell (room 7741)

<<20>>
```

</details>

### Step 1182: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7740  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7720.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.
Door: 2.  To: 7741.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.

<<20>>
```

</details>

### Step 1183: `Harnessimp: goto 7741`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7741]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1184: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7741]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1185: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7741:
East  - Too dark to tell (room 7725)
West  - Too dark to tell (room 7740)

<<20>>
```

</details>

### Step 1186: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7741  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7725.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.
Door: 3.  To: 7740.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.

<<20>>
```

</details>

### Step 1187: `Harnessimp: goto 7742`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7742]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1188: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7742]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1189: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7742:
North - Too dark to tell (room 7743)
East  - Too dark to tell (room 7721)

<<20>>
```

</details>

### Step 1190: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7742  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7743.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.
Door: 1.  To: 7721.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.

<<20>>
```

</details>

### Step 1191: `Harnessimp: goto 7743`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7743]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1192: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7743]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.

<<20>>
```

</details>

### Step 1193: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7743:
North - Too dark to tell (room 7742)
Up    - Too dark to tell (room 7726)

<<20>>
```

</details>

### Step 1194: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7743  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7742.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The strand of light twists and turns out of sight.
Door: 4.  To: 7726.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.

<<20>>
```

</details>

### Step 1195: `Harnessimp: goto 7744`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7744]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.
A githyanki hunter searches for signs of the githzerai.

<<20>>
```

</details>

### Step 1196: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Walking the Silvery Strand [Room 7744]
  You are standing atop a silvery strand of light that twists and turns
through the astral field.
A githyanki hunter searches for signs of the githzerai.

<<20>>
```

</details>

### Step 1197: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7744:
West  - Too dark to tell (room 7722)
Down  - Too dark to tell (room 7727)

<<20>>
```

</details>

### Step 1198: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Walking the Silvery Strand'
Area: 'Astral Plane'
Vnum: 7744  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing atop a silvery strand of light that twists and turns
through the astral field.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 7722.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the infinite expanse of the astral field.
Door: 5.  To: 7727.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the endless expanse of the astral field.

<<20>>
```

</details>

### Step 1199: `Harnessimp: goto 7745`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7745]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
(Translucent) A ghost wanders here, intent on destroying all life.

<<20>>
```

</details>

### Step 1200: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7745]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
(Translucent) A ghost wanders here, intent on destroying all life.

<<20>>
```

</details>

### Step 1201: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7745:
North - Too dark to tell (room 7746)
East  - Too dark to tell (room 7730)
West  - Too dark to tell (room 7749)
Up    - Inside the Githyanki Keep (room 7750)
Down  - Too dark to tell (room 7728)

<<20>>
```

</details>

### Step 1202: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Deep Within the Astral Plane'
Area: 'Astral Plane'
Vnum: 7745  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 1.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 2.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.
Door: 3.  To: 7749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 4.  To: 7750.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Through the nexial link you can see a stony keep.
Door: 5.  To: 7728.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.

<<20>>
```

</details>

### Step 1203: `Harnessimp: look ghost`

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

### Step 1204: `Harnessimp: stat mob ghost`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle ghost
Vnum: 7715  Format: new  Race: human  Group: 0  Sex: none  Room: 7745
Count: 3  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 255/255  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 16  Class: mobile  Align: -1000  Gold: 0  Silver: 60  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared flying pass_door
Master: (none)  Leader: (none)  Pet: (none)
Short description: An insubstantial ghost
Long  description: A ghost wanders here, intent on destroying all life.
Mobile has special procedure spec_cast_undead.

<<20>>
```

</details>

### Step 1205: `Harnessimp: goto 7746`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7746]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
A small githyanki laughs at you through fanged teeth.
A night hag reaches out to steal your soul.

<<20>>
```

</details>

### Step 1206: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7746]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
A small githyanki laughs at you through fanged teeth.
A night hag reaches out to steal your soul.

<<20>>
```

</details>

### Step 1207: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7746:
North - Too dark to tell (room 7733)
South - Too dark to tell (room 7745)
West  - Too dark to tell (room 7747)
Up    - Too dark to tell (room 7729)
Down  - Too dark to tell (room 7731)

<<20>>
```

</details>

### Step 1208: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Deep Within the Astral Plane'
Area: 'Astral Plane'
Vnum: 7746  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7733.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 1.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.
Door: 2.  To: 7745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 3.  To: 7747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 4.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 5.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.

<<20>>
```

</details>

### Step 1209: `Harnessimp: look night`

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

### Step 1210: `Harnessimp: stat mob night`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle night hag
Vnum: 7702  Format: new  Race: human  Group: 0  Sex: female  Room: 7746
Count: 1  Killed: 0
Str: 16(16)  Int: 20(20)  Wis: 17(17)  Dex: 18(18)  Con: 17(17)
Hp: 480/480  Mana: 225/225  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 8  Silver: 92  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: -10
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: An evil night hag
Long  description: A night hag reaches out to steal your soul.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1211: `Harnessimp: goto 7747`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7747]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.

<<20>>
```

</details>

### Step 1212: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7747]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.

<<20>>
```

</details>

### Step 1213: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7747:
North - Too dark to tell (room 7734)
East  - Too dark to tell (room 7746)
South - Too dark to tell (room 7730)
West  - Too dark to tell (room 7728)
Down  - Too dark to tell (room 7748)

<<20>>
```

</details>

### Step 1214: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Deep Within the Astral Plane'
Area: 'Astral Plane'
Vnum: 7747  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7734.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 1.  To: 7746.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 2.  To: 7730.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 3.  To: 7728.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 4.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.
Door: 5.  To: 7748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.

<<20>>
```

</details>

### Step 1215: `Harnessimp: look ghost`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1216: `Harnessimp: stat mob ghost`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle wife ghost specter
Vnum: 3415  Format: new  Race: human  Group: 0  Sex: female  Room: 3468
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 92/92  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: 1000  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: The spectral etcher's wife
Long  description: The spectral wife of the etcher is very faintly floating here.
Mobile has special procedure spec_cast_undead.

<<20>>
```

</details>

### Step 1217: `Harnessimp: goto 7748`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7748]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.

<<20>>
```

</details>

### Step 1218: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7748]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.

<<20>>
```

</details>

### Step 1219: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7748:
North - Too dark to tell (room 7735)
East  - Too dark to tell (room 7731)
South - Too dark to tell (room 7749)
Up    - Too dark to tell (room 7747)
Down  - Too dark to tell (room 7732)

<<20>>
```

</details>

### Step 1220: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Deep Within the Astral Plane'
Area: 'Astral Plane'
Vnum: 7748  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7735.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 1.  To: 7731.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 2.  To: 7749.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 3.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.
Door: 4.  To: 7747.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 5.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.

<<20>>
```

</details>

### Step 1221: `Harnessimp: goto 7749`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7749]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
(Translucent) A ghost wanders here, intent on destroying all life.

<<20>>
```

</details>

### Step 1222: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Deep Within the Astral Plane [Room 7749]
  You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
(Translucent) A ghost wanders here, intent on destroying all life.

<<20>>
```

</details>

### Step 1223: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7749:
North - Too dark to tell (room 7748)
East  - Too dark to tell (room 7745)
South - Too dark to tell (room 7732)
West  - Too dark to tell (room 7729)

<<20>>
```

</details>

### Step 1224: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'Deep Within the Astral Plane'
Area: 'Astral Plane'
Vnum: 7749  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You have travelled deep inside the astral field.  Here the fabric of the
field has become twisted and warped due to the proximity of another plane of
existence.  Some of the tendrils of light that line the astral field have been
warped and twisted into portals to other worlds.
   Take care before you step through one -- you might never return.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7748.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 1.  To: 7745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 2.  To: 7732.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into the depths.
Door: 3.  To: 7729.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The astral field leads on into infinity.
Door: 4.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.
Door: 5.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The nexial link has been blocked by the gods for your protection.

<<20>>
```

</details>

### Step 1225: `Harnessimp: look ghost`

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

### Step 1226: `Harnessimp: stat mob ghost`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle ghost
Vnum: 7715  Format: new  Race: human  Group: 0  Sex: none  Room: 7749
Count: 3  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 256/256  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 16  Class: mobile  Align: -1000  Gold: 0  Silver: 47  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared flying pass_door
Master: (none)  Leader: (none)  Pet: (none)
Short description: An insubstantial ghost
Long  description: A ghost wanders here, intent on destroying all life.
Mobile has special procedure spec_cast_undead.

<<20>>
```

</details>

### Step 1227: `Harnessimp: goto 7750`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the Githyanki Keep [Room 7750]
  You are standing just inside a nexial portal that leads out onto the
Astral Plane.  It seems that you have found the lair of the Githyanki,
the once-human followers of Lord Gith.  Ahead of you stands a steel door
leading into the keep hewn from stone.

<<20>>
```

</details>

### Step 1228: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the Githyanki Keep [Room 7750]
  You are standing just inside a nexial portal that leads out onto the
Astral Plane.  It seems that you have found the lair of the Githyanki,
the once-human followers of Lord Gith.  Ahead of you stands a steel door
leading into the keep hewn from stone.

<<20>>
```

</details>

### Step 1229: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7750:
Down  - Too dark to tell (room 7745)

<<20>>
```

</details>

### Step 1230: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Inside the Githyanki Keep'
Area: 'Astral Plane'
Vnum: 7750  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are standing just inside a nexial portal that leads out onto the
Astral Plane.  It seems that you have found the lair of the Githyanki,
the once-human followers of Lord Gith.  Ahead of you stands a steel door
leading into the keep hewn from stone.
Extra description keywords: 'steel'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7751.  Key: -1.  Exit flags: 3.
Keyword: 'steel'.  Description: You see a rusty steel door which leads into the keep.
Door: 5.  To: 7745.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Below you is the nexial portal that leads into the astral plane.

<<20>>
```

</details>

### Step 1231: `Harnessimp: goto 7751`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A guard station [Room 7751]
  This is a small building just inside the keep.  Doors lead out to the east
and west.  Some small weapons hang on hooks on the walls, for use in defense
of the keep.
   Doors stand in all directions save north.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1232: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A guard station [Room 7751]
  This is a small building just inside the keep.  Doors lead out to the east
and west.  Some small weapons hang on hooks on the walls, for use in defense
of the keep.
   Doors stand in all directions save north.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1233: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7751:
None.

<<20>>
```

</details>

### Step 1234: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A guard station'
Area: 'Astral Plane'
Vnum: 7751  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a small building just inside the keep.  Doors lead out to the east
and west.  Some small weapons hang on hooks on the walls, for use in defense
of the keep.
   Doors stand in all directions save north.
Extra description keywords: 'steel door iron'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 7761.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: You see an iron door which leads out onto a grey stone road.
Door: 2.  To: 7750.  Key: -1.  Exit flags: 3.
Keyword: 'steel'.  Description: You see a rusty steel door which leads out to the nexial link.
Door: 3.  To: 7752.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: You see an iron door which leads out onto a grey stone road.

<<20>>
```

</details>

### Step 1235: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki guardian is in excellent condition.

A githyanki guardian is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1236: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki guardian
Vnum: 7707  Format: new  Race: human  Group: 0  Sex: male  Room: 7751
Count: 4  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 222/222  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 1  Silver: 280  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 50
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki guardian
Long  description: A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1237: `Harnessimp: goto 7752`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7752]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north, ending to the east at an iron door.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1238: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7752]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north, ending to the east at an iron door.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1239: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7752:
North - A grey road (room 7753)

<<20>>
```

</details>

### Step 1240: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7752  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north, ending to the east at an iron door.
Extra description keywords: 'door iron'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7753.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 1.  To: 7751.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: You see an iron door which leads into a small stone building set into the wall
of the keep.

<<20>>
```

</details>

### Step 1241: `Harnessimp: goto 7753`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7753]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  Doors to the east
and west lead into stone buildings.

<<20>>
```

</details>

### Step 1242: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7753]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  Doors to the east
and west lead into stone buildings.

<<20>>
```

</details>

### Step 1243: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7753:
North - A grey road (room 7754)
South - A grey road (room 7752)

<<20>>
```

</details>

### Step 1244: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7753  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  Doors to the east
and west lead into stone buildings.
Extra description keywords: 'door wooden door iron'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7754.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 1.  To: 7762.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: You see a small stone building with a wooden door.
Door: 2.  To: 7752.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 3.  To: 7769.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: An iron door blocks your entrance into a large stone building.

<<20>>
```

</details>

### Step 1245: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1246: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki lich queen
Vnum: 7713  Format: new  Race: human  Group: 0  Sex: female  Room: 7777
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 894/894  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -750  Gold: 29  Silver: 935  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 5  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 39
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic detect_hidden sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lich-queen
Long  description: The evil lich-queen of the Gith reaches out to destroy you.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1247: `Harnessimp: goto 7754`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A grey road [Room 7754]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road turns to the south and continues on to the east.

<<20>>
```

</details>

### Step 1248: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A grey road [Room 7754]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road turns to the south and continues on to the east.

<<20>>
```

</details>

### Step 1249: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7754:
East  - A grey road (room 7755)
South - A grey road (room 7753)

<<20>>
```

</details>

### Step 1250: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7754  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road turns to the south and continues on to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7755.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 2.  To: 7753.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1251: `Harnessimp: goto 7755`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A grey road [Room 7755]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  To the north you see a
massive building and a pair of large doors.
A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1252: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A grey road [Room 7755]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  To the north you see a
massive building and a pair of large doors.
A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1253: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7755:
East  - A grey road (room 7756)
West  - A grey road (room 7754)

<<20>>
```

</details>

### Step 1254: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7755  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  To the north you see a
massive building and a pair of large doors.
Extra description keywords: 'doors metal'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7774.  Key: -1.  Exit flags: 3.
Keyword: 'doors metal'.  Description: Looming before you is a forbidding pair of metal doors.
Door: 1.  To: 7756.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 3.  To: 7754.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1255: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands a full foot taller
than a normal man.  His features are obscured by a suit of ornately designed
splinted armor -- you only hear the hissing of his breath and the scraping
of his sword against its scabbard as it is unsheathed.
A githyanki knight is in excellent condition.

A githyanki knight is using:
<worn on torso>     a splint mail vest
<worn on legs>      a splint mail skirt
<worn on arms>      a pair of splint mail sleeves
<wielded>           a thin two-handed sword

<<20>>
```

</details>

### Step 1256: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki knight
Vnum: 7708  Format: new  Race: human  Group: 0  Sex: male  Room: 7755
Count: 2  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 581/581  Mana: 140/140  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -500  Gold: 3  Silver: 395  Exp: 0
Armor: pierce: -129  bash: -129  slash: -129  magic: 40
Hit: 3  Dam: 12  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 4  Carry weight: 100
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki knight
Long  description: A tall figure armored in black observes you quietly.

<<20>>
```

</details>

### Step 1257: `Harnessimp: goto 7756`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7756]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  A door to the south
leads into a tall stone building.

<<20>>
```

</details>

### Step 1258: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7756]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  A door to the south
leads into a tall stone building.

<<20>>
```

</details>

### Step 1259: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7756:
East  - A grey road (room 7757)
West  - A grey road (room 7755)

<<20>>
```

</details>

### Step 1260: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7756  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
  The cobblestone road continues to the east and west.  A door to the south
leads into a tall stone building.
Extra description keywords: 'door wooden'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 7757.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 2.  To: 7764.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: You see a tall stone building with a wooden door.
Door: 3.  To: 7755.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1261: `Harnessimp: goto 7757`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7757]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the west and continues to the south.  A door
to the north leads into a tall stone building.

<<20>>
```

</details>

### Step 1262: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7757]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the west and continues to the south.  A door
to the north leads into a tall stone building.

<<20>>
```

</details>

### Step 1263: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7757:
South - A grey road (room 7758)
West  - A grey road (room 7756)

<<20>>
```

</details>

### Step 1264: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7757  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the west and continues to the south.  A door
to the north leads into a tall stone building.
Extra description keywords: 'door wooden'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7773.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: You see a tall stone building with a wooden door.
Door: 2.  To: 7758.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 3.  To: 7756.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1265: `Harnessimp: goto 7758`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7758]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  To the east is a
door in a large stone building.

<<20>>
```

</details>

### Step 1266: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7758]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  To the east is a
door in a large stone building.

<<20>>
```

</details>

### Step 1267: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7758:
North - A grey road (room 7757)
South - A grey road (room 7759)

<<20>>
```

</details>

### Step 1268: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7758  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  To the east is a
door in a large stone building.
Extra description keywords: 'door iron'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7757.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 1.  To: 7767.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: An iron door blocks your entrance into a large stone building.
Door: 2.  To: 7759.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1269: `Harnessimp: goto 7759`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7759]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1270: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7759]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1271: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7759:
North - A grey road (room 7758)
South - A grey road (room 7760)

<<20>>
```

</details>

### Step 1272: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7759  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7758.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 2.  To: 7760.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1273: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands nearly as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow and
sunken.  The gish are well-versed in the arcane arts, unlike the normal gith
people.  You notice this from the blast of lightning headed towards you.
An evil gish is in excellent condition.

An evil gish is using:
<wielded>           a silvery knife

<<20>>
```

</details>

### Step 1274: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki gish
Vnum: 7711  Format: new  Race: human  Group: 0  Sex: male  Room: 7759
Count: 6  Killed: 0
Str: 12(12)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 13(13)
Hp: 130/130  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 2  Silver: 12  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 60
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: An evil gish
Long  description: A gish laughs as flame leaps from his hands towards your face.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1275: `Harnessimp: goto 7760`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7760]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north and continues on to the west.  To
the east is a door in a large stone building.

<<20>>
```

</details>

### Step 1276: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7760]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north and continues on to the west.  To
the east is a door in a large stone building.

<<20>>
```

</details>

### Step 1277: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7760:
North - A grey road (room 7759)
West  - A grey road (room 7761)

<<20>>
```

</details>

### Step 1278: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7760  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north and continues on to the west.  To
the east is a door in a large stone building.
Extra description keywords: 'door iron'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7759.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 1.  To: 7765.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: An iron door blocks your entrance into a large stone building.
Door: 3.  To: 7761.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.

<<20>>
```

</details>

### Step 1279: `Harnessimp: goto 7761`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7761]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road goes on to the east, ending to the west at an iron door.
A door to the north leads into a small stone building.

<<20>>
```

</details>

### Step 1280: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A grey road [Room 7761]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road goes on to the east, ending to the west at an iron door.
A door to the north leads into a small stone building.

<<20>>
```

</details>

### Step 1281: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7761:
East  - A grey road (room 7760)

<<20>>
```

</details>

### Step 1282: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'A grey road'
Area: 'Astral Plane'
Vnum: 7761  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road goes on to the east, ending to the west at an iron door.
A door to the north leads into a small stone building.
Extra description keywords: 'door wooden door iron'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7763.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: You see a small stone building with a wooden door.
Door: 1.  To: 7760.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The grey cobblestones continue.
Door: 3.  To: 7751.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: You see an iron door which leads into a small stone building set into the wall
of the keep.

<<20>>
```

</details>

### Step 1283: `Harnessimp: goto 7762`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small building [Room 7762]
  You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
A gish laughs as flame leaps from his hands towards your face.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1284: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small building [Room 7762]
  You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
A gish laughs as flame leaps from his hands towards your face.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1285: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7762:
None.

<<20>>
```

</details>

### Step 1286: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small building'
Area: 'Astral Plane'
Vnum: 7762  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
Extra description keywords: 'door wooden'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 3.  To: 7753.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: The wooden door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1287: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands nearly as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow and
sunken.  The gish are well-versed in the arcane arts, unlike the normal gith
people.  You notice this from the blast of lightning headed towards you.
An evil gish is in excellent condition.

An evil gish is using:
<wielded>           a silvery knife

<<20>>
```

</details>

### Step 1288: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki gish
Vnum: 7711  Format: new  Race: human  Group: 0  Sex: male  Room: 7762
Count: 6  Killed: 0
Str: 12(12)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 13(13)
Hp: 129/129  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 0  Silver: 177  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 60
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 6
Act: npc scavenger aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: An evil gish
Long  description: A gish laughs as flame leaps from his hands towards your face.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1289: `Harnessimp: goto 7763`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small building [Room 7763]
  You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
A gish laughs as flame leaps from his hands towards your face.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1290: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small building [Room 7763]
  You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
A gish laughs as flame leaps from his hands towards your face.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 1291: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7763:
None.

<<20>>
```

</details>

### Step 1292: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small building'
Area: 'Astral Plane'
Vnum: 7763  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have stepped inside a dimly lit building, which apparently serves as
living quarters for several githyanki gish.  The walls are heavy stone blocks,
covered with panels of strangely knotted and twisted wood.  A couple of candles
burn dimly in sconces here and there.
Extra description keywords: 'door wooden'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 7761.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: The wooden door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1293: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands nearly as tall as a
normal man.  Like all githyanki, his teeth are fanged and his eyes hollow and
sunken.  The gish are well-versed in the arcane arts, unlike the normal gith
people.  You notice this from the blast of lightning headed towards you.
An evil gish is in excellent condition.

An evil gish is using:
<wielded>           a silvery knife

<<20>>
```

</details>

### Step 1294: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki gish
Vnum: 7711  Format: new  Race: human  Group: 0  Sex: male  Room: 7763
Count: 6  Killed: 0
Str: 12(12)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 13(13)
Hp: 128/128  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -500  Gold: 2  Silver: 20  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 60
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc scavenger aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: An evil gish
Long  description: A gish laughs as flame leaps from his hands towards your face.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1295: `Harnessimp: goto 7764`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A large dwelling [Room 7764]
  You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1296: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A large dwelling [Room 7764]
  You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1297: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7764:
None.

<<20>>
```

</details>

### Step 1298: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A large dwelling'
Area: 'Astral Plane'
Vnum: 7764  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
Extra description keywords: 'door wooden'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7756.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: The wooden door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1299: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned creature, clad all in black and bearing a silvery-
colored sword.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.  As you turn to flee, you feel the impact of a fireball against
your back.
A warlock of the Gith is in excellent condition.

A warlock of the Gith is using:
<wielded>           (Glowing) a silvery sword

<<20>>
```

</details>

### Step 1300: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki warlock
Vnum: 7712  Format: new  Race: human  Group: 0  Sex: male  Room: 7764
Count: 4  Killed: 0
Str: 15(15)  Int: 19(19)  Wis: 16(16)  Dex: 17(19)  Con: 16(16)
Hp: 322/322  Mana: 191/191  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 2  Silver: 114  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: -10
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 15
Act: npc aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A warlock of the Gith
Long  description: A humanoid figure stands here, holding a silvery sword.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1301: `Harnessimp: goto 7765`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Githyanki Weaponry [Room 7765]
  A large chamber, full of weapons in various states of completion.  Strange
glowing blocks of silvery metal are being pounded and rolled out into deadly
razor-sharp knives, daggers, and swords.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the north.  An iron door stands to the west.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1302: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Githyanki Weaponry [Room 7765]
  A large chamber, full of weapons in various states of completion.  Strange
glowing blocks of silvery metal are being pounded and rolled out into deadly
razor-sharp knives, daggers, and swords.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the north.  An iron door stands to the west.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1303: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7765:
North - The Forge (room 7766)

<<20>>
```

</details>

### Step 1304: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Githyanki Weaponry'
Area: 'Astral Plane'
Vnum: 7765  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A large chamber, full of weapons in various states of completion.  Strange
glowing blocks of silvery metal are being pounded and rolled out into deadly
razor-sharp knives, daggers, and swords.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the north.  An iron door stands to the west.
Extra description keywords: 'door iron'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7766.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a massive forgeroom, lit by a white-hot furnace.
Door: 3.  To: 7760.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: The iron door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1305: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki guardian is in excellent condition.

A githyanki guardian is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1306: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki guardian
Vnum: 7707  Format: new  Race: human  Group: 0  Sex: male  Room: 7765
Count: 4  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 221/221  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 3  Silver: 66  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 48
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki guardian
Long  description: A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1307: `Harnessimp: goto 7766`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Forge [Room 7766]
  In the center of the room is a massive furnace which emits great gouts of
heat and a strange smell which comes from the melting of the silvery metal used
by the githyanki.  A large trough of icy water stands to the west, used for
quenching hot metal.
   Doorways stand to the north and south.  The furnace door lies to the east.

<<20>>
```

</details>

### Step 1308: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Forge [Room 7766]
  In the center of the room is a massive furnace which emits great gouts of
heat and a strange smell which comes from the melting of the silvery metal used
by the githyanki.  A large trough of icy water stands to the west, used for
quenching hot metal.
   Doorways stand to the north and south.  The furnace door lies to the east.

<<20>>
```

</details>

### Step 1309: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7766:
North - The Githyanki Armoury (room 7767)
South - The Githyanki Weaponry (room 7765)

<<20>>
```

</details>

### Step 1310: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Forge'
Area: 'Astral Plane'
Vnum: 7766  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
In the center of the room is a massive furnace which emits great gouts of
heat and a strange smell which comes from the melting of the silvery metal used
by the githyanki.  A large trough of icy water stands to the west, used for
quenching hot metal.
   Doorways stand to the north and south.  The furnace door lies to the east.
Extra description keywords: 'door furnace'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7767.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the armoury.
Door: 1.  To: 7768.  Key: -1.  Exit flags: 3.
Keyword: 'door furnace'.  Description: Through the grille in the furnace door you see only flames.
Door: 2.  To: 7765.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the weaponry.

<<20>>
```

</details>

### Step 1311: `Harnessimp: goto 7767`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Githyanki Armoury [Room 7767]
  A large chamber, full of suits of armor in various states of completion.  In
this chamber the hard steels of the githyanki are shaped into ornately fashioned
suits of mail.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the south.  An iron door stands to the west.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1312: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Githyanki Armoury [Room 7767]
  A large chamber, full of suits of armor in various states of completion.  In
this chamber the hard steels of the githyanki are shaped into ornately fashioned
suits of mail.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the south.  An iron door stands to the west.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1313: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7767:
South - The Forge (room 7766)

<<20>>
```

</details>

### Step 1314: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Githyanki Armoury'
Area: 'Astral Plane'
Vnum: 7767  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A large chamber, full of suits of armor in various states of completion.  In
this chamber the hard steels of the githyanki are shaped into ornately fashioned
suits of mail.
   Sounds of hammering and blasts of heat and strange smells come from the open
doorway to the south.  An iron door stands to the west.
Extra description keywords: 'door iron'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 7766.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a massive forgeroom, lit by a white-hot furnace.
Door: 3.  To: 7758.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: The iron door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1315: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki guardian is in excellent condition.

A githyanki guardian is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1316: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki guardian
Vnum: 7707  Format: new  Race: human  Group: 0  Sex: male  Room: 7767
Count: 4  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 220/220  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 1  Silver: 250  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 50
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki guardian
Long  description: A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1317: `Harnessimp: goto 7768`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Inside the furnace [Room 7768]
  You gasp for breath and choke on toxic sulphur and brimstone.  The sweat
on your forehead is instantly vaporized by the flames that surround you.  You
begin to feel faint and dizzy from the heat...

... you'd better leave before you pass out and burn to a cinder!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
A giant red dragon is chained here, his breath heating the furnace.

<<20>>
```

</details>

### Step 1318: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Inside the furnace [Room 7768]
  You gasp for breath and choke on toxic sulphur and brimstone.  The sweat
on your forehead is instantly vaporized by the flames that surround you.  You
begin to feel faint and dizzy from the heat...

... you'd better leave before you pass out and burn to a cinder!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
The fires of the furnace burn away at your skin!
A giant red dragon is chained here, his breath heating the furnace.

<<20>>
```

</details>

### Step 1319: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7768:
North - Inside the furnace (room 7768)
South - Inside the furnace (room 7768)

<<20>>
```

</details>

### Step 1320: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Inside the furnace'
Area: 'Astral Plane'
Vnum: 7768  Sector: 0  Light: 2  Healing: 100  Mana: 100
Room flags: 8.
Description:
You gasp for breath and choke on toxic sulphur and brimstone.  The sweat
on your forehead is instantly vaporized by the flames that surround you.  You
begin to feel faint and dizzy from the heat...

... you'd better leave before you pass out and burn to a cinder!
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7768.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The flames blind you and obscure your vision.
Door: 1.  To: -1.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The flames blind you and obscure your vision.
Door: 2.  To: 7768.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The flames blind you and obscure your vision.
Door: 3.  To: 7766.  Key: -1.  Exit flags: 3.
Keyword: 'door furnace'.  Description: The flames blind you and obscure your vision.

<<20>>
```

</details>

### Step 1321: `Harnessimp: look dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The mighty scaled beast has been magically bound and subdued by the residents
of the keep.  Nevertheless, he is still an impressive sight, some twenty feet
in length with an even more massive wingspan.  He watches you, smoke drifting
from his open mouth.
The enslaved red dragon is in excellent condition.

The enslaved red dragon is using:
<used as light>     a brightly flaming stone

<<20>>
```

</details>

### Step 1322: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon red slave
Vnum: 7718  Format: new  Race: dragon  Group: 0  Sex: male  Room: 7768
Count: 1  Killed: 0
Str: 17(17)  Int: 21(21)  Wis: 18(18)  Dex: 19(19)  Con: 18(18)
Hp: 683/683  Mana: 235/235  Move: 100/100  Practices: 0
Lv: 28  Class: mobile  Align: -400  Gold: 1  Silver: 212  Exp: 0
Armor: pierce: -122  bash: -122  slash: -122  magic: -32
Hit: 2  Dam: 10  Saves: -2  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The enslaved red dragon
Long  description: A giant red dragon is chained here, his breath heating the furnace.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1323: `Harnessimp: look fire`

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

### Step 1324: `Harnessimp: stat mob fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fire furnace flame
Vnum: 7719  Format: new  Race: human  Group: 0  Sex: none  Room: 7768
Count: 6  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 181/181  Mana: 140/140  Move: 100/100  Practices: 0
Lv: 13  Class: mobile  Align: 0  Gold: 1  Silver: 216  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A massive blast of fire
Long  description: The fires of the furnace burn away at your skin!
Mobile has special procedure spec_breath_fire.

<<20>>
```

</details>

### Step 1325: `Harnessimp: goto 7769`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A guard station [Room 7769]
  You are standing in a small, fairly empty building that serves as the prison
for the keep.  The building is small because the githyanki do not make a habit
of taking prisoners, and those that they do capture do not last long.
   The cellblock lies to the west and the grey stone road is to the east.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1326: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A guard station [Room 7769]
  You are standing in a small, fairly empty building that serves as the prison
for the keep.  The building is small because the githyanki do not make a habit
of taking prisoners, and those that they do capture do not last long.
   The cellblock lies to the west and the grey stone road is to the east.
A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1327: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7769:
West  - The cellblock (room 7770)

<<20>>
```

</details>

### Step 1328: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A guard station'
Area: 'Astral Plane'
Vnum: 7769  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in a small, fairly empty building that serves as the prison
for the keep.  The building is small because the githyanki do not make a habit
of taking prisoners, and those that they do capture do not last long.
   The cellblock lies to the west and the grey stone road is to the east.
Extra description keywords: 'door iron'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 7753.  Key: -1.  Exit flags: 3.
Keyword: 'door iron'.  Description: You see an iron door which leads back out onto the grey cobblestone road.
Door: 3.  To: 7770.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the cellblock.

<<20>>
```

</details>

### Step 1329: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands as tall as a normal
man.  Like all githyanki, his teeth are fanged and his eyes hollow and sunken.
He is clad in ornately designed splinted armor, and wields a sword that
whistles through the air as it slices towards your neck.
A githyanki guardian is in excellent condition.

A githyanki guardian is using:
<worn on torso>     a splint mail vest
<wielded>           an extremely sharp and thin sword

<<20>>
```

</details>

### Step 1330: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki guardian
Vnum: 7707  Format: new  Race: human  Group: 0  Sex: male  Room: 7769
Count: 4  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(15)  Con: 14(14)
Hp: 229/229  Mana: 138/138  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -500  Gold: 2  Silver: 39  Exp: 0
Armor: pierce: -48  bash: -48  slash: -48  magic: 60
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 48
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki guardian
Long  description: A humanoid figure clad in splinted armor blocks your way.

<<20>>
```

</details>

### Step 1331: `Harnessimp: goto 7770`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cellblock [Room 7770]
  A torch flickers in the western wall, providing some illumination for this
dim corridor.  Some whips, manacles, and chains hang on the walls -- they seem
to have been used recently.
   Cell doors stand to the north and south.  The guard station is to the east.

<<20>>
```

</details>

### Step 1332: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cellblock [Room 7770]
  A torch flickers in the western wall, providing some illumination for this
dim corridor.  Some whips, manacles, and chains hang on the walls -- they seem
to have been used recently.
   Cell doors stand to the north and south.  The guard station is to the east.

<<20>>
```

</details>

### Step 1333: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7770:
East  - A guard station (room 7769)

<<20>>
```

</details>

### Step 1334: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The cellblock'
Area: 'Astral Plane'
Vnum: 7770  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
A torch flickers in the western wall, providing some illumination for this
dim corridor.  Some whips, manacles, and chains hang on the walls -- they seem
to have been used recently.
   Cell doors stand to the north and south.  The guard station is to the east.
Extra description keywords: 'door cell'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7771.  Key: -1.  Exit flags: 3.
Keyword: 'door cell'.  Description: You see a small cell.
Door: 1.  To: 7769.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the guard station.
Door: 2.  To: 7772.  Key: -1.  Exit flags: 3.
Keyword: 'door cell'.  Description: You see a small cell.

<<20>>
```

</details>

### Step 1335: `Harnessimp: goto 7771`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A cramped cell [Room 7771]
  You are in a tiny, cold, dank cell.
  The only exit is back through the door to the south.
A mindflayer lies here, scarred from the torture inflicted by the Gith.

<<20>>
```

</details>

### Step 1336: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A cramped cell [Room 7771]
  You are in a tiny, cold, dank cell.
  The only exit is back through the door to the south.
A mindflayer lies here, scarred from the torture inflicted by the Gith.

<<20>>
```

</details>

### Step 1337: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7771:
None.

<<20>>
```

</details>

### Step 1338: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A cramped cell'
Area: 'Astral Plane'
Vnum: 7771  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a tiny, cold, dank cell.
  The only exit is back through the door to the south.
Extra description keywords: 'door cell'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 7770.  Key: -1.  Exit flags: 3.
Keyword: 'door cell'.  Description: You see the cellblock.

<<20>>
```

</details>

### Step 1339: `Harnessimp: look mindflayer`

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

### Step 1340: `Harnessimp: stat mob mindflayer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mindflayer prisoner
Vnum: 7717  Format: new  Race: human  Group: 0  Sex: none  Room: 7771
Count: 1  Killed: 0
Str: 12(12)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 13(13)
Hp: 91/91  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 70
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: A tortured mindflayer prisoner
Long  description: A mindflayer lies here, scarred from the torture inflicted by the Gith.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1341: `Harnessimp: goto 7772`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A tiny cell [Room 7772]
  You are in a cold, dank, cramped cell.
   The only exit is back through the door to the north.
A githzerai plots his escape plan.

<<20>>
```

</details>

### Step 1342: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A tiny cell [Room 7772]
  You are in a cold, dank, cramped cell.
   The only exit is back through the door to the north.
A githzerai plots his escape plan.

<<20>>
```

</details>

### Step 1343: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7772:
None.

<<20>>
```

</details>

### Step 1344: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A tiny cell'
Area: 'Astral Plane'
Vnum: 7772  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a cold, dank, cramped cell.
   The only exit is back through the door to the north.
Extra description keywords: 'door cell'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 7770.  Key: -1.  Exit flags: 3.
Keyword: 'door cell'.  Description: You see the cellblock.

<<20>>
```

</details>

### Step 1345: `Harnessimp: look githzerai`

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

### Step 1346: `Harnessimp: stat mob githzerai`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githzerai prisoner
Vnum: 7716  Format: new  Race: human  Group: 0  Sex: male  Room: 7772
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 129/129  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -250  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: An imprisoned githzerai
Long  description: A githzerai plots his escape plan.

<<20>>
```

</details>

### Step 1347: `Harnessimp: goto 7773`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A large dwelling [Room 7773]
  You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1348: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A large dwelling [Room 7773]
  You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1349: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7773:
None.

<<20>>
```

</details>

### Step 1350: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A large dwelling'
Area: 'Astral Plane'
Vnum: 7773  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have stepped inside a dimly lit building with vaulted ceilings and high
windows.  The walls are heavy stone blocks that rise tens of feet above your
head, covered with panels of strangely knotted and twisted wood.  On the floor
are charcoal stencils of pentagrams and various other ominous sigils.
Extra description keywords: 'door wooden'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 7757.  Key: -1.  Exit flags: 3.
Keyword: 'door wooden'.  Description: The wooden door leads back out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1351: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned creature, clad all in black and bearing a silvery-
colored sword.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.  As you turn to flee, you feel the impact of a fireball against
your back.
A warlock of the Gith is in excellent condition.

A warlock of the Gith is using:
<wielded>           (Glowing) a silvery sword

<<20>>
```

</details>

### Step 1352: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki warlock
Vnum: 7712  Format: new  Race: human  Group: 0  Sex: male  Room: 7773
Count: 4  Killed: 0
Str: 15(15)  Int: 19(19)  Wis: 16(16)  Dex: 17(19)  Con: 16(16)
Hp: 327/327  Mana: 196/196  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 3  Silver: 241  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: -10
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 16
Act: npc aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A warlock of the Gith
Long  description: A humanoid figure stands here, holding a silvery sword.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1353: `Harnessimp: goto 7774`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
South End of the Hall [Room 7774]
  This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the north and ends in a pair of huge metal doors
to the south.
A humanoid figure stands here, holding a silvery sword.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1354: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
South End of the Hall [Room 7774]
  This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the north and ends in a pair of huge metal doors
to the south.
A humanoid figure stands here, holding a silvery sword.
A humanoid figure stands here, holding a silvery sword.

<<20>>
```

</details>

### Step 1355: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7774:
North - North End of the Hall (room 7775)

<<20>>
```

</details>

### Step 1356: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'South End of the Hall'
Area: 'Astral Plane'
Vnum: 7774  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the north and ends in a pair of huge metal doors
to the south.
Extra description keywords: 'armor suits weapons doors metal'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7775.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The great hall continues to the north.
Door: 2.  To: 7755.  Key: -1.  Exit flags: 3.
Keyword: 'doors metal'.  Description: The metal doors lead out onto the grey cobblestone road.

<<20>>
```

</details>

### Step 1357: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned creature, clad all in black and bearing a silvery-
colored sword.  Like all githyanki, his teeth are fanged and his eyes hollow
and sunken.  As you turn to flee, you feel the impact of a fireball against
your back.
A warlock of the Gith is in excellent condition.

A warlock of the Gith is using:
<wielded>           (Glowing) a silvery sword

<<20>>
```

</details>

### Step 1358: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki warlock
Vnum: 7712  Format: new  Race: human  Group: 0  Sex: male  Room: 7774
Count: 4  Killed: 0
Str: 15(15)  Int: 19(19)  Wis: 16(16)  Dex: 17(19)  Con: 16(16)
Hp: 326/326  Mana: 185/185  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 7  Silver: 6  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: -10
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 14
Act: npc aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A warlock of the Gith
Long  description: A humanoid figure stands here, holding a silvery sword.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1359: `Harnessimp: goto 7775`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North End of the Hall [Room 7775]
  This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the south.  An archway leads into a dimly lit
room to the north.

<<20>>
```

</details>

### Step 1360: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North End of the Hall [Room 7775]
  This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the south.  An archway leads into a dimly lit
room to the north.

<<20>>
```

</details>

### Step 1361: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7775:
South - South End of the Hall (room 7774)

<<20>>
```

</details>

### Step 1362: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'North End of the Hall'
Area: 'Astral Plane'
Vnum: 7775  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a massive stone hall, lit by flaming blue stones set into the walls.
Massive suits of armor line the walls, holding weapons fashioned from a strange
silvery metal.
   The great hall continues to the south.  An archway leads into a dimly lit
room to the north.
Extra description keywords: 'armor suits weapons arch archway door'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7776.  Key: -1.  Exit flags: 3.
Keyword: 'mist door'.  Description: You think you can see some steps leading up to an altar...
Door: 2.  To: 7774.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The great hall continues to the south.

<<20>>
```

</details>

### Step 1363: `Harnessimp: goto 7776`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Altar Chamber [Room 7776]
  Your eyes have trouble adjusting to the dim lighting.  All around you are
columnar statues of githyanki turned towards the altar standing at the top
of a series of steps.
A black knight of the githyanki protects his queen.
A black knight of the githyanki protects his queen.

<<20>>
```

</details>

### Step 1364: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Altar Chamber [Room 7776]
  Your eyes have trouble adjusting to the dim lighting.  All around you are
columnar statues of githyanki turned towards the altar standing at the top
of a series of steps.
A black knight of the githyanki protects his queen.
A black knight of the githyanki protects his queen.

<<20>>
```

</details>

### Step 1365: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7776:
North - Too dark to tell (room 7777)

<<20>>
```

</details>

### Step 1366: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Altar Chamber'
Area: 'Astral Plane'
Vnum: 7776  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
Your eyes have trouble adjusting to the dim lighting.  All around you are
columnar statues of githyanki turned towards the altar standing at the top
of a series of steps.
Extra description keywords: 'arch archway door'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 7777.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The steps lead north and up to a massive sacrificial altar.
Door: 2.  To: 7775.  Key: -1.  Exit flags: 3.
Keyword: 'mist door'.  Description: You think you can see the hall.

<<20>>
```

</details>

### Step 1367: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
You see a leathery-skinned humanoid creature that stands a full foot taller
than a normal man.  His features are obscured by a suit of ornately designed
splinted armor -- you only hear the hissing of his breath and the scraping
of his sword against its scabbard as it is unsheathed.
A githyanki protector is in excellent condition.

A githyanki protector is using:
<worn on torso>     a splint mail vest
<worn on legs>      a splint mail skirt
<worn on hands>     a pair of ornately designed gauntlets
<worn on arms>      a pair of splint mail sleeves
<wielded>           a thin two-handed sword

<<20>>
```

</details>

### Step 1368: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki protector
Vnum: 7709  Format: new  Race: human  Group: 0  Sex: male  Room: 7776
Count: 2  Killed: 0
Str: 17(18)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 584/584  Mana: 169/169  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -500  Gold: 5  Silver: 37  Exp: 0
Armor: pierce: -136  bash: -136  slash: -136  magic: 40
Hit: 4  Dam: 13  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 5  Carry weight: 101
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: A githyanki protector
Long  description: A black knight of the githyanki protects his queen.

<<20>>
```

</details>

### Step 1369: `Harnessimp: goto 7777`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Before the Altar [Room 7777]
  You have climbed the mighty steps of the altar chamber and stand before a
huge altar use to pay tribute to Lord Gish, long-dead ruler of the githyanki.
The altar is covered in blood and radiates unspeakable power that is absorbed
by the horrible presence which stands before you.
(White Aura) The evil lich-queen of the Gith reaches out to destroy you.

<<20>>
```

</details>

### Step 1370: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Before the Altar [Room 7777]
  You have climbed the mighty steps of the altar chamber and stand before a
huge altar use to pay tribute to Lord Gish, long-dead ruler of the githyanki.
The altar is covered in blood and radiates unspeakable power that is absorbed
by the horrible presence which stands before you.
(White Aura) The evil lich-queen of the Gith reaches out to destroy you.

<<20>>
```

</details>

### Step 1371: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7777:
South - Too dark to tell (room 7776)

<<20>>
```

</details>

### Step 1372: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Before the Altar'
Area: 'Astral Plane'
Vnum: 7777  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have climbed the mighty steps of the altar chamber and stand before a
huge altar use to pay tribute to Lord Gish, long-dead ruler of the githyanki.
The altar is covered in blood and radiates unspeakable power that is absorbed
by the horrible presence which stands before you.
Extra description keywords: 'altar blood bloodstains stains hole holes'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 7776.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The steps lie to the south, leading back down to the altar chamber floor.
Door: 5.  To: 7778.  Key: -1.  Exit flags: 3.
Keyword: 'hole'.  Description: The floor of the altar is pockmarked with small holes, draining blood.

<<20>>
```

</details>

### Step 1373: `Harnessimp: look githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The lich-queen of the githyanki was once human, but no longer.  Her skin has
completely shrunken around her skull, held together solely by the force of
unholy magic and the powers of this plane of existence.  The cold glare of her
hollow eyes sends you into paroxysms of fright.
The lich-queen is in excellent condition.

The lich-queen is using:
<wielded>           (Humming) an iron barbed flail
<held>              (Invis) a black pentagram

<<20>>
```

</details>

### Step 1374: `Harnessimp: stat mob githyanki`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle githyanki lich queen
Vnum: 7713  Format: new  Race: human  Group: 0  Sex: female  Room: 7777
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 894/894  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -750  Gold: 29  Silver: 935  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 5  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 39
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_magic detect_hidden sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lich-queen
Long  description: The evil lich-queen of the Gith reaches out to destroy you.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1375: `Harnessimp: goto 7778`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gateway to the Underworld [Room 7778]
  You step through the tiny hole in the altar, and stand before a swirling
field of blackness.  Through the field you can hear the howls of lost souls
and long-dead beings.

<<20>>
```

</details>

### Step 1376: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gateway to the Underworld [Room 7778]
  You step through the tiny hole in the altar, and stand before a swirling
field of blackness.  Through the field you can hear the howls of lost souls
and long-dead beings.

<<20>>
```

</details>

### Step 1377: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7778:
None.

<<20>>
```

</details>

### Step 1378: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A Gateway to the Underworld'
Area: 'Astral Plane'
Vnum: 7778  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You step through the tiny hole in the altar, and stand before a swirling
field of blackness.  Through the field you can hear the howls of lost souls
and long-dead beings.
Extra description keywords: 'blood field gateway'.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 7777.  Key: -1.  Exit flags: 3.
Keyword: 'hole'.  Description: You see the altar chamber.
Door: 5.  To: 7779.  Key: 7724.  Exit flags: 39.
Keyword: 'gateway'.  Description: You look down into the field of blackness, and feel a tangible wave of evil wash
over you.  Stepping into the field would be a bad idea.

<<20>>
```

</details>

### Step 1379: `Harnessimp: goto 7779`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Utter darkness and despair [Room 7779]
  It is pitch black...

  You are overwhelmed by the sensation of death and horrible pain as a shape
begins to coalesce before you.
(Invis) (White Aura) Lord Gith suddenly forms from a cloud of blackness.
He stares right through you with deadly, cold eyes.

<<20>>
```

</details>

### Step 1380: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Utter darkness and despair [Room 7779]
  It is pitch black...

  You are overwhelmed by the sensation of death and horrible pain as a shape
begins to coalesce before you.
(Invis) (White Aura) Lord Gith suddenly forms from a cloud of blackness.
He stares right through you with deadly, cold eyes.

<<20>>
```

</details>

### Step 1381: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 7779:
None.

<<20>>
```

</details>

### Step 1382: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Utter darkness and despair'
Area: 'Astral Plane'
Vnum: 7779  Sector: 9  Light: 1  Healing: 100  Mana: 100
Room flags: 5.
Description:
It is pitch black...

  You are overwhelmed by the sensation of death and horrible pain as a shape
begins to coalesce before you.
Characters: harnessimp oldstyle.
Objects:   .

<<20>>
```

</details>

### Step 1383: `Harnessimp: look lord`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Lord Gith is the dead savior of the githyanki people, the warrior who led them
to freedom from their former enslavers, the mind flayers.  He has been dead
for centuries and stands before you now due to an unholy alliance with powers
beyond mortal ken.

He gestures towards you.  You feel your heart tremble and your throat begin
to tighten.  You are about to die.
Lord Gith is in excellent condition.

Lord Gith is using:
<worn on torso>     a decaying vest made from cracked leather
<wielded>           the unholy sword of the githyanki

<<20>>
```

</details>

### Step 1384: `Harnessimp: stat mob lord`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle lord gith
Vnum: 7714  Format: new  Race: human  Group: 0  Sex: male  Room: 7779
Count: 1  Killed: 0
Str: 19(20)  Int: 19(18)  Wis: 19(18)  Dex: 19(19)  Con: 19(19)
Hp: 1360/1360  Mana: 178/178  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: -900  Gold: 2  Silver: 125  Exp: 0
Armor: pierce: -183  bash: -183  slash: -183  magic: -2
Hit: 7  Dam: 16  Saves: -2  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 32
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis detect_hidden sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: Lord Gith
Long  description: Lord Gith suddenly forms from a cloud of blackness.
He stares right through you with deadly, cold eyes.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 35.

<<20>>
```

</details>

### Step 1385: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3092, port 3092.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1386: `final drain`

Passes: stock 98, port 98 (ran 98).
The drain ended after 60 passes with no output.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The rain stopped.

<<20>>
```

</details>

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

- **No DRIFT START.** 6 rngcheck steps, and stock and port agree in every one.
- **Coverage.** 291 rooms in 5 areas (plains.are, haon.are, air.are, arachnos.are, astral.are), in area.lst order, with a reseed before each area: goto, look, exits, stat room. Then each mob that an 'M' reset puts in the room gets `look` (its 'E' equipment) and `stat mob` (its rolled stats, carry count and weight); a shop keeper's room gets `list` (its 'G' wares); a container that an 'O' reset puts there gets `look in`. The rngcheck after each area counts every draw of the visit, ticks and area resets included.
- A reset mob that has wandered off, or died, gives the same "not here" line on both servers (5 such lines per server).
- **Fixed on the first run (commit 520bb6c).** Room 319's object "black gyvel" (plains.are #301) showed an extra blank line in `goto` and `look`. The stock file has a bare CR at the start of the description's second line; stock fread_string skips it (db.c 2344), but the old conversion read the file with universal newlines and made it a second line end. Now the same on both.
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** The run uses the round-4 runner (bd43239). It compares every pass that brought output and the pass at which each socket closed, for every player and step. The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches. On the round-3 runner (42f63a0) the report was the same apart from its Port line.
- 1386 steps, 1501 passes on each server.
