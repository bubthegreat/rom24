# Differential run: `census_rooms_07`

| | |
|---|---|
| Scenario | `census_rooms_07` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git bd43239 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1291, 1368 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 107 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: rngseed 9032 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: goto 5300 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: look musician | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: stat mob musician | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: goto 5301 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: goto 5302 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: goto 5303 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: goto 5304 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: goto 5305 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: goto 5306 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: goto 5307 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: goto 5308 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: goto 5309 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: goto 5310 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: goto 5311 | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: goto 5312 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: goto 5313 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: goto 5314 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: goto 5315 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: goto 5316 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: goto 5317 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: look george | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: stat mob george | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: goto 5318 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: goto 5319 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: look priest | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: stat mob priest | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: goto 5320 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: look farmer | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: stat mob farmer | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: goto 5321 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: look ben | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: stat mob ben | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: goto 5322 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: goto 5323 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: goto 5324 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: goto 5325 | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: goto 5326 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: goto 5327 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: goto 5328 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: goto 5329 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: look thaellor | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: stat mob thaellor | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: goto 5330 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: look musician | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: stat mob musician | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: look dan | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: stat mob dan | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: goto 5331 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: look mayor | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: stat mob mayor | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: look in desk | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: goto 5332 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: goto 5333 | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: look in cabinet | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: goto 5334 | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: goto 5335 | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: goto 5336 | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: look gordon | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: stat mob gordon | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: goto 5337 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: look librarian | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: stat mob librarian | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: goto 5338 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: look wizard | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: stat mob wizard | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: goto 5339 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: goto 5340 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: goto 5341 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: goto 5342 | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: look bather | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: stat mob bather | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: goto 5343 | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: goto 5344 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: look masseuse | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: stat mob masseuse | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: goto 5345 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: look scholar | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: stat mob scholar | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: goto 5346 | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: goto 5347 | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: goto 5348 | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: goto 5350 | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: look baby | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: stat mob baby | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: look priest | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: stat mob priest | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: goto 5351 | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: goto 5352 | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: look guard | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: stat mob guard | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: goto 5353 | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: goto 5354 | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: goto 5355 | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: goto 5356 | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: goto 5357 | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: goto 5358 | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: look deer | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: stat mob deer | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: goto 5359 | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: goto 5360 | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: goto 5361 | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: goto 5362 | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: goto 5363 | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: goto 5364 | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: goto 5365 | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: goto 5366 | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: goto 5367 | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: look citizen | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: stat mob citizen | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look doe | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: stat mob doe | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: goto 5368 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: look druid | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: stat mob druid | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: goto 5369 | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: look stag | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: stat mob stag | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: goto 5370 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: look deer | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: stat mob deer | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: goto 5371 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: look druid | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: stat mob druid | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: goto 5372 | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: look druidess | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: stat mob druidess | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: goto 5373 | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: look bunny | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: stat mob bunny | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: goto 5374 | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: look druidess | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: stat mob druidess | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: goto 5375 | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: goto 5376 | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: goto 5377 | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: goto 5378 | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: goto 5379 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: goto 5380 | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: look janitor | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: stat mob janitor | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: goto 5381 | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: goto 5382 | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: goto 5383 | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: goto 5384 | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: goto 5385 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: goto 5386 | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3875 / 3875 | same |
| 531 | Harnessimp: rngseed 9033 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: goto 9400 | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: goto 9401 | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: goto 9402 | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: goto 9403 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: look foreman | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: stat mob foreman | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: goto 9404 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: goto 9405 | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: goto 9406 | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: goto 9407 | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: goto 9408 | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: goto 9409 | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: goto 9410 | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: look revolving | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: stat mob revolving | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: goto 9411 | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: goto 9412 | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: goto 9413 | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: look revolving | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: stat mob revolving | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: goto 9414 | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: goto 9415 | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: goto 9416 | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: goto 9417 | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: goto 9418 | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: goto 9419 | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: goto 9420 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: goto 9421 | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: goto 9422 | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: look fido | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: stat mob fido | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: goto 9423 | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: goto 9424 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: look cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: stat mob cityguard | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: look worker | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: stat mob worker | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: look toxic | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: stat mob toxic | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1459 / 1459 | same |
| 697 | Harnessimp: rngseed 9034 | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: goto 3900 | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: goto 3901 | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: goto 3902 | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: goto 3903 | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: goto 3904 | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: goto 3905 | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: goto 3906 | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: goto 3907 | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: goto 3908 | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: goto 4000 | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: goto 4001 | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: goto 4002 | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: goto 4010 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: goto 4011 | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: goto 4012 | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: goto 4013 | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: stat mob kobold | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: goto 4014 | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: goto 4015 | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: look garter | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: stat mob garter | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: goto 4016 | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: goto 4017 | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: goto 4018 | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: goto 4019 | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: goto 4020 | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: goto 4021 | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: stat mob kobold | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: goto 4022 | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: goto 4023 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: goto 4024 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: goto 4025 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: look garter | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: stat mob garter | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: goto 4026 | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: goto 4027 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: stat mob kobold | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: goto 4028 | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: goto 4029 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: goto 4030 | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: look python | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: stat mob python | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: goto 4031 | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: goto 4032 | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: goto 4033 | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: goto 4034 | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: goto 4035 | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: goto 4036 | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: goto 4037 | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: goto 4038 | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: goto 4039 | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: goto 4040 | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: goto 4041 | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: goto 4042 | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: stat mob lion | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: goto 4043 | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: goto 4044 | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: look giant | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: stat mob giant | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: goto 4050 | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: goto 4051 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: goto 4052 | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: goto 4053 | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: goto 4054 | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: goto 4055 | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: goto 4056 | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: stat mob hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: goto 4057 | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: goto 4058 | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: goto 4059 | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: stat mob hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: goto 4060 | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: goto 4061 | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: goto 4062 | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: goto 4063 | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: goto 4064 | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: stat mob hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: goto 4065 | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: stat mob hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: goto 4066 | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: goto 4067 | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: goto 4068 | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: goto 4069 | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: goto 4070 | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: goto 4071 | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: stat mob hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: goto 4072 | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: goto 4073 | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: goto 4074 | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: goto 4100 | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: goto 4101 | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: goto 4102 | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: goto 4103 | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: look guardian | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: stat mob guardian | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: goto 4104 | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: goto 4105 | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: goto 4106 | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: goto 4107 | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: goto 4108 | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: stat mob centipede | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: goto 4109 | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: goto 4110 | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: goto 4111 | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: look guardian | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: stat mob guardian | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: goto 4112 | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: goto 4113 | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: stat mob warrior | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: goto 4114 | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: stat mob mage | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: goto 4115 | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: goto 4116 | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: goto 4117 | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: goto 4118 | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: goto 4119 | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: stat mob kobold | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: goto 4120 | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: goto 4121 | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: goto 4122 | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: stat mob troll | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: goto 4123 | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: goto 4124 | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: goto 4125 | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: goto 4150 | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: goto 4151 | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: stat mob troll | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: goto 4152 | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: goto 4153 | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: stat mob troll | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: goto 4154 | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: goto 4155 | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: stat mob bat | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: goto 4156 | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: goto 4157 | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: stat mob bat | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: goto 4158 | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: goto 4159 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: stat mob bat | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: goto 4160 | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: goto 4161 | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: stat mob orc | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: goto 4162 | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: goto 4163 | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: goto 4164 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: stat mob bat | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: goto 4165 | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: goto 4166 | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: goto 4167 | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: stat mob mage | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: goto 4168 | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: stat mob troll | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: goto 4169 | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: goto 4170 | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: stat mob bat | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: goto 4171 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: goto 4172 | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6701 / 6701 | same |
| 1291 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 107.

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

### Step 9: `Harnessimp: rngseed 9032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 10: `Harnessimp: goto 5300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Grand Gate of Thalos [Room 5300]
  You stand in the archway of a gigantic stone archway. The two
steel gates look indestructible, yet they are elaborate in engravings.  You can
hear laughter and good cheer from the other side of these gates.  Obviously,
the city is teeming with activity!  There is a small gold plaque on mounted
on the archway.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
(White Aura) An imperial cityguard guards the Grand Gate.
(White Aura) An imperial cityguard guards the Grand Gate.
This bard merrily skips along singing of the glory of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 11: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Grand Gate of Thalos [Room 5300]
  You stand in the archway of a gigantic stone archway. The two
steel gates look indestructible, yet they are elaborate in engravings.  You can
hear laughter and good cheer from the other side of these gates.  Obviously,
the city is teeming with activity!  There is a small gold plaque on mounted
on the archway.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
(White Aura) An imperial cityguard guards the Grand Gate.
(White Aura) An imperial cityguard guards the Grand Gate.
This bard merrily skips along singing of the glory of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 12: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5300:
East  - Too dark to tell (room 5356)
West  - Main Street (room 5301)

<<20>>
```

</details>

### Step 13: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The Grand Gate of Thalos'
Area: 'Old Thalos'
Vnum: 5300  Sector: 1  Light: 3  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in the archway of a gigantic stone archway. The two
steel gates look indestructible, yet they are elaborate in engravings.  You can
hear laughter and good cheer from the other side of these gates.  Obviously,
the city is teeming with activity!  There is a small gold plaque on mounted
on the archway.
Extra description keywords: 'plaque sign'.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5356.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You are saddened at the thought of leaving this beautiful place.
Door: 3.  To: 5301.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see happiness everywhere. Houses cover your vision. You see strange cute
beasts walking hand in hand with people.

<<20>>
```

</details>

### Step 14: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 15: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5300
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 55/55  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 16: `Harnessimp: look musician`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This musical fellow wanders the world singing of the glory of Thalos.
Bard of Thalos is in excellent condition.

Bard of Thalos is using:
<held>              (Glowing) a silver flute

<<20>>
```

</details>

### Step 17: `Harnessimp: stat mob musician`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle musician bard
Vnum: 5330  Format: new  Race: human  Group: 0  Sex: male  Room: 5300
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(11)  Con: 13(13)
Hp: 117/117  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 550  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: bard of Thalos
Long  description: This bard merrily skips along singing of the glory of Thalos.

<<20>>
```

</details>

### Step 18: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn about body>   an imperial cape
<worn around wrist> an imperial metal bracer
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 19: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5300
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 293/293  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 74  Exp: 0
Armor: pierce: -73  bash: -75  slash: -75  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 5  Carry weight: 25
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 20: `Harnessimp: goto 5301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Main Street [Room 5301]
  This is a magnificent street, immaculate all over. The streets are filled
with people rushing from building to building and a balmy zephyr blows by
you.  The whole city is teeming with activity.  A cobbled alley leads north
and south.  Children run pass you as they play tag.

<<20>>
```

</details>

### Step 21: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Main Street [Room 5301]
  This is a magnificent street, immaculate all over. The streets are filled
with people rushing from building to building and a balmy zephyr blows by
you.  The whole city is teeming with activity.  A cobbled alley leads north
and south.  Children run pass you as they play tag.

<<20>>
```

</details>

### Step 22: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5301:
North - A back alley (room 5339)
East  - The Grand Gate of Thalos (room 5300)
South - A back alley (room 5355)
West  - Main Street (room 5302)

<<20>>
```

</details>

### Step 23: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Main Street'
Area: 'Old Thalos'
Vnum: 5301  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a magnificent street, immaculate all over. The streets are filled
with people rushing from building to building and a balmy zephyr blows by
you.  The whole city is teeming with activity.  A cobbled alley leads north
and south.  Children run pass you as they play tag.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5339.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It's a cobbled alley.
Door: 1.  To: 5300.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The entrance to the city lies this way.
Door: 2.  To: 5355.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It's a cobbled alley.
Door: 3.  To: 5302.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main Street lies this way.

<<20>>
```

</details>

### Step 24: `Harnessimp: goto 5302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Main Street [Room 5302]
  This is a magnificent street, immaculate all over.  The streets are filled
with people rushing from building to building and a balmy zephyr blows by you.
The whole city is teeming with activity.  On one side is a beautiful house
while on the other is the entrance to a large mansion.  Sounds of people hard
at work echo within the mansion.  Near the center of town you see a large
domed building, magnificent and immense.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 25: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Main Street [Room 5302]
  This is a magnificent street, immaculate all over.  The streets are filled
with people rushing from building to building and a balmy zephyr blows by you.
The whole city is teeming with activity.  On one side is a beautiful house
while on the other is the entrance to a large mansion.  Sounds of people hard
at work echo within the mansion.  Near the center of town you see a large
domed building, magnificent and immense.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 26: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5302:
North - An impressive house (room 5336)
East  - Main Street (room 5301)
South - The city hall (room 5332)
West  - A Garden Path (room 5303)

<<20>>
```

</details>

### Step 27: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Main Street'
Area: 'Old Thalos'
Vnum: 5302  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a magnificent street, immaculate all over.  The streets are filled
with people rushing from building to building and a balmy zephyr blows by you.
The whole city is teeming with activity.  On one side is a beautiful house
while on the other is the entrance to a large mansion.  Sounds of people hard
at work echo within the mansion.  Near the center of town you see a large
domed building, magnificent and immense.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5336.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A store lies this way.
Door: 1.  To: 5301.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main Street continues back east.
Door: 2.  To: 5332.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The main building in the city, the City Hall is there.
Door: 3.  To: 5303.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A lush, green garden path lies this way.

<<20>>
```

</details>

### Step 28: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 29: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5302
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 30: `Harnessimp: goto 5303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5303]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.

<<20>>
```

</details>

### Step 31: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5303]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.

<<20>>
```

</details>

### Step 32: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5303:
North - A Garden Path (room 5304)
East  - Main Street (room 5302)
South - A Garden Path (room 5306)
West  - The Temple of Thalos (room 5350)

<<20>>
```

</details>

### Step 33: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Old Thalos'
Vnum: 5303  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5304.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 1.  To: 5302.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This is the main street leading to the city's entrance.
Door: 2.  To: 5306.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 3.  To: 5350.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can hear music coming from within the temple.

<<20>>
```

</details>

### Step 34: `Harnessimp: goto 5304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5304]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 35: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5304]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 36: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5304:
North - A Side Street (room 5311)
South - A Garden Path (room 5303)
West  - A garden path (room 5305)

<<20>>
```

</details>

### Step 37: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Old Thalos'
Vnum: 5304  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5311.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street leads off to the northern half of the city.
Door: 2.  To: 5303.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 3.  To: 5305.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.

<<20>>
```

</details>

### Step 38: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 39: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5304
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 52/52  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 40: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn as shield>    an imperial shield
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 41: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5304
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 304/304  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 1  Silver: 11  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 58
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 4  Carry weight: 20
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 42: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 43: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5304
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 66/66  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 44: `Harnessimp: goto 5305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A garden path [Room 5305]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.

<<20>>
```

</details>

### Step 45: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A garden path [Room 5305]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.

<<20>>
```

</details>

### Step 46: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5305:
East  - A Garden Path (room 5304)
South - The Temple of Thalos (room 5350)

<<20>>
```

</details>

### Step 47: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A garden path'
Area: 'Old Thalos'
Vnum: 5305  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5304.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 2.  To: 5350.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can hear music coming from within the temple.

<<20>>
```

</details>

### Step 48: `Harnessimp: goto 5306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5306]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 49: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5306]
  A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 50: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5306:
North - A Garden Path (room 5303)
South - A side street (room 5312)

<<20>>
```

</details>

### Step 51: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Old Thalos'
Vnum: 5306  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center
of the city. Flowers grow on the sides of the path and the lush trees are
laden with fruit.  Vines and ivy snake up the sides of the temple, making this
temple truly a blend of nature and man's work of art.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5303.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 2.  To: 5312.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street leads to the southern half of the city.

<<20>>
```

</details>

### Step 52: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 53: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5306
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 55/55  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 54: `Harnessimp: goto 5307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The market place [Room 5307]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
A female citizen of Thalos is here, showing off her new dress.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 55: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The market place [Room 5307]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
A female citizen of Thalos is here, showing off her new dress.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 56: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5307:
North - The jewelery stand (room 5325)
South - The produce stand (room 5320)
West  - The market place (room 5308)

<<20>>
```

</details>

### Step 57: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The market place'
Area: 'Old Thalos'
Vnum: 5307  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5325.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small table is here, laden with fine jewelery and gems sold by the jeweler.
Door: 2.  To: 5320.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Fruits and vegetables are piled on boxes waiting to be sold and eaten.
Door: 3.  To: 5308.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place continues.

<<20>>
```

</details>

### Step 58: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn about waist>  an imperial belt
<worn around wrist> an imperial metal bracer
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 59: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5307
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 292/292  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 72  Exp: 0
Armor: pierce: -68  bash: -70  slash: -70  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 5  Carry weight: 25
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 60: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 61: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5307
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 62: `Harnessimp: goto 5308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The market place [Room 5308]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 63: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The market place [Room 5308]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 64: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5308:
North - The tapestry stand (room 5322)
East  - The market place (room 5307)
South - The meat stand (room 5317)

<<20>>
```

</details>

### Step 65: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The market place'
Area: 'Old Thalos'
Vnum: 5308  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes.  The little shops are
filled with goods sold to the demanding public.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5322.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Beautiful carpets and enormous bales of silk are being stared with awe by
the citizens.
Door: 1.  To: 5307.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The center of the market lies this way.
Door: 2.  To: 5317.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: >From the great smell, the meat and poultry stand must be south!

<<20>>
```

</details>

### Step 66: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 67: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5308
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 68/68  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 68: `Harnessimp: goto 5309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5309]
  This small side street leads east and west into back alleys while
to the south you see a beautifully designed temple. Shrieks of little
children playing games in the distance catch your attention.

<<20>>
```

</details>

### Step 69: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5309]
  This small side street leads east and west into back alleys while
to the south you see a beautifully designed temple. Shrieks of little
children playing games in the distance catch your attention.

<<20>>
```

</details>

### Step 70: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5309:
East  - A back alley (room 5343)
South - A Side Street (room 5310)
West  - A back alley (room 5328)

<<20>>
```

</details>

### Step 71: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Old Thalos'
Vnum: 5309  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads east and west into back alleys while
to the south you see a beautifully designed temple. Shrieks of little
children playing games in the distance catch your attention.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5343.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5310.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5328.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 72: `Harnessimp: goto 5310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5310]
  You are in the common section of the city. More buildings made of
clay and stone be dazzles you. Most of these homes are designed so
beautifully you just cant keep your eyes off them.  The street
continues north and south and buildings line the street.
A pet lamia stands here waiting for her next command.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 73: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5310]
  You are in the common section of the city. More buildings made of
clay and stone be dazzles you. Most of these homes are designed so
beautifully you just cant keep your eyes off them.  The street
continues north and south and buildings line the street.
A pet lamia stands here waiting for her next command.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 74: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5310:
North - A Side Street (room 5309)
East  - A Resting Room (room 5344)
South - A Side Street (room 5311)
West  - A simple clay dwelling (room 5326)

<<20>>
```

</details>

### Step 75: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Old Thalos'
Vnum: 5310  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in the common section of the city. More buildings made of
clay and stone be dazzles you. Most of these homes are designed so
beautifully you just cant keep your eyes off them.  The street
continues north and south and buildings line the street.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5309.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5344.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: A small doorway leads into a little humble dwelling.
Door: 2.  To: 5311.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5326.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small clay dwelling sits here.

<<20>>
```

</details>

### Step 76: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 77: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5310
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 56/56  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 78: `Harnessimp: goto 5311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5311]
  This small side street leads away from the garden path to the south.
Around you stand large numbers of commoners' houses.  Many citizens
pass by you with a friendly hello.  You almost feel like home here.

<<20>>
```

</details>

### Step 79: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5311]
  This small side street leads away from the garden path to the south.
Around you stand large numbers of commoners' houses.  Many citizens
pass by you with a friendly hello.  You almost feel like home here.

<<20>>
```

</details>

### Step 80: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5311:
North - A Side Street (room 5310)
East  - A Public Library (room 5337)
South - A Garden Path (room 5304)
West  - A stone dwelling (room 5327)

<<20>>
```

</details>

### Step 81: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Old Thalos'
Vnum: 5311  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads away from the garden path to the south.
Around you stand large numbers of commoners' houses.  Many citizens
pass by you with a friendly hello.  You almost feel like home here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5310.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5337.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: An unusually tall dwelling stands looming over you.
Door: 2.  To: 5304.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A garden path circles around the temple.
Door: 3.  To: 5327.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Here lies a small stone house with a thatched roof.

<<20>>
```

</details>

### Step 82: `Harnessimp: goto 5312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A side street [Room 5312]
  This small side street leads south away from the temple into the
business section of town. To the east is the famous City Hall of Thalos.
Well disciplined guards stand at attention, watching over the city hall, but
you don't see any source of threats in THIS city.  North is a garden path,
west is a smithy, and this side street continues south.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 83: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A side street [Room 5312]
  This small side street leads south away from the temple into the
business section of town. To the east is the famous City Hall of Thalos.
Well disciplined guards stand at attention, watching over the city hall, but
you don't see any source of threats in THIS city.  North is a garden path,
west is a smithy, and this side street continues south.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 84: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5312:
North - A Garden Path (room 5306)
East  - The city hall (room 5332)
South - A side street (room 5313)
West  - The smithy (room 5321)

<<20>>
```

</details>

### Step 85: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Old Thalos'
Vnum: 5312  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads south away from the temple into the
business section of town. To the east is the famous City Hall of Thalos.
Well disciplined guards stand at attention, watching over the city hall, but
you don't see any source of threats in THIS city.  North is a garden path,
west is a smithy, and this side street continues south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5306.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small garden path encircles the temple.
Door: 1.  To: 5332.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: You see what is most definitely city hall.  This building is the most
elaborate of all the building here in Thalos.
Door: 2.  To: 5313.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5321.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Inside the building you see long pieces of metal, an oven, and some
anvils.  Obviously a smithy.

<<20>>
```

</details>

### Step 86: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 87: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5312
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 88: `Harnessimp: goto 5313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A side street [Room 5313]
  This small side street is lined with great beautifully designed
buildings. To the north is the magnificent temple while to the
east lies the entrance to a small friendly tavern. The street continues
north and south.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 89: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A side street [Room 5313]
  This small side street is lined with great beautifully designed
buildings. To the north is the magnificent temple while to the
east lies the entrance to a small friendly tavern. The street continues
north and south.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 90: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5313:
North - A side street (room 5312)
East  - The Tavern of the Sun (room 5330)
South - A side street (room 5314)
West  - The guild house (room 5319)

<<20>>
```

</details>

### Step 91: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Old Thalos'
Vnum: 5313  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street is lined with great beautifully designed
buildings. To the north is the magnificent temple while to the
east lies the entrance to a small friendly tavern. The street continues
north and south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5312.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5330.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: From the looks of it, this is a very impressive two story abode.
The entire first floor is covered with a huge marble bar with merry men
telling tall tales and drinking their fill.
Door: 2.  To: 5314.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5319.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This seems to be the only guild house in the entire city. You feel uneasy
about this building.  For some reason it seems not to belong.

<<20>>
```

</details>

### Step 92: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn on finger>    an imperial city guard signet ring
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn as shield>    an imperial shield
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 93: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5313
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 301/301  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 46  Exp: 0
Armor: pierce: -69  bash: -69  slash: -69  magic: 54
Hit: 4  Dam: 9  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 4  Carry weight: 21
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 94: `Harnessimp: goto 5314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A side street [Room 5314]
  You are at the end of a long street leading to the center of the city.
A long alley runs east and west.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 95: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A side street [Room 5314]
  You are at the end of a long street leading to the center of the city.
A long alley runs east and west.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 96: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5314:
North - A side street (room 5313)
East  - A back alley (room 5351)
South - A busy shop (room 5329)
West  - A back alley (room 5318)

<<20>>
```

</details>

### Step 97: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Old Thalos'
Vnum: 5314  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are at the end of a long street leading to the center of the city.
A long alley runs east and west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5313.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5351.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5329.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5318.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 98: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 99: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5314
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 51/51  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 100: `Harnessimp: goto 5315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Under another grand watchtower [Room 5315]
  You stand at the base of a tall ivy covered watchtower built to
protect the city from invaders.  You get the feeling of safety here in
Thalos.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 101: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Under another grand watchtower [Room 5315]
  You stand at the base of a tall ivy covered watchtower built to
protect the city from invaders.  You get the feeling of safety here in
Thalos.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 102: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5315:
North - A back alley (room 5316)
East  - A back alley (room 5318)
Up    - The south-west watchtower (room 5347)

<<20>>
```

</details>

### Step 103: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Under another grand watchtower'
Area: 'Old Thalos'
Vnum: 5315  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the base of a tall ivy covered watchtower built to
protect the city from invaders.  You get the feeling of safety here in
Thalos.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5316.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5318.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5347.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 104: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn about body>   an imperial cape
<worn about waist>  an imperial belt
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 105: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5315
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 291/291  Mana: 137/137  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 73  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 5  Carry weight: 25
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 106: `Harnessimp: goto 5316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A back alley [Room 5316]
  This alley leads to the rear of meat stand. The aroma of fresh and
char-broiled meat catches your sense of smell.  You wipe the drool
off your chin the instant you know it is there.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 107: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A back alley [Room 5316]
  This alley leads to the rear of meat stand. The aroma of fresh and
char-broiled meat catches your sense of smell.  You wipe the drool
off your chin the instant you know it is there.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 108: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5316:
North - The meat stand (room 5317)
South - Under another grand watchtower (room 5315)

<<20>>
```

</details>

### Step 109: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5316  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This alley leads to the rear of meat stand. The aroma of fresh and
char-broiled meat catches your sense of smell.  You wipe the drool
off your chin the instant you know it is there.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5317.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the back-side of the market place meat stand.
Door: 2.  To: 5315.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 110: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 111: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5316
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 53/53  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 112: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 113: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen resident
Vnum: 923  Format: new  Race: human  Group: 0  Sex: male  Room: 934
Count: 7  Killed: 0
Str: 12(12)  Int: 13(13)  Wis: 11(11)  Dex: 15(15)  Con: 12(12)
Hp: 66/66  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 1000  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis detect_hidden sanctuary prot_evil flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: A citizen
Long  description: A citizen of this town is strolling down the street here.
Mobile has special procedure spec_thief.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 6.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 6.

<<20>>
```

</details>

### Step 114: `Harnessimp: goto 5317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The meat stand [Room 5317]
  A large stand has been set up here with metal hooks and wooden racks
in the background.  Hanging on the hooks are huge slabs of meat
and other game.  This stand is packed with produce, and a sudden burst
of laughter catches you by surprise as little children play around
your ankles.
George the Butcher is here whacking away at a side of beef.

<<20>>
```

</details>

### Step 115: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The meat stand [Room 5317]
  A large stand has been set up here with metal hooks and wooden racks
in the background.  Hanging on the hooks are huge slabs of meat
and other game.  This stand is packed with produce, and a sudden burst
of laughter catches you by surprise as little children play around
your ankles.
George the Butcher is here whacking away at a side of beef.

<<20>>
```

</details>

### Step 116: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5317:
North - The market place (room 5308)
East  - The produce stand (room 5320)
South - A back alley (room 5316)

<<20>>
```

</details>

### Step 117: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The meat stand'
Area: 'Old Thalos'
Vnum: 5317  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A large stand has been set up here with metal hooks and wooden racks
in the background.  Hanging on the hooks are huge slabs of meat
and other game.  This stand is packed with produce, and a sudden burst
of laughter catches you by surprise as little children play around
your ankles.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5308.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place lies this way.
Door: 1.  To: 5320.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This is a cart full of fresh vegetables and fruits.  You are almost
tempted to take some.
Door: 2.  To: 5316.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 118: `Harnessimp: look george`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Looking down at you with blood splattered all over his face and apron,
he asks, 'How much you want?'
George the Butcher is in excellent condition.

George the Butcher is using:
<wielded>           a meat cleaver

<<20>>
```

</details>

### Step 119: `Harnessimp: stat mob george`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle george butcher
Vnum: 5311  Format: new  Race: human  Group: 0  Sex: male  Room: 5317
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 879/879  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 600  Gold: 0  Silver: 32  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 12  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 6  Carry weight: 62
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: George the Butcher
Long  description: George the Butcher is here whacking away at a side of beef.

<<20>>
```

</details>

### Step 120: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
George the Butcher says 'Sorry, I am closed. Come back tomorrow.'

<<20>>
```

</details>

### Step 121: `Harnessimp: goto 5318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5318]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.

<<20>>
```

</details>

### Step 122: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5318]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.

<<20>>
```

</details>

### Step 123: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5318:
East  - A side street (room 5314)
West  - Under another grand watchtower (room 5315)

<<20>>
```

</details>

### Step 124: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5318  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to a wider street and west to one of
the city watchtowers.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5314.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street welcomes you.
Door: 3.  To: 5315.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 125: `Harnessimp: goto 5319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The guild house [Room 5319]
  You are standing in this city's ONLY guild house.  Tables and chairs
are set about for the occupants' comfort.  Weapons are stacked neatly on the
weapons rack.  Each weapon looks polished, sharpened, and oiled.
Draped along the back wall is the proud banner of Thalos in all its glory.
A fanatic priest is here, foretelling the destruction of Thalos.

<<20>>
```

</details>

### Step 126: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The guild house [Room 5319]
  You are standing in this city's ONLY guild house.  Tables and chairs
are set about for the occupants' comfort.  Weapons are stacked neatly on the
weapons rack.  Each weapon looks polished, sharpened, and oiled.
Draped along the back wall is the proud banner of Thalos in all its glory.
A fanatic priest is here, foretelling the destruction of Thalos.

<<20>>
```

</details>

### Step 127: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5319:
East  - A side street (room 5313)

<<20>>
```

</details>

### Step 128: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The guild house'
Area: 'Old Thalos'
Vnum: 5319  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in this city's ONLY guild house.  Tables and chairs
are set about for the occupants' comfort.  Weapons are stacked neatly on the
weapons rack.  Each weapon looks polished, sharpened, and oiled.
Draped along the back wall is the proud banner of Thalos in all its glory.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5313.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the building.

<<20>>
```

</details>

### Step 129: `Harnessimp: look priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The priest must have lost his mind.  He keeps saying that one day, evil will
prevail and take over Thalos and bring the whole city down.  Obviously, no one
listens to this fool.  The priest's right fist is covered in golden silk,
and he clenches it at you.  Other than that, he is dressed all in black.
The fanatic priest is in excellent condition.

The fanatic priest is using:
<worn around neck>  (Glowing) a demon-faced talisman
<worn about body>   a black silk robe
<wielded>           a long slim dagger

<<20>>
```

</details>

### Step 130: `Harnessimp: stat mob priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle priest
Vnum: 5306  Format: new  Race: human  Group: 0  Sex: male  Room: 5319
Count: 1  Killed: 0
Str: 14(4)  Int: 13(13)  Wis: 16(16)  Dex: 12(4)  Con: 13(13)
Hp: 129/129  Mana: 159/162  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -500  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 38  bash: 38  slash: 38  magic: 90
Hit: -1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 18
Act: npc sentinel wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the fanatic priest
Long  description: A fanatic priest is here, foretelling the destruction of Thalos.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 131: `Harnessimp: goto 5320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The produce stand [Room 5320]
  A large cart sits here carrying fresh fruit and vegetables.
Hungry children swarm all about the tasty treats the merchants are
giving out for free.
Farmer Betty looks at you sweetly offering you some apples.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 132: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The produce stand [Room 5320]
  A large cart sits here carrying fresh fruit and vegetables.
Hungry children swarm all about the tasty treats the merchants are
giving out for free.
Farmer Betty looks at you sweetly offering you some apples.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 133: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5320:
North - The market place (room 5307)
West  - The meat stand (room 5317)

<<20>>
```

</details>

### Step 134: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The produce stand'
Area: 'Old Thalos'
Vnum: 5320  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A large cart sits here carrying fresh fruit and vegetables.
Hungry children swarm all about the tasty treats the merchants are
giving out for free.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5307.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is jammed packed with people scurrying about.
Door: 3.  To: 5317.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A strong aromatic smell emanates from the meat stand next to you.

<<20>>
```

</details>

### Step 135: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 136: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5320
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 54/54  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 137: `Harnessimp: look farmer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She smiles at you meekly.
Farmer Betty is in excellent condition.

<<20>>
```

</details>

### Step 138: `Harnessimp: stat mob farmer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle farmer betty
Vnum: 5312  Format: new  Race: human  Group: 0  Sex: female  Room: 5320
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 890/890  Mana: 161/161  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 650  Gold: 0  Silver: 64  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 5  Carry weight: 11
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: Farmer Betty
Long  description: Farmer Betty looks at you sweetly offering you some apples.

<<20>>
```

</details>

### Step 139: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Farmer Betty says 'Sorry, I am closed. Come back tomorrow.'

<<20>>
```

</details>

### Step 140: `Harnessimp: goto 5321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smithy [Room 5321]
  In here you find tools and anvils used to make various weapons
and items. The walls are fully stocked with pieces of armor and weaponry.
Ben the Smith sells metal odds and ends to anyone interested.

<<20>>
```

</details>

### Step 141: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smithy [Room 5321]
  In here you find tools and anvils used to make various weapons
and items. The walls are fully stocked with pieces of armor and weaponry.
Ben the Smith sells metal odds and ends to anyone interested.

<<20>>
```

</details>

### Step 142: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5321:
East  - A side street (room 5312)

<<20>>
```

</details>

### Step 143: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The smithy'
Area: 'Old Thalos'
Vnum: 5321  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
In here you find tools and anvils used to make various weapons
and items. The walls are fully stocked with pieces of armor and weaponry.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5312.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the building.

<<20>>
```

</details>

### Step 144: `Harnessimp: look ben`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ben tries to pawn his various wares to you.
Ben the Smith is in excellent condition.

<<20>>
```

</details>

### Step 145: `Harnessimp: stat mob ben`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle ben smith
Vnum: 5314  Format: new  Race: human  Group: 0  Sex: male  Room: 5321
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 900/900  Mana: 182/182  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 600  Gold: 0  Silver: 43  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 15
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: Ben the Smith
Long  description: Ben the Smith sells metal odds and ends to anyone interested.

<<20>>
```

</details>

### Step 146: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ben the Smith says 'Sorry, I am closed. Come back tomorrow.'

<<20>>
```

</details>

### Step 147: `Harnessimp: goto 5322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tapestry stand [Room 5322]
  Beautiful tapestries and rugs hang all over the walls.  Fancy
robes and various articles of clothing hang about for sale. You stare with
awe at how much work must have been put into these cloths.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 148: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tapestry stand [Room 5322]
  Beautiful tapestries and rugs hang all over the walls.  Fancy
robes and various articles of clothing hang about for sale. You stare with
awe at how much work must have been put into these cloths.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 149: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5322:
North - A back alley (room 5323)
East  - The jewelery stand (room 5325)
South - The market place (room 5308)

<<20>>
```

</details>

### Step 150: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The tapestry stand'
Area: 'Old Thalos'
Vnum: 5322  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Beautiful tapestries and rugs hang all over the walls.  Fancy
robes and various articles of clothing hang about for sale. You stare with
awe at how much work must have been put into these cloths.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5323.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5325.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A fine jewelry stand lies majestically next to you.
Door: 2.  To: 5308.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is swarming with people scurrying about.

<<20>>
```

</details>

### Step 151: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 152: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5322
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 54/54  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 153: `Harnessimp: goto 5323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5323]
  A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of expensive clothes and rugs.

<<20>>
```

</details>

### Step 154: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5323]
  A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of expensive clothes and rugs.

<<20>>
```

</details>

### Step 155: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5323:
North - Under the watchtower (room 5324)
South - The tapestry stand (room 5322)

<<20>>
```

</details>

### Step 156: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5323  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of expensive clothes and rugs.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5324.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 2.  To: 5322.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 157: `Harnessimp: goto 5324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the watchtower [Room 5324]
  You stand under one of the city watchtowers built to protect
the city from invaders.  You know that you are safe from any danger.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 158: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the watchtower [Room 5324]
  You stand under one of the city watchtowers built to protect
the city from invaders.  You know that you are safe from any danger.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 159: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5324:
East  - A back alley (room 5328)
South - A back alley (room 5323)
Up    - The north-west watchtower (room 5346)

<<20>>
```

</details>

### Step 160: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under the watchtower'
Area: 'Old Thalos'
Vnum: 5324  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand under one of the city watchtowers built to protect
the city from invaders.  You know that you are safe from any danger.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5328.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5323.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5346.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Above you stands a tall watchtower.

<<20>>
```

</details>

### Step 161: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn as shield>    an imperial shield
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 162: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5324
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 300/300  Mana: 139/139  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 77  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 58
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 4  Carry weight: 20
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 163: `Harnessimp: goto 5325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The jewelery stand [Room 5325]
  A table stands covered with fine jewelery and gems.  The jeweler
stands proudly over his collection as he polishes and cleans each one.

<<20>>
```

</details>

### Step 164: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The jewelery stand [Room 5325]
  A table stands covered with fine jewelery and gems.  The jeweler
stands proudly over his collection as he polishes and cleans each one.

<<20>>
```

</details>

### Step 165: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5325:
South - The market place (room 5307)
West  - The tapestry stand (room 5322)

<<20>>
```

</details>

### Step 166: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The jewelery stand'
Area: 'Old Thalos'
Vnum: 5325  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A table stands covered with fine jewelery and gems.  The jeweler
stands proudly over his collection as he polishes and cleans each one.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5307.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is packed with people scurrying about doing their
business.
Door: 3.  To: 5322.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Next to you is a stand full of fine clothes and expensive rugs.

<<20>>
```

</details>

### Step 167: `Harnessimp: goto 5326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A simple clay dwelling [Room 5326]
  This is a very plain house with a few chairs and a bed.
A warmed and lit fireplace suggests that the dwelling is currently
occupied.  You should leave before the owner finds you here.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 168: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A simple clay dwelling [Room 5326]
  This is a very plain house with a few chairs and a bed.
A warmed and lit fireplace suggests that the dwelling is currently
occupied.  You should leave before the owner finds you here.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 169: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5326:
East  - A Side Street (room 5310)

<<20>>
```

</details>

### Step 170: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A simple clay dwelling'
Area: 'Old Thalos'
Vnum: 5326  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a very plain house with a few chairs and a bed.
A warmed and lit fireplace suggests that the dwelling is currently
occupied.  You should leave before the owner finds you here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5310.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Outside is a small side street.

<<20>>
```

</details>

### Step 171: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 172: `Harnessimp: stat mob lamia`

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

### Step 173: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 174: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5326
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 72/72  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 175: `Harnessimp: goto 5327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A stone dwelling [Room 5327]
  This small house is the dwelling of a humble citizen of Thalos.
A few rafters stand with thatched straw blowing with the wind gusts
blowing through the city.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 176: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A stone dwelling [Room 5327]
  This small house is the dwelling of a humble citizen of Thalos.
A few rafters stand with thatched straw blowing with the wind gusts
blowing through the city.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 177: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5327:
East  - A Side Street (room 5311)

<<20>>
```

</details>

### Step 178: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A stone dwelling'
Area: 'Old Thalos'
Vnum: 5327  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small house is the dwelling of a humble citizen of Thalos.
A few rafters stand with thatched straw blowing with the wind gusts
blowing through the city.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5311.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the house.

<<20>>
```

</details>

### Step 179: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 180: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5327
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 5  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 181: `Harnessimp: goto 5328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5328]
  A narrow alley leads east to one of the city watchtowers and west to
a small side street.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 182: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5328]
  A narrow alley leads east to one of the city watchtowers and west to
a small side street.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 183: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5328:
East  - A Side Street (room 5309)
West  - Under the watchtower (room 5324)

<<20>>
```

</details>

### Step 184: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5328  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to one of the city watchtowers and west to
a small side street.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5309.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5324.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 185: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 186: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5328
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 56/56  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 187: `Harnessimp: goto 5329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A busy shop [Room 5329]
  From the outside this place looks like an ordinary building,
but inside these cramped quarters you discover a shop filled with
armor, weapons, and various other goods. A small sign posted on the wall
flutters in the wind.
Thaellor is here selling his metal wares.

<<20>>
```

</details>

### Step 188: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A busy shop [Room 5329]
  From the outside this place looks like an ordinary building,
but inside these cramped quarters you discover a shop filled with
armor, weapons, and various other goods. A small sign posted on the wall
flutters in the wind.
Thaellor is here selling his metal wares.

<<20>>
```

</details>

### Step 189: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5329:
North - A side street (room 5314)

<<20>>
```

</details>

### Step 190: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A busy shop'
Area: 'Old Thalos'
Vnum: 5329  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
From the outside this place looks like an ordinary building,
but inside these cramped quarters you discover a shop filled with
armor, weapons, and various other goods. A small sign posted on the wall
flutters in the wind.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5314.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the shop.

<<20>>
```

</details>

### Step 191: `Harnessimp: look thaellor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Thaellor sweats rivers and complains about the heat as he pounds the
metal into items of defense and destruction.
Thaellor the dwarf is in excellent condition.

<<20>>
```

</details>

### Step 192: `Harnessimp: stat mob thaellor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle thaellor dwarf
Vnum: 5313  Format: new  Race: human  Group: 0  Sex: female  Room: 5329
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 883/883  Mana: 178/178  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 550  Gold: 0  Silver: 35  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: Thaellor the dwarf
Long  description: Thaellor is here selling his metal wares.

<<20>>
```

</details>

### Step 193: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can't buy anything here.

<<20>>
```

</details>

### Step 194: `Harnessimp: goto 5330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Tavern of the Sun [Room 5330]
  A glorious place, this tavern is second home for many citizens of
Thalos.  Tables and chairs are set in rows, bottles and glasses filled, and
a small performance stage teaming with dazzling entertainment. Musical
instruments and personal belongings lie in piles belonging to each member
of this room.
A citizen of Thalos is here, conversing with everyone.
A female citizen of Thalos is here, showing off her new dress.
Dan the Barkeep stands by the counter wiping a glass.
A bard sings of the glory of Thalos.
A bard sings of the glory of Thalos.

<<20>>
```

</details>

### Step 195: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Tavern of the Sun [Room 5330]
  A glorious place, this tavern is second home for many citizens of
Thalos.  Tables and chairs are set in rows, bottles and glasses filled, and
a small performance stage teaming with dazzling entertainment. Musical
instruments and personal belongings lie in piles belonging to each member
of this room.
A citizen of Thalos is here, conversing with everyone.
A female citizen of Thalos is here, showing off her new dress.
Dan the Barkeep stands by the counter wiping a glass.
A bard sings of the glory of Thalos.
A bard sings of the glory of Thalos.

<<20>>
```

</details>

### Step 196: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5330:
West  - A side street (room 5313)

<<20>>
```

</details>

### Step 197: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Tavern of the Sun'
Area: 'Old Thalos'
Vnum: 5330  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A glorious place, this tavern is second home for many citizens of
Thalos.  Tables and chairs are set in rows, bottles and glasses filled, and
a small performance stage teaming with dazzling entertainment. Musical
instruments and personal belongings lie in piles belonging to each member
of this room.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 3.  To: 5313.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the tavern.

<<20>>
```

</details>

### Step 198: `Harnessimp: look musician`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This musical fellow plays a happy song with his fellow comrades.
Bard of Thalos is in excellent condition.

Bard of Thalos is using:
<held>              a golden harp

<<20>>
```

</details>

### Step 199: `Harnessimp: stat mob musician`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle musician bard
Vnum: 5329  Format: new  Race: human  Group: 0  Sex: male  Room: 5330
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(11)  Con: 13(13)
Hp: 105/105  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 450  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 100
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: bard of Thalos
Long  description: A bard sings of the glory of Thalos.

<<20>>
```

</details>

### Step 200: `Harnessimp: look dan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks at you, and says, 'What's your poison, stranger?'
Dan the Barkeep is in excellent condition.

<<20>>
```

</details>

### Step 201: `Harnessimp: stat mob dan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dan barkeep
Vnum: 5310  Format: new  Race: human  Group: 0  Sex: male  Room: 5330
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 883/883  Mana: 173/173  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 600  Gold: 0  Silver: 48  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 3  Carry weight: 5
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: Dan the Barkeep
Long  description: Dan the Barkeep stands by the counter wiping a glass.

<<20>>
```

</details>

### Step 202: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 203: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5330
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 70/70  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 204: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0    21 -- ] a quart of port brew
[ 0    12 -- ] a quart of ale
[ 0    14 -- ] a shot of whiskey

<<20>>
```

</details>

### Step 205: `Harnessimp: goto 5331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
South wing of the city hall [Room 5331]
  You stand in a large room attached to this end of the hallway which
leads back north to the reception area. Pedestals and columns stand
faithfully.  Valuable items hang from the walls each to be admired
by onlookers.  Chairs lie around, and a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
     A beautiful desk made from a gigantic sea shell is here.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
The mayor of Thalos is sitting here, doing his paperwork.

<<20>>
```

</details>

### Step 206: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
South wing of the city hall [Room 5331]
  You stand in a large room attached to this end of the hallway which
leads back north to the reception area. Pedestals and columns stand
faithfully.  Valuable items hang from the walls each to be admired
by onlookers.  Chairs lie around, and a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
     A beautiful desk made from a gigantic sea shell is here.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
The mayor of Thalos is sitting here, doing his paperwork.

<<20>>
```

</details>

### Step 207: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5331:
North - The city hall (room 5332)
East  - The private gardens and courtyard of Thalos (room 5334)

<<20>>
```

</details>

### Step 208: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'South wing of the city hall'
Area: 'Old Thalos'
Vnum: 5331  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in a large room attached to this end of the hallway which
leads back north to the reception area. Pedestals and columns stand
faithfully.  Valuable items hang from the walls each to be admired
by onlookers.  Chairs lie around, and a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
Characters: harnessimp oldstyle oldstyle.
Objects:    desk.
Door: 0.  To: 5332.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The long hallway leads back to the main reception area of the city hall.
Door: 1.  To: 5334.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 209: `Harnessimp: look mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He looks very busy, but he takes the time to say, 'Hi!  Welcome to Thalos!'
He looks very proud of his work.
The mayor of Thalos is in excellent condition.

The mayor of Thalos is using:
<held>              an engraved ebony seal

<<20>>
```

</details>

### Step 210: `Harnessimp: stat mob mayor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle mayor
Vnum: 5309  Format: new  Race: human  Group: 0  Sex: female  Room: 5331
Count: 1  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 353/353  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 800  Gold: 0  Silver: 25  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mayor of Thalos
Long  description: The mayor of Thalos is sitting here, doing his paperwork.

<<20>>
```

</details>

### Step 211: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn about body>   an imperial cape
<worn about waist>  an imperial belt
<worn around wrist> an imperial metal bracer
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 212: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5331
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 296/296  Mana: 148/148  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 66  Exp: 0
Armor: pierce: -58  bash: -60  slash: -60  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 4  Carry weight: 20
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 213: `Harnessimp: look in desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 214: `Harnessimp: goto 5332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The city hall [Room 5332]
  This is the main reception area of Thalos' city hall. The walls have
been painted in pure white and thick lush carpet line the floor wall to wall.
A side door on the west wall allows you to go out to one of the city's side
streets.  Hallways lead south and east.
A female citizen of Thalos is here, showing off her new dress.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 215: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The city hall [Room 5332]
  This is the main reception area of Thalos' city hall. The walls have
been painted in pure white and thick lush carpet line the floor wall to wall.
A side door on the west wall allows you to go out to one of the city's side
streets.  Hallways lead south and east.
A female citizen of Thalos is here, showing off her new dress.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 216: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5332:
North - Main Street (room 5302)
East  - East wing of the city hall (room 5333)
South - South wing of the city hall (room 5331)
West  - A side street (room 5312)

<<20>>
```

</details>

### Step 217: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The city hall'
Area: 'Old Thalos'
Vnum: 5332  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the main reception area of Thalos' city hall. The walls have
been painted in pure white and thick lush carpet line the floor wall to wall.
A side door on the west wall allows you to go out to one of the city's side
streets.  Hallways lead south and east.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5302.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past the city hall.
Door: 1.  To: 5333.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A hallway leads to the east wing of the city hall.
Door: 2.  To: 5331.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A hallway leads to the south wing of the city hall.
Door: 3.  To: 5312.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 218: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 219: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5332
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 52/52  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 220: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 221: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5332
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 65/65  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 222: `Harnessimp: goto 5333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
East wing of the city hall [Room 5333]
  Here lies fancy office, possibly the mayor's. A few green plants
and pieces of furniture make this place breathtaking.  There is a large
glass cabinet along the wall. A long hallway leads west back to the
reception area and an ivy-covered archway leads south into a private
courtyard.
     A sturdy glass cabinet is here.

<<20>>
```

</details>

### Step 223: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
East wing of the city hall [Room 5333]
  Here lies fancy office, possibly the mayor's. A few green plants
and pieces of furniture make this place breathtaking.  There is a large
glass cabinet along the wall. A long hallway leads west back to the
reception area and an ivy-covered archway leads south into a private
courtyard.
     A sturdy glass cabinet is here.

<<20>>
```

</details>

### Step 224: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5333:
South - The private gardens and courtyard of Thalos (room 5334)
West  - The city hall (room 5332)

<<20>>
```

</details>

### Step 225: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'East wing of the city hall'
Area: 'Old Thalos'
Vnum: 5333  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here lies fancy office, possibly the mayor's. A few green plants
and pieces of furniture make this place breathtaking.  There is a large
glass cabinet along the wall. A long hallway leads west back to the
reception area and an ivy-covered archway leads south into a private
courtyard.
Characters: harnessimp.
Objects:    cabinet.
Door: 2.  To: 5334.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5332.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 226: `Harnessimp: look in cabinet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 227: `Harnessimp: goto 5334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The private gardens and courtyard of Thalos [Room 5334]
  You stare in awe as the beauty of this place takes you by
surprise.  Exotic flowers and trees are planted in neat rows and lawn
benches line the walk ways.  A large marble fountain in the center of the
courtyard stands. Above stands one of the four watchtowers. Archways
north and west lead back into the city hall.
     An elaborate white marble fountain is here.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 228: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The private gardens and courtyard of Thalos [Room 5334]
  You stare in awe as the beauty of this place takes you by
surprise.  Exotic flowers and trees are planted in neat rows and lawn
benches line the walk ways.  A large marble fountain in the center of the
courtyard stands. Above stands one of the four watchtowers. Archways
north and west lead back into the city hall.
     An elaborate white marble fountain is here.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 229: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5334:
North - East wing of the city hall (room 5333)
West  - South wing of the city hall (room 5331)

<<20>>
```

</details>

### Step 230: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The private gardens and courtyard of Thalos'
Area: 'Old Thalos'
Vnum: 5334  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stare in awe as the beauty of this place takes you by
surprise.  Exotic flowers and trees are planted in neat rows and lawn
benches line the walk ways.  A large marble fountain in the center of the
courtyard stands. Above stands one of the four watchtowers. Archways
north and west lead back into the city hall.
Characters: harnessimp oldstyle oldstyle.
Objects:    fountain.
Door: 0.  To: 5333.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5331.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 231: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 232: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5334
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 53/53  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 233: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn on finger>    an imperial city guard signet ring
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn as shield>    an imperial shield
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 234: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5334
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 295/295  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 95  Exp: 0
Armor: pierce: -69  bash: -69  slash: -69  magic: 54
Hit: 4  Dam: 9  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pound
Fighting: (none)
Carry number: 4  Carry weight: 21
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 235: `Harnessimp: goto 5335`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small guard house [Room 5335]
  This is the barracks for Thalos' cityguards.  Guards populate this
shack ready, willing, and able to ward off any trouble.  This small
shack stands guarding both to the entrance to the city and to the city hall.
(White Aura) An imperial cityguard overseeing patrols in the city.
(White Aura) An imperial cityguard overseeing patrols in the city.
(White Aura) An imperial cityguard overseeing patrols in the city.

<<20>>
```

</details>

### Step 236: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small guard house [Room 5335]
  This is the barracks for Thalos' cityguards.  Guards populate this
shack ready, willing, and able to ward off any trouble.  This small
shack stands guarding both to the entrance to the city and to the city hall.
(White Aura) An imperial cityguard overseeing patrols in the city.
(White Aura) An imperial cityguard overseeing patrols in the city.
(White Aura) An imperial cityguard overseeing patrols in the city.

<<20>>
```

</details>

### Step 237: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5335:
East  - A back alley (room 5355)

<<20>>
```

</details>

### Step 238: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A small guard house'
Area: 'Old Thalos'
Vnum: 5335  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is the barracks for Thalos' cityguards.  Guards populate this
shack ready, willing, and able to ward off any trouble.  This small
shack stands guarding both to the entrance to the city and to the city hall.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5355.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The alley runs by this building.

<<20>>
```

</details>

### Step 239: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment,
he is looking at a map of Thalos aside his fellow co-workers keeping
track of each city patrol.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn around neck>  an imperial cloak
<worn on torso>     an imperial chest plate
<worn about body>   an imperial cape
<worn about waist>  an imperial belt
<worn around wrist> an imperial metal bracer
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 240: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5320  Format: new  Race: human  Group: 0  Sex: male  Room: 5335
Count: 3  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 300/300  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 83  Exp: 0
Armor: pierce: -78  bash: -80  slash: -80  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 6  Carry weight: 30
Act: npc sentinel scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: An imperial cityguard
Long  description: An imperial cityguard overseeing patrols in the city.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 241: `Harnessimp: goto 5336`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
An impressive house [Room 5336]
  This house houses the Defender of Thalos.  He represents all that
is good and right in this city.  As the most skilled fighting machine,
he is the commander of the guard.
(White Aura) Gordon the Brave, the Defender of Thalos, is here, looking at no
one but you, the only stranger in town.

<<20>>
```

</details>

### Step 242: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
An impressive house [Room 5336]
  This house houses the Defender of Thalos.  He represents all that
is good and right in this city.  As the most skilled fighting machine,
he is the commander of the guard.
(White Aura) Gordon the Brave, the Defender of Thalos, is here, looking at no
one but you, the only stranger in town.

<<20>>
```

</details>

### Step 243: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5336:
South - Main Street (room 5302)

<<20>>
```

</details>

### Step 244: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'An impressive house'
Area: 'Old Thalos'
Vnum: 5336  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This house houses the Defender of Thalos.  He represents all that
is good and right in this city.  As the most skilled fighting machine,
he is the commander of the guard.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5302.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past this dwelling.

<<20>>
```

</details>

### Step 245: `Harnessimp: look gordon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Gordon is dressed in full mithril plate, and he looks indestructible.  He eyes
you suspiciously not only because you are a stranger, but because you are an
ARMED stranger.  Better not do any funny stuff in his presence.
Gordon the Brave is in excellent condition.

Gordon the Brave is using:
<worn on torso>     a beautiful iron breast plate
<worn on head>      a mithril helm
<worn on legs>      a set of mithril leggings
<worn on feet>      a pair of mithril boots
<worn on hands>     a pair of mithril gauntlets
<worn on arms>      some mithril sleeves
<worn about waist>  a mithril girth
<wielded>           a two-handed sword
<held>              an engraved ivory seal

<<20>>
```

</details>

### Step 246: `Harnessimp: stat mob gordon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle gordon defender
Vnum: 5305  Format: new  Race: human  Group: 0  Sex: male  Room: 5336
Count: 1  Killed: 0
Str: 22(22)  Int: 18(18)  Wis: 19(19)  Dex: 19(21)  Con: 21(23)
Hp: 1444/1444  Mana: 198/198  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: 1000  Gold: 7  Silver: 47  Exp: 0
Armor: pierce: -255  bash: -255  slash: -255  magic: -26
Hit: 13  Dam: 22  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  slash
Fighting: (none)
Carry number: 9  Carry weight: 123
Act: npc warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: Gordon the Brave
Long  description: Gordon the Brave, the Defender of Thalos, is here, looking at no
one but you, the only stranger in town.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 35.

<<20>>
```

</details>

### Step 247: `Harnessimp: goto 5337`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Public Library [Room 5337]
  This seems to be the tallest structure in the city.  Rows and rows of books
line the 20 foot tall bookcases, and a quiet serenity can be felt by all here.
The librarian is here shelving books away neatly.

<<20>>
```

</details>

### Step 248: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Public Library [Room 5337]
  This seems to be the tallest structure in the city.  Rows and rows of books
line the 20 foot tall bookcases, and a quiet serenity can be felt by all here.
The librarian is here shelving books away neatly.

<<20>>
```

</details>

### Step 249: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5337:
East  - The Library Addition (room 5338)
West  - A Side Street (room 5311)
Up    - On the second floor of the library (room 5345)

<<20>>
```

</details>

### Step 250: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Public Library'
Area: 'Old Thalos'
Vnum: 5337  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This seems to be the tallest structure in the city.  Rows and rows of books
line the 20 foot tall bookcases, and a quiet serenity can be felt by all here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5338.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Another room in the library is here.
Door: 3.  To: 5311.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street winds past this building.
Door: 4.  To: 5345.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a second floor to the library.

<<20>>
```

</details>

### Step 251: `Harnessimp: look librarian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The librarian looks busy and whispers, 'Shhh!'
The librarian is in excellent condition.

<<20>>
```

</details>

### Step 252: `Harnessimp: stat mob librarian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle librarian
Vnum: 5315  Format: new  Race: human  Group: 0  Sex: female  Room: 5337
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 101/101  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 500  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the librarian
Long  description: The librarian is here shelving books away neatly.

<<20>>
```

</details>

### Step 253: `Harnessimp: goto 5338`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Library Addition [Room 5338]
  There are more shelves and tables here.  Vials of strange potions line a
section of the wall, and books and other items of power line another.  The exit
is to the west.
A citizen of Thalos is here, conversing with everyone.
An old wizard sits quietly at the counter waiting for a sale.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 254: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Library Addition [Room 5338]
  There are more shelves and tables here.  Vials of strange potions line a
section of the wall, and books and other items of power line another.  The exit
is to the west.
A citizen of Thalos is here, conversing with everyone.
An old wizard sits quietly at the counter waiting for a sale.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 255: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5338:
West  - A Public Library (room 5337)

<<20>>
```

</details>

### Step 256: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Library Addition'
Area: 'Old Thalos'
Vnum: 5338  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
There are more shelves and tables here.  Vials of strange potions line a
section of the wall, and books and other items of power line another.  The exit
is to the west.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 3.  To: 5337.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The main room of the library is there.

<<20>>
```

</details>

### Step 257: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 258: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5338
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 51/51  Mana: 105/105  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 259: `Harnessimp: look wizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This old wizard almost looks like he is about to fall over and sleep.
An old wizard is in excellent condition.

<<20>>
```

</details>

### Step 260: `Harnessimp: stat mob wizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle wizard
Vnum: 5317  Format: new  Race: human  Group: 0  Sex: male  Room: 5338
Count: 1  Killed: 0
Str: 17(17)  Int: 21(21)  Wis: 18(18)  Dex: 19(19)  Con: 18(18)
Hp: 808/808  Mana: 241/241  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 550  Gold: 0  Silver: 41  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: -30
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 5d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: an old wizard
Long  description: An old wizard sits quietly at the counter waiting for a sale.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 261: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 262: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5338
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 69/69  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 263: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
An old wizard says 'Sorry, I am closed. Come back tomorrow.'

<<20>>
```

</details>

### Step 264: `Harnessimp: goto 5339`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5339]
  A narrow back alley goes south to main street and north towards
a watchtower.  People quietly pass you by.

<<20>>
```

</details>

### Step 265: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5339]
  A narrow back alley goes south to main street and north towards
a watchtower.  People quietly pass you by.

<<20>>
```

</details>

### Step 266: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5339:
North - A back alley (room 5340)
South - Main Street (room 5301)

<<20>>
```

</details>

### Step 267: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5339  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley goes south to main street and north towards
a watchtower.  People quietly pass you by.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5340.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a mighty watchtower north.
Door: 2.  To: 5301.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past here.

<<20>>
```

</details>

### Step 268: `Harnessimp: goto 5340`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A back alley [Room 5340]
  A narrow back alley leads north to one of the city watchtowers
and south towards main street.  The shade cast by the watchtower is very
refreshing.
A female citizen of Thalos is here, showing off her new dress.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 269: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A back alley [Room 5340]
  A narrow back alley leads north to one of the city watchtowers
and south towards main street.  The shade cast by the watchtower is very
refreshing.
A female citizen of Thalos is here, showing off her new dress.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 270: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5340:
North - Under a watchtower (room 5341)
South - A back alley (room 5339)

<<20>>
```

</details>

### Step 271: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5340  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley leads north to one of the city watchtowers
and south towards main street.  The shade cast by the watchtower is very
refreshing.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5341.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 2.  To: 5339.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The cobbled alley continues on.

<<20>>
```

</details>

### Step 272: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 273: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5340
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 53/53  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 274: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 275: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5340
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 69/69  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 276: `Harnessimp: goto 5341`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5341]
  You stand under a tall watchtower. Narrow back alleys lead west and
south and a sturdy ladder leads up into the tower.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 277: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5341]
  You stand under a tall watchtower. Narrow back alleys lead west and
south and a sturdy ladder leads up into the tower.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.

<<20>>
```

</details>

### Step 278: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5341:
South - A back alley (room 5340)
West  - A back alley (room 5343)
Up    - The north-east watchtower (room 5348)

<<20>>
```

</details>

### Step 279: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under a watchtower'
Area: 'Old Thalos'
Vnum: 5341  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand under a tall watchtower. Narrow back alleys lead west and
south and a sturdy ladder leads up into the tower.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5340.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5343.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5348.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see up the powerful watchtower.

<<20>>
```

</details>

### Step 280: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn about body>   an imperial cape
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 281: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5341
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 299/299  Mana: 136/136  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 83  Exp: 0
Armor: pierce: -50  bash: -50  slash: -50  magic: 60
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 10
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 282: `Harnessimp: goto 5342`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A bath house [Room 5342]
  This is the bath house for the commoners of the city. Hot steamy water
wells up from a hole in the floor. Obviously there is a hot spring located
under the city (making the decision to put a city here seem much more
reasonable). To the west is another room.
A man is here bathing.

<<20>>
```

</details>

### Step 283: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A bath house [Room 5342]
  This is the bath house for the commoners of the city. Hot steamy water
wells up from a hole in the floor. Obviously there is a hot spring located
under the city (making the decision to put a city here seem much more
reasonable). To the west is another room.
A man is here bathing.

<<20>>
```

</details>

### Step 284: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5342:
North - A back alley (room 5343)
West  - A Resting Room (room 5344)

<<20>>
```

</details>

### Step 285: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A bath house'
Area: 'Old Thalos'
Vnum: 5342  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the bath house for the commoners of the city. Hot steamy water
wells up from a hole in the floor. Obviously there is a hot spring located
under the city (making the decision to put a city here seem much more
reasonable). To the west is another room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5343.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A cobbled alley is there.
Door: 3.  To: 5344.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Another resting room is here.

<<20>>
```

</details>

### Step 286: `Harnessimp: look bather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate and join him and the others in the soothing pool.
A man is in excellent condition.

<<20>>
```

</details>

### Step 287: `Harnessimp: stat mob bather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle bather man
Vnum: 5319  Format: new  Race: human  Group: 0  Sex: male  Room: 5342
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 62/62  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 650  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a man
Long  description: A man is here bathing.

<<20>>
```

</details>

### Step 288: `Harnessimp: goto 5343`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5343]
  A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.  It looks very inviting.

<<20>>
```

</details>

### Step 289: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5343]
  A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.  It looks very inviting.

<<20>>
```

</details>

### Step 290: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5343:
East  - Under a watchtower (room 5341)
South - A bath house (room 5342)
West  - A Side Street (room 5309)

<<20>>
```

</details>

### Step 291: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5343  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.  It looks very inviting.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5341.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A watchtower stands a silent vigil over the city.
Door: 2.  To: 5342.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You hear laughter and splashing.
Door: 3.  To: 5309.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street greets you.

<<20>>
```

</details>

### Step 292: `Harnessimp: goto 5344`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A Resting Room [Room 5344]
  You are in a resting room.  Soft mats line the floor, and you see many
people just relaxing on them.  The comfort of this place is so inviting, you
want to join them.  Great amounts of steam issue forth from the hole in the
east wall.
A female citizen of Thalos is here, showing off her new dress.
A citizen of Thalos is here, conversing with everyone.
A beautiful woman is here offering you a massage.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 293: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A Resting Room [Room 5344]
  You are in a resting room.  Soft mats line the floor, and you see many
people just relaxing on them.  The comfort of this place is so inviting, you
want to join them.  Great amounts of steam issue forth from the hole in the
east wall.
A female citizen of Thalos is here, showing off her new dress.
A citizen of Thalos is here, conversing with everyone.
A beautiful woman is here offering you a massage.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 294: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5344:
East  - A bath house (room 5342)
West  - A Side Street (room 5310)

<<20>>
```

</details>

### Step 295: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Resting Room'
Area: 'Old Thalos'
Vnum: 5344  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a resting room.  Soft mats line the floor, and you see many
people just relaxing on them.  The comfort of this place is so inviting, you
want to join them.  Great amounts of steam issue forth from the hole in the
east wall.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5342.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5310.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the building.

<<20>>
```

</details>

### Step 296: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 297: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5344
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 52/52  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 298: `Harnessimp: look masseuse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, and you jump to her offer for a massage.
A beautiful masseuse is in excellent condition.

<<20>>
```

</details>

### Step 299: `Harnessimp: stat mob masseuse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle masseuse woman
Vnum: 5318  Format: new  Race: human  Group: 0  Sex: female  Room: 5344
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 58/58  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 700  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a beautiful masseuse
Long  description: A beautiful woman is here offering you a massage.

<<20>>
```

</details>

### Step 300: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is beautiful, dressed in a sundress that sparkles with gems sown in.  She
smiles at you, and your heart flutters at the thought that you have her
attention, if only for a moment.
A female citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 301: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen woman female
Vnum: 5304  Format: new  Race: human  Group: 0  Sex: female  Room: 5344
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 63/63  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a female citizen of Thalos
Long  description: A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 302: `Harnessimp: goto 5345`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the second floor of the library [Room 5345]
  You see more books here.  Through windows, you have a glorious view of
a nearby bay.  Birds fly by your window.
A young scholar studies quietly in the corner.

<<20>>
```

</details>

### Step 303: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the second floor of the library [Room 5345]
  You see more books here.  Through windows, you have a glorious view of
a nearby bay.  Birds fly by your window.
A young scholar studies quietly in the corner.

<<20>>
```

</details>

### Step 304: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5345:
Down  - A Public Library (room 5337)

<<20>>
```

</details>

### Step 305: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'On the second floor of the library'
Area: 'Old Thalos'
Vnum: 5345  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more books here.  Through windows, you have a glorious view of
a nearby bay.  Birds fly by your window.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5337.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 306: `Harnessimp: look scholar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This young scholar is studying to be a priest.
A young scholar is in excellent condition.

<<20>>
```

</details>

### Step 307: `Harnessimp: stat mob scholar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle scholar boy
Vnum: 5316  Format: new  Race: human  Group: 0  Sex: male  Room: 5345
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 80/80  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 500  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a young scholar
Long  description: A young scholar studies quietly in the corner.

<<20>>
```

</details>

### Step 308: `Harnessimp: goto 5346`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The north-west watchtower [Room 5346]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains.  You are
confident nothing can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 309: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The north-west watchtower [Room 5346]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains.  You are
confident nothing can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 310: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5346:
Down  - Under the watchtower (room 5324)

<<20>>
```

</details>

### Step 311: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The north-west watchtower'
Area: 'Old Thalos'
Vnum: 5346  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains.  You are
confident nothing can touch this tower.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5324.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 312: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 313: `Harnessimp: stat mob lamia`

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

### Step 314: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature.  It stands here guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<wielded>           a two-handed sword

<<20>>
```

</details>

### Step 315: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5308  Format: new  Race: human  Group: 0  Sex: none  Room: 5346
Count: 4  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 892/892  Mana: 191/191  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 1000  Gold: 1  Silver: 211  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 4  Dam: 14  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 26
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: the stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 30.

<<20>>
```

</details>

### Step 316: `Harnessimp: goto 5347`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-west watchtower [Room 5347]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south bay stretches to the horizon.  You are confident nothing can touch this
tower.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 317: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-west watchtower [Room 5347]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south bay stretches to the horizon.  You are confident nothing can touch this
tower.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 318: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5347:
Down  - Under another grand watchtower (room 5315)

<<20>>
```

</details>

### Step 319: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The south-west watchtower'
Area: 'Old Thalos'
Vnum: 5347  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south bay stretches to the horizon.  You are confident nothing can touch this
tower.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5315.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 320: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature.  It stands here guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<wielded>           a two-handed sword

<<20>>
```

</details>

### Step 321: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5308  Format: new  Race: human  Group: 0  Sex: none  Room: 5347
Count: 4  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 889/889  Mana: 181/181  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 1000  Gold: 2  Silver: 16  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 4  Dam: 14  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 24
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: the stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 30.

<<20>>
```

</details>

### Step 322: `Harnessimp: goto 5348`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The north-east watchtower [Room 5348]
  You stand atop one of the city watchtowers. The view is magnificent
from here.  Green fields stretch to the horizon.  You are confident nothing
can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 323: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The north-east watchtower [Room 5348]
  You stand atop one of the city watchtowers. The view is magnificent
from here.  Green fields stretch to the horizon.  You are confident nothing
can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 324: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5348:
Down  - Under a watchtower (room 5341)

<<20>>
```

</details>

### Step 325: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The north-east watchtower'
Area: 'Old Thalos'
Vnum: 5348  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here.  Green fields stretch to the horizon.  You are confident nothing
can touch this tower.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 5.  To: 5341.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 326: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 327: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5348
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 51/51  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 328: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature.  It stands here guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<wielded>           a two-handed sword
<held>              a pearly white stone

<<20>>
```

</details>

### Step 329: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5308  Format: new  Race: human  Group: 0  Sex: none  Room: 5348
Count: 4  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 891/891  Mana: 162/162  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 1000  Gold: 1  Silver: 74  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 4  Dam: 14  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 25
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: the stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 30.

<<20>>
```

</details>

### Step 330: `Harnessimp: goto 5350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
The Temple of Thalos [Room 5350]
  You stand within one of the most holy places in the realm. This stunning
domed temple houses the city's worshipers en masse. Long benches line the
aisles and the altar glistens with the gold and platinum inlay.The walls and
roof are all made of ceramic, making this place reflect the sun well.
    The greenery around the temple itself makes this place a great blend of
nature and man's works of art.
     A beautiful dark green cloak has been dropped by someone.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.
(White Aura) The priest of Thalos tells you of the glories of this city.
You meet a baby beholder's cute gaze!

<<20>>
```

</details>

### Step 331: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
The Temple of Thalos [Room 5350]
  You stand within one of the most holy places in the realm. This stunning
domed temple houses the city's worshipers en masse. Long benches line the
aisles and the altar glistens with the gold and platinum inlay.The walls and
roof are all made of ceramic, making this place reflect the sun well.
    The greenery around the temple itself makes this place a great blend of
nature and man's works of art.
     A beautiful dark green cloak has been dropped by someone.
A citizen of Thalos is here, conversing with everyone.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.
(White Aura) The priest of Thalos tells you of the glories of this city.
You meet a baby beholder's cute gaze!

<<20>>
```

</details>

### Step 332: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5350:
North - A garden path (room 5305)
East  - A Garden Path (room 5303)

<<20>>
```

</details>

### Step 333: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Temple of Thalos'
Area: 'Old Thalos'
Vnum: 5350  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 136.
Description:
You stand within one of the most holy places in the realm. This stunning
domed temple houses the city's worshipers en masse. Long benches line the
aisles and the altar glistens with the gold and platinum inlay.The walls and
roof are all made of ceramic, making this place reflect the sun well.
    The greenery around the temple itself makes this place a great blend of
nature and man's works of art.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle oldstyle.
Objects:    cloak.
Door: 0.  To: 5305.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street leads to the northern half of the city.
Door: 1.  To: 5303.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street leads out to the main gate of the city.

<<20>>
```

</details>

### Step 334: `Harnessimp: look baby`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
It has a large central eye that blinks like a guppy and eyestalks atop the
round body which can charm you with its cuteness.  Baby beholders are known for
their playful personality.  Hmmm....  It looks like the baby is teething!
The baby beholder is in excellent condition.

The baby beholder is using:
<held>              a clear stone

<<20>>
```

</details>

### Step 335: `Harnessimp: stat mob baby`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle baby beholder
Vnum: 5300  Format: new  Race: human  Group: 0  Sex: none  Room: 5350
Count: 1  Killed: 0
Str: 11(11)  Int: 15(15)  Wis: 12(12)  Dex: 13(13)  Con: 12(12)
Hp: 55/55  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 7  Exp: 0
Armor: pierce: 63  bash: 63  slash: 63  magic: 83
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel scavenger wimpy mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the baby beholder
Long  description: You meet a baby beholder's cute gaze!
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 336: `Harnessimp: look priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He stands here gloriously telling of Thalos's history, how it is now referred by
the world as 'The City of Peace'.  He is very happy to be the high priest here.
The priest of Thalos is in excellent condition.

The priest of Thalos is using:
<held>              (Invis) a green serpentine staff

<<20>>
```

</details>

### Step 337: `Harnessimp: stat mob priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle priest
Vnum: 5307  Format: new  Race: human  Group: 0  Sex: male  Room: 5350
Count: 1  Killed: 0
Str: 17(17)  Int: 16(16)  Wis: 19(19)  Dex: 15(15)  Con: 16(16)
Hp: 341/341  Mana: 218/218  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 1000  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: -50  bash: -50  slash: -50  magic: 50
Hit: 2  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 12
Act: npc sentinel cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the priest of Thalos
Long  description: The priest of Thalos tells you of the glories of this city.
Mobile has special procedure spec_cast_cleric.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 20.

<<20>>
```

</details>

### Step 338: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 339: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5350
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 54/54  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 340: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn as shield>    an imperial shield
<wielded>           an imperial sword

<<20>>
```

</details>

### Step 341: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5350
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 297/297  Mana: 137/137  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 99  Exp: 0
Armor: pierce: -45  bash: -45  slash: -45  magic: 58
Hit: 4  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 10
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 342: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 343: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5350
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 6  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 344: `Harnessimp: goto 5351`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5351]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.  Little kids play tag around you.

<<20>>
```

</details>

### Step 345: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5351]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.  Little kids play tag around you.

<<20>>
```

</details>

### Step 346: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5351:
East  - Under a watchtower (room 5352)
West  - A side street (room 5314)

<<20>>
```

</details>

### Step 347: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5351  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to a wider street and west to one of
the city watchtowers.  Little kids play tag around you.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5352.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 3.  To: 5314.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street greets you.

<<20>>
```

</details>

### Step 348: `Harnessimp: goto 5352`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5352]
  You stand at the base of a tall watchtower built to protect the city
from invaders.  From the looks of things, its doing a great job.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 349: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5352]
  You stand at the base of a tall watchtower built to protect the city
from invaders.  From the looks of things, its doing a great job.
(White Aura) An imperial cityguard is here, keeping the peace of Thalos.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 350: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5352:
North - A back alley (room 5353)
West  - A back alley (room 5351)
Up    - The south-east watchtower (room 5354)

<<20>>
```

</details>

### Step 351: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under a watchtower'
Area: 'Old Thalos'
Vnum: 5352  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the base of a tall watchtower built to protect the city
from invaders.  From the looks of things, its doing a great job.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5353.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5351.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5354.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 352: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 353: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5352
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 50/50  Mana: 113/113  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 354: `Harnessimp: look guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

An imperial cityguard is using:
<worn on finger>    an imperial city guard signet ring
<worn on torso>     an imperial chest plate
<worn about body>   an imperial cape
<worn about waist>  an imperial belt
<wielded>           an imperial mace

<<20>>
```

</details>

### Step 355: `Harnessimp: stat mob guard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle guard imperial cityguard
Vnum: 5303  Format: new  Race: human  Group: 0  Sex: male  Room: 5352
Count: 11  Killed: 0
Str: 18(18)  Int: 14(14)  Wis: 15(15)  Dex: 15(15)  Con: 17(17)
Hp: 298/298  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: 1000  Gold: 0  Silver: 63  Exp: 0
Armor: pierce: -74  bash: -74  slash: -74  magic: 56
Hit: 4  Dam: 9  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 3d4  Message:  pierce
Fighting: (none)
Carry number: 4  Carry weight: 21
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: an imperial cityguard
Long  description: An imperial cityguard is here, keeping the peace of Thalos.
Mobile has special procedure spec_guard.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 17.

<<20>>
```

</details>

### Step 356: `Harnessimp: goto 5353`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A back alley [Room 5353]
  A narrow alley leads south to one of the city watchtowers.

<<20>>
```

</details>

### Step 357: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A back alley [Room 5353]
  A narrow alley leads south to one of the city watchtowers.

<<20>>
```

</details>

### Step 358: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5353:
North - A back alley (room 5355)
South - Under a watchtower (room 5352)

<<20>>
```

</details>

### Step 359: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5353  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads south to one of the city watchtowers.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5355.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The alley continues to the north.
Door: 2.  To: 5352.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 360: `Harnessimp: goto 5354`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-east watchtower [Room 5354]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the you see the bay.  You're confident nothing can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 361: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-east watchtower [Room 5354]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the you see the bay.  You're confident nothing can touch this tower.
In the corner you see a large, stone golem faithfully standing watch.
A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 362: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5354:
Down  - Under a watchtower (room 5352)

<<20>>
```

</details>

### Step 363: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The south-east watchtower'
Area: 'Old Thalos'
Vnum: 5354  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the you see the bay.  You're confident nothing can touch this tower.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 5.  To: 5352.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 364: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

The pet lamia is using:
<worn around neck>  a lamia collar

<<20>>
```

</details>

### Step 365: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia pet
Vnum: 5301  Format: new  Race: human  Group: 0  Sex: female  Room: 5354
Count: 20  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 52/52  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 500  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 57  bash: 57  slash: 57  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the pet lamia
Long  description: A pet lamia stands here waiting for her next command.

<<20>>
```

</details>

### Step 366: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature.  It stands here guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<wielded>           a two-handed sword
<held>              a lavender and green stone

<<20>>
```

</details>

### Step 367: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5308  Format: new  Race: human  Group: 0  Sex: none  Room: 5354
Count: 4  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 894/894  Mana: 164/164  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 1000  Gold: 1  Silver: 93  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 4  Dam: 14  Saves: -2  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 25
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: the stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 30.

<<20>>
```

</details>

### Step 368: `Harnessimp: goto 5355`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5355]
  A narrow alley leads north to the main street, and south toward a tall
watchtower.  A building is to the west.

<<20>>
```

</details>

### Step 369: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5355]
  A narrow alley leads north to the main street, and south toward a tall
watchtower.  A building is to the west.

<<20>>
```

</details>

### Step 370: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5355:
North - Main Street (room 5301)
South - A back alley (room 5353)
West  - A small guard house (room 5335)

<<20>>
```

</details>

### Step 371: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Old Thalos'
Vnum: 5355  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads north to the main street, and south toward a tall
watchtower.  A building is to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5301.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see main street.
Door: 2.  To: 5353.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5335.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a little building.

<<20>>
```

</details>

### Step 372: `Harnessimp: goto 5356`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5356]
  The trail ends here, with tall, leafy, green trees all around you.
To the west, you can see a huge beautiful and radiant city.  Something
about it gives you a relaxed feeling.  To the east is your way back home.
A small snake slithers between the grass.

<<20>>
```

</details>

### Step 373: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5356]
  The trail ends here, with tall, leafy, green trees all around you.
To the west, you can see a huge beautiful and radiant city.  Something
about it gives you a relaxed feeling.  To the east is your way back home.
A small snake slithers between the grass.

<<20>>
```

</details>

### Step 374: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5356:
East  - Too dark to tell (room 5357)
West  - The Grand Gate of Thalos (room 5300)

<<20>>
```

</details>

### Step 375: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail at the end of the dwarf forest'
Area: 'Old Thalos'
Vnum: 5356  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The trail ends here, with tall, leafy, green trees all around you.
To the west, you can see a huge beautiful and radiant city.  Something
about it gives you a relaxed feeling.  To the east is your way back home.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5357.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail.
Door: 3.  To: 5300.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see Thalos!

<<20>>
```

</details>

### Step 376: `Harnessimp: look snake`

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

### Step 377: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle snake
Vnum: 5326  Format: new  Race: snake  Group: 0  Sex: none  Room: 5356
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 53/53  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: a harmless snake
Long  description: A small snake slithers between the grass.

<<20>>
```

</details>

### Step 378: `Harnessimp: goto 5357`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5357]
  A side trail here leads from the dwarf forest.  It is definitely milder
here.  The trail continues to the east from here.

<<20>>
```

</details>

### Step 379: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5357]
  A side trail here leads from the dwarf forest.  It is definitely milder
here.  The trail continues to the east from here.

<<20>>
```

</details>

### Step 380: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5357:
East  - Too dark to tell (room 5358)
West  - Too dark to tell (room 5356)

<<20>>
```

</details>

### Step 381: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A trail at the end of the dwarf forest'
Area: 'Old Thalos'
Vnum: 5357  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A side trail here leads from the dwarf forest.  It is definitely milder
here.  The trail continues to the east from here.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5358.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the bend ahead of you.
Door: 3.  To: 5356.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue on.

<<20>>
```

</details>

### Step 382: `Harnessimp: goto 5358`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5358]
  You see tall, healthy green trees here.  The trail bends north to
west from here.
A deer stares back at you.

<<20>>
```

</details>

### Step 383: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5358]
  You see tall, healthy green trees here.  The trail bends north to
west from here.
A deer stares back at you.

<<20>>
```

</details>

### Step 384: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5358:
North - Too dark to tell (room 5359)
West  - Too dark to tell (room 5357)

<<20>>
```

</details>

### Step 385: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Old Thalos'
Vnum: 5358  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see tall, healthy green trees here.  The trail bends north to
west from here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5359.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail bend north.
Door: 3.  To: 5357.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail bend west.

<<20>>
```

</details>

### Step 386: `Harnessimp: look deer`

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

### Step 387: `Harnessimp: stat mob deer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle deer
Vnum: 5323  Format: new  Race: human  Group: 0  Sex: male  Room: 5358
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 82/82  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a deer
Long  description: A deer stares back at you.

<<20>>
```

</details>

### Step 388: `Harnessimp: goto 5359`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5359]
  You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.

<<20>>
```

</details>

### Step 389: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5359]
  You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.

<<20>>
```

</details>

### Step 390: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5359:
North - Too dark to tell (room 5360)
South - Too dark to tell (room 5358)

<<20>>
```

</details>

### Step 391: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Old Thalos'
Vnum: 5359  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5360.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5358.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 392: `Harnessimp: goto 5360`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5360]
  You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 393: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5360]
  You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.
A female citizen of Thalos is here, showing off her new dress.

<<20>>
```

</details>

### Step 394: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5360:
North - Too dark to tell (room 5361)
South - Too dark to tell (room 5359)

<<20>>
```

</details>

### Step 395: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Old Thalos'
Vnum: 5360  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more big green trees here.  It looks almost as if this place was
blessed by a god to be green and mild.  The trail leads north and south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5361.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5359.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 396: `Harnessimp: goto 5361`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5361]
  You see many big green trees here.  You see many leaves on these huge
trees.  Grass layer the ground with 2 inches of padding.

<<20>>
```

</details>

### Step 397: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5361]
  You see many big green trees here.  You see many leaves on these huge
trees.  Grass layer the ground with 2 inches of padding.

<<20>>
```

</details>

### Step 398: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5361:
North - The Cross Roads (room 5362)
South - Too dark to tell (room 5360)

<<20>>
```

</details>

### Step 399: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Old Thalos'
Vnum: 5361  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see many big green trees here.  You see many leaves on these huge
trees.  Grass layer the ground with 2 inches of padding.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5362.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5360.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 400: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 401: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen resident
Vnum: 923  Format: new  Race: human  Group: 0  Sex: male  Room: 934
Count: 7  Killed: 0
Str: 12(12)  Int: 13(13)  Wis: 11(11)  Dex: 15(15)  Con: 12(12)
Hp: 66/66  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 1000  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 80
Hit: 0  Dam: 1  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger thief
Comm: no_shout no_tell no_channels
Offense: backstab disarm dodge kick_dirt trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible detect_invis detect_hidden sanctuary prot_evil flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: A citizen
Long  description: A citizen of this town is strolling down the street here.
Mobile has special procedure spec_thief.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 6.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 6.

<<20>>
```

</details>

### Step 402: `Harnessimp: goto 5362`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Cross Roads [Room 5362]
  The roads cross here.  Midgaard is to the west.  To the east, you see the
stately oaks and poplars of the holy grove.  A wide path leads south through
the dwarven forest.  To the north is a very desolate trail.

<<20>>
```

</details>

### Step 403: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Cross Roads [Room 5362]
  The roads cross here.  Midgaard is to the west.  To the east, you see the
stately oaks and poplars of the holy grove.  A wide path leads south through
the dwarven forest.  To the north is a very desolate trail.

<<20>>
```

</details>

### Step 404: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5362:
North - The Lane (room 5363)
East  - Too dark to tell (room 5369)
South - Too dark to tell (room 5361)
West  - City Entrance (room 5364)

<<20>>
```

</details>

### Step 405: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The Cross Roads'
Area: 'Old Thalos'
Vnum: 5362  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The roads cross here.  Midgaard is to the west.  To the east, you see the
stately oaks and poplars of the holy grove.  A wide path leads south through
the dwarven forest.  To the north is a very desolate trail.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5363.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5369.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5361.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5364.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 406: `Harnessimp: goto 5363`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Lane [Room 5363]
  You are strolling along a pleasant, shady lane. The road is lined on both
sides by tall, stately trees which lend the scene with a sense of quiet
serenity. You can follow the road north or south.

<<20>>
```

</details>

### Step 407: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Lane [Room 5363]
  You are strolling along a pleasant, shady lane. The road is lined on both
sides by tall, stately trees which lend the scene with a sense of quiet
serenity. You can follow the road north or south.

<<20>>
```

</details>

### Step 408: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5363:
North - The Plains (room 5365)
South - The Cross Roads (room 5362)

<<20>>
```

</details>

### Step 409: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The Lane'
Area: 'Old Thalos'
Vnum: 5363  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are strolling along a pleasant, shady lane. The road is lined on both
sides by tall, stately trees which lend the scene with a sense of quiet
serenity. You can follow the road north or south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5365.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5362.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 410: `Harnessimp: goto 5364`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
City Entrance [Room 5364]
  You stand on the outskirts of a construction site - Midgaard; the capital
of this land. The road leads east into the peace and quiet - and dangers -
of the forest; and to the west it becomes the main street of the town;
surrounded by building foundations of unfinished shops, houses, and temple.

<<20>>
```

</details>

### Step 411: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
City Entrance [Room 5364]
  You stand on the outskirts of a construction site - Midgaard; the capital
of this land. The road leads east into the peace and quiet - and dangers -
of the forest; and to the west it becomes the main street of the town;
surrounded by building foundations of unfinished shops, houses, and temple.

<<20>>
```

</details>

### Step 412: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5364:
East  - The Cross Roads (room 5362)
West  - Outside the East Gate of Midgaard (room 5385)

<<20>>
```

</details>

### Step 413: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'City Entrance'
Area: 'Old Thalos'
Vnum: 5364  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You stand on the outskirts of a construction site - Midgaard; the capital
of this land. The road leads east into the peace and quiet - and dangers -
of the forest; and to the west it becomes the main street of the town;
surrounded by building foundations of unfinished shops, houses, and temple.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5362.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5385.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 414: `Harnessimp: goto 5365`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Plains [Room 5365]
  You are standing on the plains. This is a vast desolate place where the
wind can howl undisturbed since nothing but you bars its way. However you
are not the first to wander here. Before you somebody has left footprints.
The footprints make a path that looks rather bewildered and is not the kind
of path to lead to anywhere significant or important but it seems to have
made up its mind to enter the hills far away north.  A little distance
further, you lose the trail and decide not to get lost.

<<20>>
```

</details>

### Step 415: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Plains [Room 5365]
  You are standing on the plains. This is a vast desolate place where the
wind can howl undisturbed since nothing but you bars its way. However you
are not the first to wander here. Before you somebody has left footprints.
The footprints make a path that looks rather bewildered and is not the kind
of path to lead to anywhere significant or important but it seems to have
made up its mind to enter the hills far away north.  A little distance
further, you lose the trail and decide not to get lost.

<<20>>
```

</details>

### Step 416: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5365:
South - The Lane (room 5363)

<<20>>
```

</details>

### Step 417: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Plains'
Area: 'Old Thalos'
Vnum: 5365  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the plains. This is a vast desolate place where the
wind can howl undisturbed since nothing but you bars its way. However you
are not the first to wander here. Before you somebody has left footprints.
The footprints make a path that looks rather bewildered and is not the kind
of path to lead to anywhere significant or important but it seems to have
made up its mind to enter the hills far away north.  A little distance
further, you lose the trail and decide not to get lost.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5363.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 418: `Harnessimp: goto 5366`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5366]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of contentedness and relief seeping through You,
as if great burdens have been lifted from Your shoulders. From here, friendly-
looking paths lead east and south.

<<20>>
```

</details>

### Step 419: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5366]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of contentedness and relief seeping through You,
as if great burdens have been lifted from Your shoulders. From here, friendly-
looking paths lead east and south.

<<20>>
```

</details>

### Step 420: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5366:
East  - Too dark to tell (room 5367)
South - Too dark to tell (room 5369)

<<20>>
```

</details>

### Step 421: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The holy grove'
Area: 'Old Thalos'
Vnum: 5366  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of contentedness and relief seeping through You,
as if great burdens have been lifted from Your shoulders. From here, friendly-
looking paths lead east and south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5367.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.
Door: 2.  To: 5369.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.

<<20>>
```

</details>

### Step 422: `Harnessimp: goto 5367`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5367]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
feel unusually happy here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, west and south.
A doe munches on grass.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 423: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5367]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
feel unusually happy here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, west and south.
A doe munches on grass.
A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 424: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5367:
East  - Too dark to tell (room 5368)
South - Too dark to tell (room 5370)
West  - Too dark to tell (room 5366)

<<20>>
```

</details>

### Step 425: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The holy grove'
Area: 'Old Thalos'
Vnum: 5367  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing amidst the ancient oaks and poplars in the holy grove. You
feel unusually happy here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, west and south.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5368.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, towards a clearing faintly seen.
Door: 2.  To: 5370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, towards an open area barely
visible in the distance.
Door: 3.  To: 5366.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.

<<20>>
```

</details>

### Step 426: `Harnessimp: look citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He smiles at you, almost as if he knows you.  He is so friendly, you have no
choice but to reciprocate.
A citizen of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 427: `Harnessimp: stat mob citizen`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle citizen man
Vnum: 5302  Format: new  Race: human  Group: 0  Sex: male  Room: 5367
Count: 9  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 105/105  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 500  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a citizen of Thalos
Long  description: A citizen of Thalos is here, conversing with everyone.

<<20>>
```

</details>

### Step 428: `Harnessimp: look doe`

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

### Step 429: `Harnessimp: stat mob doe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle doe
Vnum: 5322  Format: new  Race: human  Group: 0  Sex: female  Room: 5367
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 63/63  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a doe
Long  description: A doe munches on grass.

<<20>>
```

</details>

### Step 430: `Harnessimp: goto 5368`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A clearing in the woods [Room 5368]
  You are standing in a clearing in the light woods. Somehow, this place
seems powerfully DIFFERENT from the rest of the forest, as if something is
severely strained in the fabric of reality here.
A druid is here in meditation.

<<20>>
```

</details>

### Step 431: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A clearing in the woods [Room 5368]
  You are standing in a clearing in the light woods. Somehow, this place
seems powerfully DIFFERENT from the rest of the forest, as if something is
severely strained in the fabric of reality here.
A druid is here in meditation.

<<20>>
```

</details>

### Step 432: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5368:
North - Too dark to tell (room 5375)
South - Too dark to tell (room 5371)
West  - Too dark to tell (room 5367)

<<20>>
```

</details>

### Step 433: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A clearing in the woods'
Area: 'Old Thalos'
Vnum: 5368  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are standing in a clearing in the light woods. Somehow, this place
seems powerfully DIFFERENT from the rest of the forest, as if something is
severely strained in the fabric of reality here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5375.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A small, narrow path winds north, and is quickly lost in the bushes. It
looks quite a wilderness there!
Door: 2.  To: 5371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a path winding its way south through the tall poplars, disappearing
out of sight some 100 yds. away.
Door: 3.  To: 5367.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a friendly-looking path leading west through the tall trees.

<<20>>
```

</details>

### Step 434: `Harnessimp: look druid`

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

### Step 435: `Harnessimp: stat mob druid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle druid
Vnum: 5327  Format: new  Race: human  Group: 0  Sex: male  Room: 5368
Count: 2  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 16(16)  Dex: 12(12)  Con: 13(13)
Hp: 132/132  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 70
Hit: 0  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc stay_area wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: a druid
Long  description: A druid is here in meditation.
Mobile has special procedure spec_cast_cleric.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 10.

<<20>>
```

</details>

### Step 436: `Harnessimp: goto 5369`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5369]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
feel calm and relaxed here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, north and south. To
the west, through the trees, You can see the road to Midgaard's construction
site.

<<20>>
```

</details>

### Step 437: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5369]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
feel calm and relaxed here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, north and south. To
the west, through the trees, You can see the road to Midgaard's construction
site.

<<20>>
```

</details>

### Step 438: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5369:
North - Too dark to tell (room 5366)
East  - Too dark to tell (room 5370)
South - Too dark to tell (room 5372)
West  - The Cross Roads (room 5362)

<<20>>
```

</details>

### Step 439: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'The holy grove'
Area: 'Old Thalos'
Vnum: 5369  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are standing amidst the ancient oaks and poplars in the holy grove. You
feel calm and relaxed here, as if great burdens have been lifted from Your
shoulders. From here, pleasant-looking paths lead east, north and south. To
the west, through the trees, You can see the road to Midgaard's construction
site.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5366.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.
Door: 1.  To: 5370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, towards a clearing faintly seen.
Door: 2.  To: 5372.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, into the grove.
Door: 3.  To: 5362.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Through the trees, you can see the Midgaard road. Far to the west, You can
barely glimpse the construction of the city itself.

<<20>>
```

</details>

### Step 440: `Harnessimp: look stag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 441: `Harnessimp: stat mob stag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle stag deer
Vnum: 5324  Format: new  Race: human  Group: 0  Sex: male  Room: 5362
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 106/106  Mana: 123/123  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a stag
Long  description: A large deer stag protects his territory.

<<20>>
```

</details>

### Step 442: `Harnessimp: goto 5370`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The sacred glade [Room 5370]
  You are standing in the middle of the sacred glades, where the citizens of
Thalos come to celebrate the spring, where farmers give thanks for bountiful
harvest in the fall, and where lovers stroll in summer. You feel seasons of
remembered happiness and joy taking Your sorrows and worries away from You,
leaving You calm and invigorate, ready for the world. Paths lead into the
holy grove to the east, north and west, while to the south a wide, sunny field
slopes down to a sparkling lake.
A deer stares back at you.

<<20>>
```

</details>

### Step 443: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The sacred glade [Room 5370]
  You are standing in the middle of the sacred glades, where the citizens of
Thalos come to celebrate the spring, where farmers give thanks for bountiful
harvest in the fall, and where lovers stroll in summer. You feel seasons of
remembered happiness and joy taking Your sorrows and worries away from You,
leaving You calm and invigorate, ready for the world. Paths lead into the
holy grove to the east, north and west, while to the south a wide, sunny field
slopes down to a sparkling lake.
A deer stares back at you.

<<20>>
```

</details>

### Step 444: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5370:
North - Too dark to tell (room 5367)
East  - Too dark to tell (room 5371)
South - Too dark to tell (room 5373)
West  - Too dark to tell (room 5369)

<<20>>
```

</details>

### Step 445: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'The sacred glade'
Area: 'Old Thalos'
Vnum: 5370  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the middle of the sacred glades, where the citizens of
Thalos come to celebrate the spring, where farmers give thanks for bountiful
harvest in the fall, and where lovers stroll in summer. You feel seasons of
remembered happiness and joy taking Your sorrows and worries away from You,
leaving You calm and invigorate, ready for the world. Paths lead into the
holy grove to the east, north and west, while to the south a wide, sunny field
slopes down to a sparkling lake.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5367.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way north, disappearing through the tall trees.
Door: 1.  To: 5371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.
Door: 2.  To: 5373.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south, a wide, sunny field stretch out, sloping down towards a brightly
glittering lake.
Door: 3.  To: 5369.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way west between stately poplars and oaks.

<<20>>
```

</details>

### Step 446: `Harnessimp: look deer`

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

### Step 447: `Harnessimp: stat mob deer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle deer
Vnum: 5323  Format: new  Race: human  Group: 0  Sex: male  Room: 5370
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 76/76  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a deer
Long  description: A deer stares back at you.

<<20>>
```

</details>

### Step 448: `Harnessimp: goto 5371`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5371]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of joy and calm seeping through You, as if great
burdens have been lifted from Your shoulders. To the south, You glimpse an open
area through the trees, while paths lead away north and west.
A druidess peers at you.
A druid is here in meditation.

<<20>>
```

</details>

### Step 449: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5371]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of joy and calm seeping through You, as if great
burdens have been lifted from Your shoulders. To the south, You glimpse an open
area through the trees, while paths lead away north and west.
A druidess peers at you.
A druid is here in meditation.

<<20>>
```

</details>

### Step 450: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5371:
North - Too dark to tell (room 5368)
South - Too dark to tell (room 5374)
West  - Too dark to tell (room 5370)

<<20>>
```

</details>

### Step 451: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The holy grove'
Area: 'Old Thalos'
Vnum: 5371  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of joy and calm seeping through You, as if great
burdens have been lifted from Your shoulders. To the south, You glimpse an open
area through the trees, while paths lead away north and west.
Extra description keywords: 'foundation'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5368.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.
Door: 2.  To: 5374.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the south, just beyond the trees, you can see a wide green lawn, and past
the lawn, a softly shimmering, rainbow-colored dome covering the foundation
for a structure.
Door: 3.  To: 5370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path wind its way through the tall trees, disappearing out of sight.

<<20>>
```

</details>

### Step 452: `Harnessimp: look druid`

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

### Step 453: `Harnessimp: stat mob druid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle druidess
Vnum: 5328  Format: new  Race: human  Group: 0  Sex: female  Room: 5371
Count: 2  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 16(16)  Dex: 12(12)  Con: 13(13)
Hp: 133/133  Mana: 154/154  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 70
Hit: 0  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc stay_area wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: a druidess
Long  description: A druidess peers at you.
Mobile has special procedure spec_cast_cleric.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 10.

<<20>>
```

</details>

### Step 454: `Harnessimp: goto 5372`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5372]
  You are standing amidst the tall, majestic trees in the southern end of the
holy grove. Paths lead north and east. To the east, You can see a wide, open
field, sloping gently down towards a bright, glittering lake. Somehow, here
you feel an inexplicable happiness, as if the world's troubles no longer
really matter to you.
A small snake slithers between the grass.
A druidess peers at you.

<<20>>
```

</details>

### Step 455: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5372]
  You are standing amidst the tall, majestic trees in the southern end of the
holy grove. Paths lead north and east. To the east, You can see a wide, open
field, sloping gently down towards a bright, glittering lake. Somehow, here
you feel an inexplicable happiness, as if the world's troubles no longer
really matter to you.
A small snake slithers between the grass.
A druidess peers at you.

<<20>>
```

</details>

### Step 456: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5372:
North - Too dark to tell (room 5369)
East  - Too dark to tell (room 5373)

<<20>>
```

</details>

### Step 457: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'The holy grove'
Area: 'Old Thalos'
Vnum: 5372  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing amidst the tall, majestic trees in the southern end of the
holy grove. Paths lead north and east. To the east, You can see a wide, open
field, sloping gently down towards a bright, glittering lake. Somehow, here
you feel an inexplicable happiness, as if the world's troubles no longer
really matter to you.
Extra description keywords: 'foundation construction'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5369.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leading north is soon lost out of sight amongst the ancient oaks and
poplars.
Door: 1.  To: 5373.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the east, the path leads out into a wide, sunny summer's field, sloping
south towards a beautiful lake. Past the field You can see the construction
of a large foundation for a structure shimmering gently in all the rainbow's
colours.

<<20>>
```

</details>

### Step 458: `Harnessimp: look druidess`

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

### Step 459: `Harnessimp: stat mob druidess`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle druidess
Vnum: 5328  Format: new  Race: human  Group: 0  Sex: female  Room: 5372
Count: 2  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 16(16)  Dex: 12(12)  Con: 13(13)
Hp: 133/133  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 70
Hit: 0  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc stay_area wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: a druidess
Long  description: A druidess peers at you.
Mobile has special procedure spec_cast_cleric.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 10.

<<20>>
```

</details>

### Step 460: `Harnessimp: look snake`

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

### Step 461: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle snake
Vnum: 5326  Format: new  Race: snake  Group: 0  Sex: none  Room: 5372
Count: 2  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 49/49  Mana: 105/105  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: a harmless snake
Long  description: A small snake slithers between the grass.

<<20>>
```

</details>

### Step 462: `Harnessimp: goto 5373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The sunny field [Room 5373]
  You are standing in the middle of a wide, summery, sunlit field. There is a
fragrance of spring in the air, a sound of summer and a feeling of eternal
Saturday afternoon. To the south is a clear, sparkling lake, and to the north
and west is the holy grove. In the wood's edge, to the east, is construction,
shimmering softly through the colors of the rainbow. You feel as if You
could spend the rest of your life here, lying on your back and looking at the
patterns of the clouds as they gently drift across the sky.
A small bunny pokes from bush to bush.

<<20>>
```

</details>

### Step 463: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The sunny field [Room 5373]
  You are standing in the middle of a wide, summery, sunlit field. There is a
fragrance of spring in the air, a sound of summer and a feeling of eternal
Saturday afternoon. To the south is a clear, sparkling lake, and to the north
and west is the holy grove. In the wood's edge, to the east, is construction,
shimmering softly through the colors of the rainbow. You feel as if You
could spend the rest of your life here, lying on your back and looking at the
patterns of the clouds as they gently drift across the sky.
A small bunny pokes from bush to bush.

<<20>>
```

</details>

### Step 464: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5373:
North - Too dark to tell (room 5370)
West  - Too dark to tell (room 5372)

<<20>>
```

</details>

### Step 465: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The sunny field'
Area: 'Old Thalos'
Vnum: 5373  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in the middle of a wide, summery, sunlit field. There is a
fragrance of spring in the air, a sound of summer and a feeling of eternal
Saturday afternoon. To the south is a clear, sparkling lake, and to the north
and west is the holy grove. In the wood's edge, to the east, is construction,
shimmering softly through the colors of the rainbow. You feel as if You
could spend the rest of your life here, lying on your back and looking at the
patterns of the clouds as they gently drift across the sky.
Extra description keywords: 'dome construction structure east e'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5370.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a path leading north towards the sacred glade.
Door: 3.  To: 5372.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a small path leading into the woods to the west.

<<20>>
```

</details>

### Step 466: `Harnessimp: look bunny`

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

### Step 467: `Harnessimp: stat mob bunny`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle bunny rabbit
Vnum: 5325  Format: new  Race: human  Group: 0  Sex: none  Room: 5373
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 25/25  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: a small bunny
Long  description: A small bunny pokes from bush to bush.

<<20>>
```

</details>

### Step 468: `Harnessimp: goto 5374`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The croquet lawn [Room 5374]
  You are standing on a immaculately manicured green lawn, the kind you only
get after 200 years of meticulous work. There is a winding stone path leading
from the wood's edge to the north, to the softly shimmering, rainbow-colored
dome covering construction to the south. This place enjoys a perpetual cool,
sunny summers after-noon.

<<20>>
```

</details>

### Step 469: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The croquet lawn [Room 5374]
  You are standing on a immaculately manicured green lawn, the kind you only
get after 200 years of meticulous work. There is a winding stone path leading
from the wood's edge to the north, to the softly shimmering, rainbow-colored
dome covering construction to the south. This place enjoys a perpetual cool,
sunny summers after-noon.

<<20>>
```

</details>

### Step 470: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5374:
North - Too dark to tell (room 5371)

<<20>>
```

</details>

### Step 471: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The croquet lawn'
Area: 'Old Thalos'
Vnum: 5374  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are standing on a immaculately manicured green lawn, the kind you only
get after 200 years of meticulous work. There is a winding stone path leading
from the wood's edge to the north, to the softly shimmering, rainbow-colored
dome covering construction to the south. This place enjoys a perpetual cool,
sunny summers after-noon.
Extra description keywords: 'dome construction south s'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5371.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the north, the winding stone path leads into the holy grove.

<<20>>
```

</details>

### Step 472: `Harnessimp: look druidess`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 473: `Harnessimp: stat mob druidess`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle druidess
Vnum: 5328  Format: new  Race: human  Group: 0  Sex: female  Room: 5372
Count: 2  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 16(16)  Dex: 12(12)  Con: 13(13)
Hp: 133/133  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 1000  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 70
Hit: 0  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc stay_area wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: a druidess
Long  description: A druidess peers at you.
Mobile has special procedure spec_cast_cleric.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 10.

<<20>>
```

</details>

### Step 474: `Harnessimp: goto 5375`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Void [Room 5375]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.

<<20>>
```

</details>

### Step 475: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Void [Room 5375]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.

<<20>>
```

</details>

### Step 476: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5375:
North - Too dark to tell (room 5368)
East  - Too dark to tell (room 5376)
South - Too dark to tell (room 5378)
Up    - Too dark to tell (room 5378)
Down  - Too dark to tell (room 5376)

<<20>>
```

</details>

### Step 477: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'The Void'
Area: 'Old Thalos'
Vnum: 5375  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5368.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a fuzzy portal of some sort and a little green.
Door: 1.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 2.  To: 5378.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 4.  To: 5378.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 5.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.

<<20>>
```

</details>

### Step 478: `Harnessimp: goto 5376`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Void [Room 5376]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.

<<20>>
```

</details>

### Step 479: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Void [Room 5376]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.

<<20>>
```

</details>

### Step 480: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5376:
North - Too dark to tell (room 5377)
East  - The Void (room 5376)
South - Too dark to tell (room 5377)
West  - Too dark to tell (room 5375)
Up    - Too dark to tell (room 5375)
Down  - The Void (room 5376)

<<20>>
```

</details>

### Step 481: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'The Void'
Area: 'Old Thalos'
Vnum: 5376  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 1.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 2.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 3.  To: 5375.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 4.  To: 5375.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 5.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.

<<20>>
```

</details>

### Step 482: `Harnessimp: goto 5377`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Void [Room 5377]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.

<<20>>
```

</details>

### Step 483: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Void [Room 5377]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.

<<20>>
```

</details>

### Step 484: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5377:
North - Too dark to tell (room 5378)
East  - Too dark to tell (room 5376)
South - The Void (room 5377)
West  - Too dark to tell (room 5376)
Up    - The Void (room 5377)
Down  - Too dark to tell (room 5378)

<<20>>
```

</details>

### Step 485: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (26 lines).

<details><summary>output</summary>

```text
Name: 'The Void'
Area: 'Old Thalos'
Vnum: 5377  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5378.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 1.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 2.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 3.  To: 5376.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 4.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 5.  To: 5378.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.

<<20>>
```

</details>

### Step 486: `Harnessimp: goto 5378`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Void [Room 5378]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.

<<20>>
```

</details>

### Step 487: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Void [Room 5378]
  You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.

<<20>>
```

</details>

### Step 488: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5378:
North - Too dark to tell (room 5375)
East  - Too dark to tell (room 5377)
South - Too dark to tell (room 5375)
Up    - Too dark to tell (room 8903)
Down  - Too dark to tell (room 5377)

<<20>>
```

</details>

### Step 489: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: 'The Void'
Area: 'Old Thalos'
Vnum: 5378  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in the middle of something you cannot explain.  You see
stars yet you cannot see what you are standing on.  You are not standing
on any sort of physical 'ground' as you can see yet you are not floating
either.  Occasionally, the starry 'sky' fades into a fuzzy, yet bright,
rainbow then back to its normal state.  In the middle of this room is
a ladder standing vertical.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5375.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 1.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 2.  To: 5375.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.
Door: 4.  To: 8903.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a fuzzy portal of some sort and a little green.
Door: 5.  To: 5377.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see stars.

<<20>>
```

</details>

### Step 490: `Harnessimp: goto 5379`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Temple Of Midgaard [Room 5379]
  You are in the southern end of the temple hall in the Temple of Midgaard.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing Gods, Giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   You notice that this building is quite new.  A small plaque is on this wall.

<<20>>
```

</details>

### Step 491: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Temple Of Midgaard [Room 5379]
  You are in the southern end of the temple hall in the Temple of Midgaard.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing Gods, Giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   You notice that this building is quite new.  A small plaque is on this wall.

<<20>>
```

</details>

### Step 492: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5379:
North - By the Temple Altar (room 5386)
South - The Temple Square (room 5380)

<<20>>
```

</details>

### Step 493: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Of Midgaard'
Area: 'Old Thalos'
Vnum: 5379  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 1036.
Description:
You are in the southern end of the temple hall in the Temple of Midgaard.
The temple has been constructed from giant marble blocks, eternal in
appearance, and most of the walls are covered by ancient wall paintings
picturing Gods, Giants and peasants.
   Large steps lead down through the grand temple gate, descending the huge
mound upon which the temple is built and ends on the temple square below.
   You notice that this building is quite new.  A small plaque is on this wall.
Extra description keywords: 'plaque'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5386.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: At the northern end of the temple hall is a statue and a huge altar.
Door: 2.  To: 5380.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the temple square.

<<20>>
```

</details>

### Step 494: `Harnessimp: goto 5380`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Temple Square [Room 5380]
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The ground is just dirt but there are plans to make the road
cobble stone.  Just south of here you see a blooming market square, the
center of Midgaard.
A cityguard stands here.
A janitor is walking around, cleaning up.

<<20>>
```

</details>

### Step 495: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Temple Square [Room 5380]
  You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The ground is just dirt but there are plans to make the road
cobble stone.  Just south of here you see a blooming market square, the
center of Midgaard.
A cityguard stands here.
A janitor is walking around, cleaning up.

<<20>>
```

</details>

### Step 496: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5380:
North - The Temple Of Midgaard (room 5379)
South - Market Square (room 5381)

<<20>>
```

</details>

### Step 497: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Temple Square'
Area: 'Old Thalos'
Vnum: 5380  Sector: 1  Light: 2  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the temple square.  Huge marble steps lead up to the
temple gate.  The ground is just dirt but there are plans to make the road
cobble stone.  Just south of here you see a blooming market square, the
center of Midgaard.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5379.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the temple.
Door: 2.  To: 5381.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the Market Square.

<<20>>
```

</details>

### Step 498: `Harnessimp: look janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The janitor is in excellent condition.

<<20>>
```

</details>

### Step 499: `Harnessimp: stat mob janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle janitor
Vnum: 5332  Format: new  Race: human  Group: 0  Sex: male  Room: 5380
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 14/14  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 900  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the janitor
Long  description: A janitor is walking around, cleaning up.
Mobile has special procedure spec_janitor.

<<20>>
```

</details>

### Step 500: `Harnessimp: goto 5381`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Market Square [Room 5381]
  You are standing on the market square, the Square of Midgaard.  It seems
that a large, peculiar looking statue is being built here in the middle of
the square.  Roads lead to the north and east, north to the temple square,
east is the main street.

<<20>>
```

</details>

### Step 501: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Market Square [Room 5381]
  You are standing on the market square, the Square of Midgaard.  It seems
that a large, peculiar looking statue is being built here in the middle of
the square.  Roads lead to the north and east, north to the temple square,
east is the main street.

<<20>>
```

</details>

### Step 502: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5381:
North - The Temple Square (room 5380)
East  - The Main Street (room 5382)

<<20>>
```

</details>

### Step 503: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Market Square'
Area: 'Old Thalos'
Vnum: 5381  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing on the market square, the Square of Midgaard.  It seems
that a large, peculiar looking statue is being built here in the middle of
the square.  Roads lead to the north and east, north to the temple square,
east is the main street.
Extra description keywords: 'statue'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5380.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the temple square.
Door: 1.  To: 5382.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the main street.

<<20>>
```

</details>

### Step 504: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 505: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9424
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 506: `Harnessimp: goto 5382`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Main Street [Room 5382]
  You are on Main Street crossing through this booming town.  The main
street continues east.  To the west you see and hear a small market place.
Beastly Fido is here.

<<20>>
```

</details>

### Step 507: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Main Street [Room 5382]
  You are on Main Street crossing through this booming town.  The main
street continues east.  To the west you see and hear a small market place.
Beastly Fido is here.

<<20>>
```

</details>

### Step 508: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5382:
East  - The Main Street (room 5383)
West  - Market Square (room 5381)

<<20>>
```

</details>

### Step 509: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Main Street'
Area: 'Old Thalos'
Vnum: 5382  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on Main Street crossing through this booming town.  The main
street continues east.  To the west you see and hear a small market place.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5383.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see Main Street.
Door: 3.  To: 5381.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the market square.

<<20>>
```

</details>

### Step 510: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fido is a small dog that has a foul smell and pieces of rotted meat hanging
around his teeth.
The beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 511: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido dog
Vnum: 5333  Format: new  Race: fido  Group: 0  Sex: male  Room: 5382
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 9/9  Mana: 99/99  Move: 100/100  Practices: 0
Lv: 0  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d2  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: the beastly fido
Long  description: Beastly Fido is here.
Mobile has special procedure spec_fido.

<<20>>
```

</details>

### Step 512: `Harnessimp: goto 5383`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Main Street [Room 5383]
  The main street, to the east you leave town and to the west the street
leads to the market square.

<<20>>
```

</details>

### Step 513: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Main Street [Room 5383]
  The main street, to the east you leave town and to the west the street
leads to the market square.

<<20>>
```

</details>

### Step 514: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5383:
East  - Inside the East Gate of Midgaard (room 5384)
West  - The Main Street (room 5382)

<<20>>
```

</details>

### Step 515: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Main Street'
Area: 'Old Thalos'
Vnum: 5383  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The main street, to the east you leave town and to the west the street
leads to the market square.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5384.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the city gate.
Door: 3.  To: 5382.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the main street leading to the market square.

<<20>>
```

</details>

### Step 516: `Harnessimp: goto 5384`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the East Gate of Midgaard [Room 5384]
  You are by two small newly built towers that have been built into the
city wall and connected with a footbridge across the heavy wooden gate.
Main Street leads west from here.
A cityguard is here, guarding the gate.

<<20>>
```

</details>

### Step 517: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the East Gate of Midgaard [Room 5384]
  You are by two small newly built towers that have been built into the
city wall and connected with a footbridge across the heavy wooden gate.
Main Street leads west from here.
A cityguard is here, guarding the gate.

<<20>>
```

</details>

### Step 518: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5384:
East  - Outside the East Gate of Midgaard (room 5385)
West  - The Main Street (room 5383)

<<20>>
```

</details>

### Step 519: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Inside the East Gate of Midgaard'
Area: 'Old Thalos'
Vnum: 5384  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are by two small newly built towers that have been built into the
city wall and connected with a footbridge across the heavy wooden gate.
Main Street leads west from here.
Extra description keywords: 'bridge footbridge gate tower towers wall'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5385.  Key: 3133.  Exit flags: 1.
Keyword: 'gate'.  Description: You see the city gate.
Door: 3.  To: 5383.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see Main Street.
<<20>>
```

</details>

### Step 520: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The cityguard is in excellent condition.

The cityguard is using:
<worn on finger>    a city guard signet ring
<worn as shield>    a standard issue shield
<wielded>           a standard issue sword

<<20>>
```

</details>

### Step 521: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard
Vnum: 5334  Format: new  Race: human  Group: 0  Sex: male  Room: 5384
Count: 1  Killed: 0
Str: 17(17)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 16(16)
Hp: 248/248  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 1000  Gold: 0  Silver: 13  Exp: 0
Armor: pierce: -28  bash: -28  slash: -28  magic: 64
Hit: 3  Dam: 7  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 9
Act: npc sentinel stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm kick parry rescue assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the cityguard
Long  description: A cityguard is here, guarding the gate.
Mobile has special procedure spec_guard.

<<20>>
```

</details>

### Step 522: `Harnessimp: goto 5385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the East Gate of Midgaard [Room 5385]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  To the east the
plains stretch out in the distance.

<<20>>
```

</details>

### Step 523: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Outside the East Gate of Midgaard [Room 5385]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  To the east the
plains stretch out in the distance.

<<20>>
```

</details>

### Step 524: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5385:
East  - City Entrance (room 5364)
West  - Inside the East Gate of Midgaard (room 5384)

<<20>>
```

</details>

### Step 525: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Outside the East Gate of Midgaard'
Area: 'Old Thalos'
Vnum: 5385  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  To the east the
plains stretch out in the distance.
Extra description keywords: 'bridge footbridge gate tower towers wall'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5364.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the plains.Door: 3.  To: 5384.  Key: 3133.  Exit flags: 1.
Keyword: 'gate'.  Description: You see the city gate.

<<20>>
```

</details>

### Step 526: `Harnessimp: goto 5386`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
By the Temple Altar [Room 5386]
  You are by the temple altar in the northern end of the Temple of Midgaard.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.

<<20>>
```

</details>

### Step 527: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
By the Temple Altar [Room 5386]
  You are by the temple altar in the northern end of the Temple of Midgaard.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.

<<20>>
```

</details>

### Step 528: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5386:
South - The Temple Of Midgaard (room 5379)

<<20>>
```

</details>

### Step 529: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'By the Temple Altar'
Area: 'Old Thalos'
Vnum: 5386  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 1032.
Description:
You are by the temple altar in the northern end of the Temple of Midgaard.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
Extra description keywords: 'altar statue odin king god'.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5379.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the southern end of the temple.

<<20>>
```

</details>

### Step 530: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3875, port 3875.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 531: `Harnessimp: rngseed 9033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 532: `Harnessimp: goto 9400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to the Mob Factory [Room 9400]
  You find that you have entered a strange factory. This factory doesn't
make cars or computers or something - it makes mobs! The sound of
machinery can be heard in the background; the grinding gears drive you
crazy! To the north you see the storage area, to the south the
foreman's office, to the east the entrance hallway, and to the west the
familiar paving of wall road.

<<20>>
```

</details>

### Step 533: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to the Mob Factory [Room 9400]
  You find that you have entered a strange factory. This factory doesn't
make cars or computers or something - it makes mobs! The sound of
machinery can be heard in the background; the grinding gears drive you
crazy! To the north you see the storage area, to the south the
foreman's office, to the east the entrance hallway, and to the west the
familiar paving of wall road.

<<20>>
```

</details>

### Step 534: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9400:
North - Mob Factory Storage Area (room 9401)
East  - Entrance Hallway to Mob Factory (room 9407)
South - Foreman's Office (room 9403)
West  - Wall Road (room 3047)

<<20>>
```

</details>

### Step 535: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Mob Factory'
Area: 'Mob Factory'
Vnum: 9400  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You find that you have entered a strange factory. This factory doesn't
make cars or computers or something - it makes mobs! The sound of
machinery can be heard in the background; the grinding gears drive you
crazy! To the north you see the storage area, to the south the
foreman's office, to the east the entrance hallway, and to the west the
familiar paving of wall road.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9401.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9407.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9403.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 3047.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 536: `Harnessimp: goto 9401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9401]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution x". Exits
are more of storage to the east and north, and entrance to the mob
factory to the south.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 537: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9401]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution x". Exits
are more of storage to the east and north, and entrance to the mob
factory to the south.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 538: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9401:
North - Mob Factory Storage Area (room 9402)
East  - Mob Factory Storage Area (room 9406)
South - Entrance to the Mob Factory (room 9400)

<<20>>
```

</details>

### Step 539: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Storage Area'
Area: 'Mob Factory'
Vnum: 9401  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution x". Exits
are more of storage to the east and north, and entrance to the mob
factory to the south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9402.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9406.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9400.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 540: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 541: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9401
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 57/57  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 542: `Harnessimp: goto 9402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9402]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the east and south.
The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 543: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9402]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the east and south.
The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 544: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9402:
East  - Mob Factory Storage Area (room 9405)
South - Mob Factory Storage Area (room 9401)

<<20>>
```

</details>

### Step 545: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Storage Area'
Area: 'Mob Factory'
Vnum: 9402  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the east and south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9405.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9401.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 546: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a mutant beastly fido, glaring at you with green eyes!  You wonder if
this factory meets ASPCA guidlines....
The mutant beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 547: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido mutant dog
Vnum: 9401  Format: new  Race: fido  Group: 0  Sex: male  Room: 9402
Count: 5  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 85/85  Mana: 110/110  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mutant beastly fido
Long  description: The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 548: `Harnessimp: goto 9403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foreman's Office [Room 9403]
  This is the office of the mob factory foreman. The room is sparsely
furnished with a metal desk, a couple of chairs, a shelf with helmets
of various sizes and a Sports Illustrated Swimsuit calendar on the west
wall. Exits lead north to the mob factory entrance and south to the
foreman's bathroom.
(White Aura) Foreman Floyd is here, making plans for the factory's future.

<<20>>
```

</details>

### Step 549: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foreman's Office [Room 9403]
  This is the office of the mob factory foreman. The room is sparsely
furnished with a metal desk, a couple of chairs, a shelf with helmets
of various sizes and a Sports Illustrated Swimsuit calendar on the west
wall. Exits lead north to the mob factory entrance and south to the
foreman's bathroom.
(White Aura) Foreman Floyd is here, making plans for the factory's future.

<<20>>
```

</details>

### Step 550: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9403:
North - Entrance to the Mob Factory (room 9400)
South - Foreman's Bathroom (room 9404)

<<20>>
```

</details>

### Step 551: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Foreman's Office'
Area: 'Mob Factory'
Vnum: 9403  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the office of the mob factory foreman. The room is sparsely
furnished with a metal desk, a couple of chairs, a shelf with helmets
of various sizes and a Sports Illustrated Swimsuit calendar on the west
wall. Exits lead north to the mob factory entrance and south to the
foreman's bathroom.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9400.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9404.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 552: `Harnessimp: look foreman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see Foreman Floyd of the Mob factory -- a sterling example of what comes
of dedicated Mudding!  Rewarded for his years of dedication as a monster
slayer, Floyd now creates the beasts for other adventurers to fight.
Foreman Floyd is in excellent condition.

<<20>>
```

</details>

### Step 553: `Harnessimp: stat mob foreman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle foreman floyd
Vnum: 9402  Format: new  Race: human  Group: 0  Sex: male  Room: 9403
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 160/160  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 2  Gold: 0  Silver: 51  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: Foreman Floyd
Long  description: Foreman Floyd is here, making plans for the factory's future.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 12.

<<20>>
```

</details>

### Step 554: `Harnessimp: goto 9404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foreman's Bathroom [Room 9404]
  This is the place where the foreman makes frequent visits. The smell
here is very strong and reminds you of bovine excrement! There is a
shower to the back, and a urinal to the left. On the floor you can
see stains of a very suspicious nature. The only exit leads north to
the foreman's office.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 555: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foreman's Bathroom [Room 9404]
  This is the place where the foreman makes frequent visits. The smell
here is very strong and reminds you of bovine excrement! There is a
shower to the back, and a urinal to the left. On the floor you can
see stains of a very suspicious nature. The only exit leads north to
the foreman's office.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 556: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9404:
North - Foreman's Office (room 9403)

<<20>>
```

</details>

### Step 557: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Foreman's Bathroom'
Area: 'Mob Factory'
Vnum: 9404  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the place where the foreman makes frequent visits. The smell
here is very strong and reminds you of bovine excrement! There is a
shower to the back, and a urinal to the left. On the floor you can
see stains of a very suspicious nature. The only exit leads north to
the foreman's office.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9403.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 558: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 559: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9404
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 59/59  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 560: `Harnessimp: goto 9405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9405]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and south, and an inspection room to
the east.

<<20>>
```

</details>

### Step 561: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9405]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and south, and an inspection room to
the east.

<<20>>
```

</details>

### Step 562: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9405:
East  - Mob Factory Inspection Room (room 9410)
South - Mob Factory Storage Area (room 9406)
West  - Mob Factory Storage Area (room 9402)

<<20>>
```

</details>

### Step 563: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Storage Area'
Area: 'Mob Factory'
Vnum: 9405  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and south, and an inspection room to
the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9410.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9406.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9402.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 564: `Harnessimp: goto 9406`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9406]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and north, an inspection room to the
east and the entrance hallway to the south.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 565: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Storage Area [Room 9406]
  This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and north, an inspection room to the
east and the entrance hallway to the south.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 566: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9406:
North - Mob Factory Storage Area (room 9405)
East  - Mob Factory Inspection Room (room 9411)
South - Entrance Hallway to Mob Factory (room 9407)
West  - Mob Factory Storage Area (room 9401)

<<20>>
```

</details>

### Step 567: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Storage Area'
Area: 'Mob Factory'
Vnum: 9406  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is where the raw materials from which mobs are manufactured are
stored. You see sacks of sawdust, cans of pink paint, a large box
containing wigs and a bottle mysteriously labelled "solution X". Exits
are more of storage to the west and north, an inspection room to the
east and the entrance hallway to the south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9405.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9411.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9407.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9401.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 568: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 569: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9406
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 119/119  Mana: 130/130  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 570: `Harnessimp: goto 9407`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance Hallway to Mob Factory [Room 9407]
  You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the storage area, east
to the entrance hallway, south to the cafeteria and west to the mob
factory entrance.

<<20>>
```

</details>

### Step 571: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance Hallway to Mob Factory [Room 9407]
  You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the storage area, east
to the entrance hallway, south to the cafeteria and west to the mob
factory entrance.

<<20>>
```

</details>

### Step 572: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9407:
North - Mob Factory Storage Area (room 9406)
East  - Entrance Hallway to Mob Factory (room 9412)
South - Mob Factory Cafeteria (room 9408)
West  - Entrance to the Mob Factory (room 9400)

<<20>>
```

</details>

### Step 573: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Entrance Hallway to Mob Factory'
Area: 'Mob Factory'
Vnum: 9407  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the storage area, east
to the entrance hallway, south to the cafeteria and west to the mob
factory entrance.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9406.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9412.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9408.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9400.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 574: `Harnessimp: goto 9408`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Mob Factory Cafeteria [Room 9408]
  You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. Exits are north to the entrance hallway and
south to the mob factory cafeteria.
The mutant beastly fido is here, his eyes glowing green!
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 575: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Mob Factory Cafeteria [Room 9408]
  You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. Exits are north to the entrance hallway and
south to the mob factory cafeteria.
The mutant beastly fido is here, his eyes glowing green!
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 576: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9408:
North - Entrance Hallway to Mob Factory (room 9407)
South - Mob Factory Cafeteria (room 9409)

<<20>>
```

</details>

### Step 577: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Cafeteria'
Area: 'Mob Factory'
Vnum: 9408  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. Exits are north to the entrance hallway and
south to the mob factory cafeteria.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9407.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9409.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 578: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 579: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9408
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 49/49  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 580: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a mutant beastly fido, glaring at you with green eyes!  You wonder if
this factory meets ASPCA guidlines....
The mutant beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 581: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido mutant dog
Vnum: 9401  Format: new  Race: fido  Group: 0  Sex: male  Room: 9408
Count: 5  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 78/78  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mutant beastly fido
Long  description: The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 582: `Harnessimp: goto 9409`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Mob Factory Cafeteria [Room 9409]
  You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. The only exit is north to the mob factory
cafeteria.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 583: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Mob Factory Cafeteria [Room 9409]
  You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. The only exit is north to the mob factory
cafeteria.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 584: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9409:
North - Mob Factory Cafeteria (room 9408)

<<20>>
```

</details>

### Step 585: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Cafeteria'
Area: 'Mob Factory'
Vnum: 9409  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You find that you have entered the cafeteria of the mob factory. There
are many workers eating at the numerous tables placed around the room.
The food doesn't look too appetising, but the factory workers don't
seem to care. There are many places where food and drink have been
spilled on the ground. The only exit is north to the mob factory
cafeteria.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9408.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 586: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 587: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9409
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 50/50  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 588: `Harnessimp: goto 9410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Mob Factory Inspection Room [Room 9410]
  You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
The Cityguard head floats around aimlessly.
The Revolving drunk is here, spinning in place.
A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 589: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Mob Factory Inspection Room [Room 9410]
  You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
The Cityguard head floats around aimlessly.
The Revolving drunk is here, spinning in place.
A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 590: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9410:
East  - Primary Assembly Line (room 9415)
South - Mob Factory Inspection Room (room 9411)
West  - Mob Factory Storage Area (room 9405)

<<20>>
```

</details>

### Step 591: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Inspection Room'
Area: 'Mob Factory'
Vnum: 9410  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9415.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9411.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9405.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 592: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
If Floyd walks in, you can bet there'll be trouble.  Guess she shouldn't have
worked the late shift!
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 593: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9407  Format: new  Race: human  Group: 0  Sex: female  Room: 9410
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 39/39  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 150  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 594: `Harnessimp: look revolving`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see and smell a drunk who looks much like other drunks...but he is spinning
in place!  Someone should tell him that he is a REVOLTING drunk.
The revolving drunk is in excellent condition.

<<20>>
```

</details>

### Step 595: `Harnessimp: stat mob revolving`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle revolving drunk
Vnum: 9404  Format: new  Race: human  Group: 0  Sex: male  Room: 9410
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 24/24  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: 1  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The revolving drunk
Long  description: The Revolving drunk is here, spinning in place.

<<20>>
```

</details>

### Step 596: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 597: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9410
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 598: `Harnessimp: goto 9411`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Mob Factory Inspection Room [Room 9411]
  You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
The mutant beastly fido is here, his eyes glowing green!
A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 599: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Mob Factory Inspection Room [Room 9411]
  You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
The mutant beastly fido is here, his eyes glowing green!
A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 600: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9411:
North - Mob Factory Inspection Room (room 9410)
East  - Primary Assembly Line (room 9416)
South - Entrance Hallway to Mob Factory (room 9412)
West  - Mob Factory Storage Area (room 9406)

<<20>>
```

</details>

### Step 601: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Inspection Room'
Area: 'Mob Factory'
Vnum: 9411  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You have entered the mob factory inspections room. This is where the
mobs manufactured on the assembly lines are inspected for defects. A
whole team of inspectors from the Midgaard Inspections Bureau is
standing around, trying to look busy. Exits are south to the mob
factory inspection room, east to the primary assembly line and west to
the storage area.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9410.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9416.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9412.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9406.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 602: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
If Floyd walks in, you can bet there'll be trouble.  Guess she shouldn't have
worked the late shift!
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 603: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9407  Format: new  Race: human  Group: 0  Sex: female  Room: 9411
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 42/42  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 150  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 604: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a mutant beastly fido, glaring at you with green eyes!  You wonder if
this factory meets ASPCA guidlines....
The mutant beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 605: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido mutant dog
Vnum: 9401  Format: new  Race: fido  Group: 0  Sex: male  Room: 9411
Count: 5  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 82/82  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mutant beastly fido
Long  description: The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 606: `Harnessimp: goto 9412`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance Hallway to Mob Factory [Room 9412]
  You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the inspection room,
east to the primary assembly line, south to the reject room and west
to the entrance hallway.

<<20>>
```

</details>

### Step 607: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance Hallway to Mob Factory [Room 9412]
  You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the inspection room,
east to the primary assembly line, south to the reject room and west
to the entrance hallway.

<<20>>
```

</details>

### Step 608: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9412:
North - Mob Factory Inspection Room (room 9411)
East  - Primary Assembly Line (room 9417)
South - Mob Factory Reject Room (room 9413)
West  - Entrance Hallway to Mob Factory (room 9407)

<<20>>
```

</details>

### Step 609: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Entrance Hallway to Mob Factory'
Area: 'Mob Factory'
Vnum: 9412  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in the entrance hallway of the mob factory. The sound
of machinery gets louder now, and you can hear people shouting in the
distance. Every once in a while you get creepy feeling that a pair of
eyes is observing you...... Exits are north to the inspection room,
east to the primary assembly line, south to the reject room and west
to the entrance hallway.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9411.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9417.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9413.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9407.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 610: `Harnessimp: goto 9413`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Reject Room [Room 9413]
  This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. Exits are south to the reject room and north to
the entrance hallway.
The Revolving drunk is here, spinning in place.

<<20>>
```

</details>

### Step 611: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mob Factory Reject Room [Room 9413]
  This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. Exits are south to the reject room and north to
the entrance hallway.
The Revolving drunk is here, spinning in place.

<<20>>
```

</details>

### Step 612: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9413:
North - Entrance Hallway to Mob Factory (room 9412)
South - Mob Factory Reject Room (room 9414)

<<20>>
```

</details>

### Step 613: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Reject Room'
Area: 'Mob Factory'
Vnum: 9413  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. Exits are south to the reject room and north to
the entrance hallway.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9412.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9414.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 614: `Harnessimp: look revolving`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see and smell a drunk who looks much like other drunks...but he is spinning
in place!  Someone should tell him that he is a REVOLTING drunk.
The revolving drunk is in excellent condition.

<<20>>
```

</details>

### Step 615: `Harnessimp: stat mob revolving`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle revolving drunk
Vnum: 9404  Format: new  Race: human  Group: 0  Sex: male  Room: 9413
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 30/30  Mana: 101/101  Move: 100/100  Practices: 0
Lv: 2  Class: mobile  Align: 1  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 80  bash: 80  slash: 80  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The revolving drunk
Long  description: The Revolving drunk is here, spinning in place.

<<20>>
```

</details>

### Step 616: `Harnessimp: goto 9414`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Reject Room [Room 9414]
  This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. The only exit is north to the reject room.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 617: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Mob Factory Reject Room [Room 9414]
  This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. The only exit is north to the reject room.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 618: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9414:
North - Mob Factory Reject Room (room 9413)

<<20>>
```

</details>

### Step 619: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Mob Factory Reject Room'
Area: 'Mob Factory'
Vnum: 9414  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the factory reject room. All the mobs that are manufactured
incorrectly or have some defect are placed here before subsequent
destruction. You shudder at the many deformed and grotesque shapes
present before you. The only exit is north to the reject room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9413.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 620: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 621: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9414
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 115/115  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 622: `Harnessimp: goto 9415`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9415]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, south to the primary assembly
line and west to the inspection room.
A Mob Factory worker is standing here, looking bored.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 623: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9415]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, south to the primary assembly
line and west to the inspection room.
A Mob Factory worker is standing here, looking bored.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 624: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9415:
East  - Secondary Assembly Line (room 9420)
South - Primary Assembly Line (room 9416)
West  - Mob Factory Inspection Room (room 9410)

<<20>>
```

</details>

### Step 625: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Primary Assembly Line'
Area: 'Mob Factory'
Vnum: 9415  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, south to the primary assembly
line and west to the inspection room.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9420.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9416.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9410.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 626: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 627: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9415
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 54/54  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 628: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 629: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9415
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 44/44  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 630: `Harnessimp: goto 9416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9416]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the inspection room.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 631: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9416]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the inspection room.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 632: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9416:
North - Primary Assembly Line (room 9415)
East  - Secondary Assembly Line (room 9421)
South - Primary Assembly Line (room 9417)
West  - Mob Factory Inspection Room (room 9411)

<<20>>
```

</details>

### Step 633: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Primary Assembly Line'
Area: 'Mob Factory'
Vnum: 9416  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the inspection room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9415.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9421.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9417.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9411.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 634: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 635: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9416
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 38/38  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 636: `Harnessimp: goto 9417`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9417]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the entrance hallway.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 637: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9417]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the entrance hallway.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 638: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9417:
North - Primary Assembly Line (room 9416)
East  - Secondary Assembly Line (room 9422)
South - Primary Assembly Line (room 9418)
West  - Entrance Hallway to Mob Factory (room 9412)

<<20>>
```

</details>

### Step 639: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Primary Assembly Line'
Area: 'Mob Factory'
Vnum: 9417  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line and west to the entrance hallway.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9416.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9422.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9418.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9412.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 640: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 641: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9417
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 42/42  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 642: `Harnessimp: goto 9418`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9418]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line.
The mutant beastly fido is here, his eyes glowing green!
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 643: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9418]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line.
The mutant beastly fido is here, his eyes glowing green!
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 644: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9418:
North - Primary Assembly Line (room 9417)
East  - Secondary Assembly Line (room 9423)
South - Primary Assembly Line (room 9419)

<<20>>
```

</details>

### Step 645: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Primary Assembly Line'
Area: 'Mob Factory'
Vnum: 9418  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line, north and south to the primary
assembly line.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9417.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9423.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9419.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 646: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 647: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9418
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 41/41  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 648: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a mutant beastly fido, glaring at you with green eyes!  You wonder if
this factory meets ASPCA guidlines....
The mutant beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 649: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido mutant dog
Vnum: 9401  Format: new  Race: fido  Group: 0  Sex: male  Room: 9418
Count: 5  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 81/81  Mana: 114/114  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mutant beastly fido
Long  description: The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 650: `Harnessimp: goto 9419`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9419]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line and north to the primary
assembly line.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 651: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Primary Assembly Line [Room 9419]
  This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line and north to the primary
assembly line.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 652: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9419:
North - Primary Assembly Line (room 9418)
East  - Secondary Assembly Line (room 9424)

<<20>>
```

</details>

### Step 653: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Primary Assembly Line'
Area: 'Mob Factory'
Vnum: 9419  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the primary assembly line of the mob factory. Here, all the
mobs seen roaming around the city of Midgaard are manufactured from
raw materials. There is a big conveyor belt present which makes a lot
of noise! It seems that the workers are making drunks today. Exits are
east to the secondary assembly line and north to the primary
assembly line.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9418.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9424.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 654: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 655: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9419
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 40/40  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 2  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 656: `Harnessimp: goto 9420`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9420]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are south to the secondary assembly
line and west to the primary assembly line.
A Mob Factory worker is here, asleep in a chair.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 657: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9420]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are south to the secondary assembly
line and west to the primary assembly line.
A Mob Factory worker is here, asleep in a chair.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 658: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9420:
South - Secondary Assembly Line (room 9421)
West  - Primary Assembly Line (room 9415)

<<20>>
```

</details>

### Step 659: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Secondary Assembly Line'
Area: 'Mob Factory'
Vnum: 9420  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are south to the secondary assembly
line and west to the primary assembly line.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 9421.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9415.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 660: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
If Floyd walks in, you can bet there'll be trouble.  Guess she shouldn't have
worked the late shift!
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 661: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9407  Format: new  Race: human  Group: 0  Sex: female  Room: 9420
Count: 3  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 38/38  Mana: 105/105  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 150  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is here, asleep in a chair.

<<20>>
```

</details>

### Step 662: `Harnessimp: goto 9421`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9421]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 663: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9421]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 664: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9421:
North - Secondary Assembly Line (room 9420)
South - Secondary Assembly Line (room 9422)
West  - Primary Assembly Line (room 9416)

<<20>>
```

</details>

### Step 665: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Secondary Assembly Line'
Area: 'Mob Factory'
Vnum: 9421  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9420.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9422.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9416.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 666: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 667: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9421
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 48/48  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 668: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 669: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9421
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 113/113  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 670: `Harnessimp: goto 9422`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9422]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 671: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9422]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 672: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9422:
North - Secondary Assembly Line (room 9421)
South - Secondary Assembly Line (room 9423)
West  - Primary Assembly Line (room 9417)

<<20>>
```

</details>

### Step 673: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Secondary Assembly Line'
Area: 'Mob Factory'
Vnum: 9422  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9421.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9423.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9417.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 674: `Harnessimp: look fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a mutant beastly fido, glaring at you with green eyes!  You wonder if
this factory meets ASPCA guidlines....
The mutant beastly fido is in excellent condition.

<<20>>
```

</details>

### Step 675: `Harnessimp: stat mob fido`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle fido mutant dog
Vnum: 9401  Format: new  Race: fido  Group: 0  Sex: male  Room: 9422
Count: 5  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 75/75  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Vulnerable: magic
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mutant beastly fido
Long  description: The mutant beastly fido is here, his eyes glowing green!

<<20>>
```

</details>

### Step 676: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 677: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9422
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 121/121  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 678: `Harnessimp: goto 9423`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9423]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 679: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9423]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
The Cityguard head floats around aimlessly.
A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 680: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9423:
North - Secondary Assembly Line (room 9422)
South - Secondary Assembly Line (room 9424)
West  - Primary Assembly Line (room 9418)

<<20>>
```

</details>

### Step 681: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Secondary Assembly Line'
Area: 'Mob Factory'
Vnum: 9423  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north and south to the secondary
assembly line and west to the primary assembly line.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9422.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9424.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9418.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 682: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 683: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9423
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 39/39  Mana: 104/104  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 684: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 685: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9423
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 115/115  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 686: `Harnessimp: goto 9424`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9424]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north to the secondary
assembly line and west to the primary assembly line.
A pool of toxic slime lies on  the floor.
A Mob Factory worker is standing here, looking bored.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 687: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Secondary Assembly Line [Room 9424]
  This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north to the secondary
assembly line and west to the primary assembly line.
A pool of toxic slime lies on  the floor.
A Mob Factory worker is standing here, looking bored.
The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 688: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9424:
North - Secondary Assembly Line (room 9423)
West  - Primary Assembly Line (room 9419)

<<20>>
```

</details>

### Step 689: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Secondary Assembly Line'
Area: 'Mob Factory'
Vnum: 9424  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the secondary asembly line of the mob factory. You are
surprised to see cityguard heads come floating on the conveyor belt!
The very sight is sickening, but the workers seem to be quite
cheerful about their work. Exits are north to the secondary
assembly line and west to the primary assembly line.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9423.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9419.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 690: `Harnessimp: look cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a Cityguard head floating around without a care in the world.
Obviously, this one got past quality control!  Careful, those teeth look
sharp...
The Cityguard head is in excellent condition.

<<20>>
```

</details>

### Step 691: `Harnessimp: stat mob cityguard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle cityguard guard head
Vnum: 9403  Format: new  Race: unique  Group: 0  Sex: none  Room: 9424
Count: 7  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient mammal
Parts: head brains ears eyes
Affected by flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: The Cityguard head
Long  description: The Cityguard head floats around aimlessly.

<<20>>
```

</details>

### Step 692: `Harnessimp: look worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The worker wears a bright orange pair of overalls, with the words "Mob
Factory" written in a bright purple starburst.  Fashion plate, he's not.
The factory worker is in excellent condition.

<<20>>
```

</details>

### Step 693: `Harnessimp: stat mob worker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worker
Vnum: 9406  Format: new  Race: human  Group: 0  Sex: male  Room: 9424
Count: 8  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 41/41  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The factory worker
Long  description: A Mob Factory worker is standing here, looking bored.

<<20>>
```

</details>

### Step 694: `Harnessimp: look toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yick.  Looks like someone had digestion problems!  Either that, or the
hydraulic fluid is leaking again.
The toxic slime is in excellent condition.

<<20>>
```

</details>

### Step 695: `Harnessimp: stat mob toxic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle toxic slime
Vnum: 9405  Format: new  Race: human  Group: 0  Sex: none  Room: 9424
Count: 7  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 56/56  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The toxic slime
Long  description: A pool of toxic slime lies on  the floor.

<<20>>
```

</details>

### Step 696: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1459, port 1459.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 697: `Harnessimp: rngseed 9034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 698: `Harnessimp: goto 3900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
West trail around Midgaard [Room 3900]
  You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 699: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
West trail around Midgaard [Room 3900]
  You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 700: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3900:
North - Too dark to tell (room 3901)
South - Outside the West Gate of Midgaard (room 3052)

<<20>>
```

</details>

### Step 701: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'West trail around Midgaard'
Area: 'Moria'
Vnum: 3900  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 3901.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail winds north closely to the wall.
Door: 2.  To: 3052.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads to outside the west gate of Midgaard.

<<20>>
```

</details>

### Step 702: `Harnessimp: goto 3901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
West trail around Midgaard [Room 3901]
  You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 703: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
West trail around Midgaard [Room 3901]
  You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 704: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3901:
North - Too dark to tell (room 3902)
South - Too dark to tell (room 3900)

<<20>>
```

</details>

### Step 705: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'West trail around Midgaard'
Area: 'Moria'
Vnum: 3901  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a dusty trail following the outside wall of Midgaard.
To the east the wall towers over you and to the west you see the
forest of Haon-Dor. The trail leads north and south along the wall.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 3902.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the north you notice the path makes a turn, following the City wall.
Door: 2.  To: 3900.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail continues towards the south.

<<20>>
```

</details>

### Step 706: `Harnessimp: goto 3902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Northwest corner of dusty trail. [Room 3902]
  You are standing outside the northwestern corner of the city wall.
The trail leads east following the north wall and south towards the gate.

<<20>>
```

</details>

### Step 707: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Northwest corner of dusty trail. [Room 3902]
  You are standing outside the northwestern corner of the city wall.
The trail leads east following the north wall and south towards the gate.

<<20>>
```

</details>

### Step 708: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3902:
East  - Too dark to tell (room 3903)
South - Too dark to tell (room 3901)

<<20>>
```

</details>

### Step 709: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Northwest corner of dusty trail.'
Area: 'Moria'
Vnum: 3902  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing outside the northwestern corner of the city wall.
The trail leads east following the north wall and south towards the gate.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 3903.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail winds close up to the north wall of Midgaard.
Door: 2.  To: 3901.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads south towards the gate.

<<20>>
```

</details>

### Step 710: `Harnessimp: goto 3903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dusty trail along north wall. [Room 3903]
  You are walking on the trail following the outside of Midgaard's
northern wall.

<<20>>
```

</details>

### Step 711: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dusty trail along north wall. [Room 3903]
  You are walking on the trail following the outside of Midgaard's
northern wall.

<<20>>
```

</details>

### Step 712: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3903:
East  - Too dark to tell (room 3904)
West  - Too dark to tell (room 3902)

<<20>>
```

</details>

### Step 713: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Dusty trail along north wall.'
Area: 'Moria'
Vnum: 3903  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on the trail following the outside of Midgaard's
northern wall.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 3904.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail is winding along the north wall of Midgaard.
Door: 3.  To: 3902.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail turns left around the corner of the wall, behind it Haon-Dor.

<<20>>
```

</details>

### Step 714: `Harnessimp: goto 3904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The long dusty trail following the north wall. [Room 3904]
  You are just outside the northern gate of Midgaard.  You can continue along
the trail to the east or west, head onwards to the plains of the north, or
enter Midgaard to the south.  You can just barely make out the buildings of
Midgaard from here, the Temple of Mota looks impressive even from this
distance.

<<20>>
```

</details>

### Step 715: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The long dusty trail following the north wall. [Room 3904]
  You are just outside the northern gate of Midgaard.  You can continue along
the trail to the east or west, head onwards to the plains of the north, or
enter Midgaard to the south.  You can just barely make out the buildings of
Midgaard from here, the Temple of Mota looks impressive even from this
distance.

<<20>>
```

</details>

### Step 716: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3904:
North - Too dark to tell (room 300)
East  - Too dark to tell (room 3905)
South - Too dark to tell (room 3268)
West  - Too dark to tell (room 3903)

<<20>>
```

</details>

### Step 717: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The long dusty trail following the north wall.'
Area: 'Moria'
Vnum: 3904  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are just outside the northern gate of Midgaard.  You can continue along
the trail to the east or west, head onwards to the plains of the north, or
enter Midgaard to the south.  You can just barely make out the buildings of
Midgaard from here, the Temple of Mota looks impressive even from this
distance.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 300.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A small path extends into the plains.
Door: 1.  To: 3905.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail is winding along the north wall of Midgaard.
Door: 2.  To: 3268.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the south gate of Midgaard.
Door: 3.  To: 3903.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail is winding along the north wall of Midgaard.

<<20>>
```

</details>

### Step 718: `Harnessimp: goto 3905`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dusty trail along north wall. [Room 3905]
  You are walking on the trail following the outside of Midgaard's
northern wall.

<<20>>
```

</details>

### Step 719: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dusty trail along north wall. [Room 3905]
  You are walking on the trail following the outside of Midgaard's
northern wall.

<<20>>
```

</details>

### Step 720: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3905:
East  - Too dark to tell (room 3906)
West  - Too dark to tell (room 3904)

<<20>>
```

</details>

### Step 721: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Dusty trail along north wall.'
Area: 'Moria'
Vnum: 3905  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are walking on the trail following the outside of Midgaard's
northern wall.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 3906.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail turns right around the corner of the wall.
You notice some mountains in the distance.
Door: 3.  To: 3904.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail is winding along the north wall of Midgaard.

<<20>>
```

</details>

### Step 722: `Harnessimp: goto 3906`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Northeast corner of dusty trail. [Room 3906]
  You are standing outside the northeastern corner of the city wall.
The trail leads west following the north wall and south towards the gate.

<<20>>
```

</details>

### Step 723: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Northeast corner of dusty trail. [Room 3906]
  You are standing outside the northeastern corner of the city wall.
The trail leads west following the north wall and south towards the gate.

<<20>>
```

</details>

### Step 724: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3906:
South - Too dark to tell (room 3907)
West  - Too dark to tell (room 3905)

<<20>>
```

</details>

### Step 725: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Northeast corner of dusty trail.'
Area: 'Moria'
Vnum: 3906  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing outside the northeastern corner of the city wall.
The trail leads west following the north wall and south towards the gate.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 3907.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads south towards the gate.
Door: 3.  To: 3905.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail winds close up to the north wall of Midgaard.

<<20>>
```

</details>

### Step 726: `Harnessimp: goto 3907`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East trail around Midgaard [Room 3907]
  You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 727: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East trail around Midgaard [Room 3907]
  You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 728: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3907:
North - Too dark to tell (room 3906)
South - Too dark to tell (room 3908)

<<20>>
```

</details>

### Step 729: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'East trail around Midgaard'
Area: 'Moria'
Vnum: 3907  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 3906.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the north you notice the path makes a turn, following the City wall.
Door: 2.  To: 3908.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail continues towards the south.

<<20>>
```

</details>

### Step 730: `Harnessimp: goto 3908`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East trail around Midgaard [Room 3908]
  You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 731: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
East trail around Midgaard [Room 3908]
  You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.

<<20>>
```

</details>

### Step 732: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 3908:
North - Too dark to tell (room 3907)
South - Outside the East Gate of Midgaard (room 3053)

<<20>>
```

</details>

### Step 733: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'East trail around Midgaard'
Area: 'Moria'
Vnum: 3908  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a dusty trail following the outside wall of Midgaard.
To the west the wall towers over you and far to the east you see
some mountains. The trail leads north and south along the wall.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 3907.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail winds north closely to the wall.
Door: 2.  To: 3053.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dusty trail leads to outside the east gate of Midgaard.

<<20>>
```

</details>

### Step 734: `Harnessimp: goto 4000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The hills [Room 4000]
  You are on a small bewildered path winding its way between the hills in
lack of better things to do. To the south you have a splendid view over the
flat, vast, desolate plains. To the north the hills grow steadily darker and
foreboding. This is the cause of no sunset, it is rather the power of evil
penetrating these quiet hills. Glancing around you notice only a single bird.
The mountains of the dwarven kingdom rise up to your east, you can barely
make out the queen's mines from here.

<<20>>
```

</details>

### Step 735: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The hills [Room 4000]
  You are on a small bewildered path winding its way between the hills in
lack of better things to do. To the south you have a splendid view over the
flat, vast, desolate plains. To the north the hills grow steadily darker and
foreboding. This is the cause of no sunset, it is rather the power of evil
penetrating these quiet hills. Glancing around you notice only a single bird.
The mountains of the dwarven kingdom rise up to your east, you can barely
make out the queen's mines from here.

<<20>>
```

</details>

### Step 736: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4000:
North - Too dark to tell (room 4001)
East  - Too dark to tell (room 6562)
South - The Plains (room 3500)

<<20>>
```

</details>

### Step 737: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The hills'
Area: 'Moria'
Vnum: 4000  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are on a small bewildered path winding its way between the hills in
lack of better things to do. To the south you have a splendid view over the
flat, vast, desolate plains. To the north the hills grow steadily darker and
foreboding. This is the cause of no sunset, it is rather the power of evil
penetrating these quiet hills. Glancing around you notice only a single bird.
The mountains of the dwarven kingdom rise up to your east, you can barely
make out the queen's mines from here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6562.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the mountains of the dwarven kingdom.
Door: 2.  To: 3500.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 738: `Harnessimp: goto 4001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The hills [Room 4001]
  You are surrounded by dark and sinister hills. Although they seemed fairly
small from a distance you now get the feeling that they're closing in on you,
towering over you, overwhelming you ...  The small path seems to have second
thoughts about these hills because it starts winding unnecessarily, turning
several times around itself.  To the south the hills have a lighter hue of
dark. To the north however, the hills have become nightblack holes in the
distant mountains.

<<20>>
```

</details>

### Step 739: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The hills [Room 4001]
  You are surrounded by dark and sinister hills. Although they seemed fairly
small from a distance you now get the feeling that they're closing in on you,
towering over you, overwhelming you ...  The small path seems to have second
thoughts about these hills because it starts winding unnecessarily, turning
several times around itself.  To the south the hills have a lighter hue of
dark. To the north however, the hills have become nightblack holes in the
distant mountains.

<<20>>
```

</details>

### Step 740: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4001:
North - Too dark to tell (room 4002)
South - Too dark to tell (room 4000)

<<20>>
```

</details>

### Step 741: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The hills'
Area: 'Moria'
Vnum: 4001  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You are surrounded by dark and sinister hills. Although they seemed fairly
small from a distance you now get the feeling that they're closing in on you,
towering over you, overwhelming you ...  The small path seems to have second
thoughts about these hills because it starts winding unnecessarily, turning
several times around itself.  To the south the hills have a lighter hue of
dark. To the north however, the hills have become nightblack holes in the
distant mountains.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4000.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 742: `Harnessimp: goto 4002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
End of the path [Room 4002]
  At this point the path has had enough. With a terrified shudder it cowers
to the ground, only staying here because you're standing on it. with a slight
feeling of unease you look around noticing only a few bushes and a large sign
carved into the mountain.  You feel you can hear the cry of help from a
thousand silent voices all coming from an even darker hole in the mountain to
the north marking the entrance to a cave (or a grave :-).

<<20>>
```

</details>

### Step 743: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
End of the path [Room 4002]
  At this point the path has had enough. With a terrified shudder it cowers
to the ground, only staying here because you're standing on it. with a slight
feeling of unease you look around noticing only a few bushes and a large sign
carved into the mountain.  You feel you can hear the cry of help from a
thousand silent voices all coming from an even darker hole in the mountain to
the north marking the entrance to a cave (or a grave :-).

<<20>>
```

</details>

### Step 744: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4002:
North - Too dark to tell (room 4010)
South - Too dark to tell (room 4001)

<<20>>
```

</details>

### Step 745: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'End of the path'
Area: 'Moria'
Vnum: 4002  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
At this point the path has had enough. With a terrified shudder it cowers
to the ground, only staying here because you're standing on it. with a slight
feeling of unease you look around noticing only a few bushes and a large sign
carved into the mountain.  You feel you can hear the cry of help from a
thousand silent voices all coming from an even darker hole in the mountain to
the north marking the entrance to a cave (or a grave :-).
Extra description keywords: 'bushes sign'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 746: `Harnessimp: goto 4010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The cave [Room 4010]
  You are in a large cave. The ceiling is lost somewhere above the reach of
your light. The floor, however, is highly illuminated, your light flickering
over several tombstones. Only one is whole, the rest have been shattered by
some savage blow. The remaining tombstone looks disturbingly new...
A small breeze of fresh air enters from the south (probably lost too). Take a
good breath, it may be your last mouthful of air in a long, long time that
others haven't breathed before you.
To the north a small tunnel continues into the mountain.

<<20>>
```

</details>

### Step 747: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The cave [Room 4010]
  You are in a large cave. The ceiling is lost somewhere above the reach of
your light. The floor, however, is highly illuminated, your light flickering
over several tombstones. Only one is whole, the rest have been shattered by
some savage blow. The remaining tombstone looks disturbingly new...
A small breeze of fresh air enters from the south (probably lost too). Take a
good breath, it may be your last mouthful of air in a long, long time that
others haven't breathed before you.
To the north a small tunnel continues into the mountain.

<<20>>
```

</details>

### Step 748: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4010:
North - Too dark to tell (room 4011)
South - Too dark to tell (room 4002)

<<20>>
```

</details>

### Step 749: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4010  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a large cave. The ceiling is lost somewhere above the reach of
your light. The floor, however, is highly illuminated, your light flickering
over several tombstones. Only one is whole, the rest have been shattered by
some savage blow. The remaining tombstone looks disturbingly new...
A small breeze of fresh air enters from the south (probably lost too). Take a
good breath, it may be your last mouthful of air in a long, long time that
others haven't breathed before you.
To the north a small tunnel continues into the mountain.
Extra description keywords: 'tombstone'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 750: `Harnessimp: goto 4011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4011]
  You squeeze your way through a small, narrow tunnel. The sharp-edged rocks
protruding from the walls threaten to scratch and cut you.
To the south you sense a freshness in the air which is rather unusual in these
damp, stuffy tunnels. To the north the tunnel continues.

<<20>>
```

</details>

### Step 751: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4011]
  You squeeze your way through a small, narrow tunnel. The sharp-edged rocks
protruding from the walls threaten to scratch and cut you.
To the south you sense a freshness in the air which is rather unusual in these
damp, stuffy tunnels. To the north the tunnel continues.

<<20>>
```

</details>

### Step 752: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4011:
North - Too dark to tell (room 4014)
South - Too dark to tell (room 4010)

<<20>>
```

</details>

### Step 753: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4011  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You squeeze your way through a small, narrow tunnel. The sharp-edged rocks
protruding from the walls threaten to scratch and cut you.
To the south you sense a freshness in the air which is rather unusual in these
damp, stuffy tunnels. To the north the tunnel continues.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 754: `Harnessimp: goto 4012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4012]
  You are in a part of the tunnel that looks uncannily like the rest except
that it goes in a east-north direction. To the north the tunnel widens into
a cave.

<<20>>
```

</details>

### Step 755: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4012]
  You are in a part of the tunnel that looks uncannily like the rest except
that it goes in a east-north direction. To the north the tunnel widens into
a cave.

<<20>>
```

</details>

### Step 756: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4012:
North - Too dark to tell (room 4016)
East  - Too dark to tell (room 4013)

<<20>>
```

</details>

### Step 757: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4012  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a part of the tunnel that looks uncannily like the rest except
that it goes in a east-north direction. To the north the tunnel widens into
a cave.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 758: `Harnessimp: goto 4013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4013]
  This tunnel, leading east-west, seems seldom used.  A thick layer of dust
covers the floor, making the air stuffy and dry.
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 759: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4013]
  This tunnel, leading east-west, seems seldom used.  A thick layer of dust
covers the floor, making the air stuffy and dry.
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 760: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4013:
East  - Too dark to tell (room 4014)
West  - Too dark to tell (room 4012)

<<20>>
```

</details>

### Step 761: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4013  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This tunnel, leading east-west, seems seldom used.  A thick layer of dust
covers the floor, making the air stuffy and dry.
Characters: harnessimp kobold.
Objects:   .
Door: 1.  To: 4014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 762: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
It looks ugly enough to scare its own mother.
The kobold is in excellent condition.

The kobold is using:
<worn as shield>    a small wooden shield
<wielded>           a small sword

<<20>>
```

</details>

### Step 763: `Harnessimp: stat mob kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: kobold
Vnum: 4003  Format: new  Race: kobold  Group: 0  Sex: male  Room: 4013
Count: 3  Killed: 0
Str: 14(14)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 49/49  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: -100  Gold: 0  Silver: 26  Exp: 0
Armor: pierce: 66  bash: 67  slash: 68  magic: 99
Hit: 0  Dam: 2  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d4  Message:  claw
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: assist_race
Resist: poison
Vulnerable: magic
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes tail
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the kobold
Long  description: An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 764: `Harnessimp: goto 4014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4014]
  You are walking in a narrow tunnel. The walls are only roughly shaped,
sharp rocks protruding everywhere, even from the floor making you stumble in
the flickering light. To the south the tunnel narrows even more making it
almost impossible to pass. To the north it slowly widens into a cave. There
is a branch of the tunnel going west.

<<20>>
```

</details>

### Step 765: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4014]
  You are walking in a narrow tunnel. The walls are only roughly shaped,
sharp rocks protruding everywhere, even from the floor making you stumble in
the flickering light. To the south the tunnel narrows even more making it
almost impossible to pass. To the north it slowly widens into a cave. There
is a branch of the tunnel going west.

<<20>>
```

</details>

### Step 766: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4014:
North - Too dark to tell (room 4018)
East  - Too dark to tell (room 4015)
South - Too dark to tell (room 4011)
West  - Too dark to tell (room 4013)

<<20>>
```

</details>

### Step 767: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4014  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are walking in a narrow tunnel. The walls are only roughly shaped,
sharp rocks protruding everywhere, even from the floor making you stumble in
the flickering light. To the south the tunnel narrows even more making it
almost impossible to pass. To the north it slowly widens into a cave. There
is a branch of the tunnel going west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 768: `Harnessimp: goto 4015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4015]
  You are in a corner tunnel leading west and north.
This orc is frothing around the mouth.  Better stay away.
A small green garter snake slithers along the floor.

<<20>>
```

</details>

### Step 769: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4015]
  You are in a corner tunnel leading west and north.
This orc is frothing around the mouth.  Better stay away.
A small green garter snake slithers along the floor.

<<20>>
```

</details>

### Step 770: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4015:
North - Too dark to tell (room 4019)
West  - Too dark to tell (room 4014)

<<20>>
```

</details>

### Step 771: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4015  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a corner tunnel leading west and north.
Characters: harnessimp orc garter.
Objects:   .
Door: 0.  To: 4019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 772: `Harnessimp: look garter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks harmless enough.  Or is it?
The garter snake is in excellent condition.

<<20>>
```

</details>

### Step 773: `Harnessimp: stat mob garter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: garter snake
Vnum: 4001  Format: new  Race: snake  Group: 0  Sex: female  Room: 4015
Count: 2  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 12(12)
Hp: 89/89  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 30  slash: 50  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d10  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Resist: blunt poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the garter snake
Long  description: A small green garter snake slithers along the floor.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 774: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You notice a slight tinge of madness in his eyes.
The orc is in excellent condition.

The orc is using:
<wielded>           a flail

<<20>>
```

</details>

### Step 775: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4004  Format: new  Race: orc  Group: 0  Sex: male  Room: 4015
Count: 2  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 69/69  Mana: 200/200  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -400  Gold: 0  Silver: 61  Exp: 0
Armor: pierce: 71  bash: 71  slash: 71  magic: 101
Hit: 3  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk trip assist_race
Resist: magic disease
Vulnerable: light
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: This orc is frothing around the mouth.  Better stay away.

<<20>>
```

</details>

### Step 776: `Harnessimp: goto 4016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large cave [Room 4016]
  You are in a large cave, the cave continues east and west, to the south
you notice a small tunnel.

<<20>>
```

</details>

### Step 777: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large cave [Room 4016]
  You are in a large cave, the cave continues east and west, to the south
you notice a small tunnel.

<<20>>
```

</details>

### Step 778: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4016:
East  - Too dark to tell (room 4017)
South - Too dark to tell (room 4012)
West  - Too dark to tell (room 4023)

<<20>>
```

</details>

### Step 779: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4016  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a large cave, the cave continues east and west, to the south
you notice a small tunnel.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 780: `Harnessimp: goto 4017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large cave [Room 4017]
  You are in the east end of the large cave.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 781: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large cave [Room 4017]
  You are in the east end of the large cave.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 782: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4017:
West  - Too dark to tell (room 4016)

<<20>>
```

</details>

### Step 783: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4017  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the east end of the large cave.
Characters: harnessimp centipede.
Objects:   .
Door: 3.  To: 4016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 784: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks completely harmless but who knows for sure?
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 785: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4002  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4017
Count: 3  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 37/37  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 70  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 786: `Harnessimp: goto 4018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4018]
  You are in the south end of a cave, to the south you see a tunnel. You
notice a large pile of bones in the corner.

<<20>>
```

</details>

### Step 787: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4018]
  You are in the south end of a cave, to the south you see a tunnel. You
notice a large pile of bones in the corner.

<<20>>
```

</details>

### Step 788: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4018:
North - Too dark to tell (room 4025)
South - Too dark to tell (room 4014)

<<20>>
```

</details>

### Step 789: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4018  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the south end of a cave, to the south you see a tunnel. You
notice a large pile of bones in the corner.
Extra description keywords: 'pile bones'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 790: `Harnessimp: goto 4019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4019]
  You are in a north-south leading tunnel.

<<20>>
```

</details>

### Step 791: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4019]
  You are in a north-south leading tunnel.

<<20>>
```

</details>

### Step 792: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4019:
North - Too dark to tell (room 4026)
South - Too dark to tell (room 4015)

<<20>>
```

</details>

### Step 793: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4019  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 794: `Harnessimp: goto 4020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4020]
  You are by a hole in the floor, you can leave down, or north.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 795: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4020]
  You are by a hole in the floor, you can leave down, or north.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 796: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4020:
North - Too dark to tell (room 4027)
Down  - Too dark to tell (room 4064)

<<20>>
```

</details>

### Step 797: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The hole'
Area: 'Moria'
Vnum: 4020  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are by a hole in the floor, you can leave down, or north.
Characters: harnessimp centipede.
Objects:   .
Door: 0.  To: 4027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 4064.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 798: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks completely harmless but who knows for sure?
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 799: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4002  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4020
Count: 3  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 37/37  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 70  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 800: `Harnessimp: goto 4021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4021]
  A hole in the floor leads down here.
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 801: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4021]
  A hole in the floor leads down here.
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 802: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4021:
East  - Too dark to tell (room 4022)
Down  - Too dark to tell (room 4115)

<<20>>
```

</details>

### Step 803: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The hole'
Area: 'Moria'
Vnum: 4021  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
A hole in the floor leads down here.
Characters: harnessimp kobold.
Objects:   .
Door: 1.  To: 4022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 4115.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 804: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
It looks ugly enough to scare its own mother.
The kobold is in excellent condition.

The kobold is using:
<wielded>           a rusty dagger

<<20>>
```

</details>

### Step 805: `Harnessimp: stat mob kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: kobold
Vnum: 4003  Format: new  Race: kobold  Group: 0  Sex: male  Room: 4021
Count: 3  Killed: 0
Str: 14(14)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 48/48  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: -100  Gold: 0  Silver: 23  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: -1  Dam: 2  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d4  Message:  claw
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: assist_race
Resist: poison
Vulnerable: magic
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes tail
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the kobold
Long  description: An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 806: `Harnessimp: goto 4022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The damp tunnel [Room 4022]
  You are in a damp tunnel.  Your clothes feel wet.  The tunnel continues
to the north; to the west you see a hole in the floor; and to the east
there is a large cave.
This large orc is looking for someone small to pick on.

<<20>>
```

</details>

### Step 807: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The damp tunnel [Room 4022]
  You are in a damp tunnel.  Your clothes feel wet.  The tunnel continues
to the north; to the west you see a hole in the floor; and to the east
there is a large cave.
This large orc is looking for someone small to pick on.

<<20>>
```

</details>

### Step 808: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4022:
North - Too dark to tell (room 4023)
East  - Too dark to tell (room 4024)
West  - Too dark to tell (room 4021)

<<20>>
```

</details>

### Step 809: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The damp tunnel'
Area: 'Moria'
Vnum: 4022  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a damp tunnel.  Your clothes feel wet.  The tunnel continues
to the north; to the west you see a hole in the floor; and to the east
there is a large cave.
Characters: harnessimp orc.
Objects:   .
Door: 0.  To: 4023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 810: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The orc says, "Whatcha look'n at?"
The large orc is in excellent condition.

The large orc is using:
<worn on finger>    a yellow and green ring
<worn on hands>     a pair of chain mail gauntlets
<wielded>           a long sword

<<20>>
```

</details>

### Step 811: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4005  Format: new  Race: orc  Group: 0  Sex: male  Room: 4022
Count: 1  Killed: 0
Str: 15(13)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 99/99  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -500  Gold: 0  Silver: 150  Exp: 0
Armor: pierce: 35  bash: 46  slash: 45  magic: 80
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  punch
Fighting: (none)
Carry number: 3  Carry weight: 11
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large orc
Long  description: This large orc is looking for someone small to pick on.

<<20>>
```

</details>

### Step 812: `Harnessimp: goto 4023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large cave [Room 4023]
  You are in the western part of the large cave, to the south you see
a damp tunnel.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 813: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large cave [Room 4023]
  You are in the western part of the large cave, to the south you see
a damp tunnel.
A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 814: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4023:
East  - Too dark to tell (room 4016)
South - Too dark to tell (room 4022)

<<20>>
```

</details>

### Step 815: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4023  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the western part of the large cave, to the south you see
a damp tunnel.
Characters: harnessimp centipede.
Objects:   .
Door: 1.  To: 4016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 816: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks completely harmless but who knows for sure?
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 817: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4002  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4023
Count: 3  Killed: 0
Str: 9(9)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 10(10)
Hp: 36/36  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 70  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d6  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A small centipede here is looking for vegetation.

<<20>>
```

</details>

### Step 818: `Harnessimp: goto 4024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The damp tunnel [Room 4024]
  You are in a corner of a damp tunnel.  You can go west or south.

<<20>>
```

</details>

### Step 819: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The damp tunnel [Room 4024]
  You are in a corner of a damp tunnel.  You can go west or south.

<<20>>
```

</details>

### Step 820: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4024:
South - Too dark to tell (room 4059)
West  - Too dark to tell (room 4022)

<<20>>
```

</details>

### Step 821: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The damp tunnel'
Area: 'Moria'
Vnum: 4024  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a corner of a damp tunnel.  You can go west or south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4059.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 822: `Harnessimp: goto 4025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4025]
  You are in the north end of a cave.  To the east you see many tunnels.
A small green garter snake slithers along the floor.

<<20>>
```

</details>

### Step 823: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4025]
  You are in the north end of a cave.  To the east you see many tunnels.
A small green garter snake slithers along the floor.

<<20>>
```

</details>

### Step 824: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4025:
East  - Too dark to tell (room 4026)
South - Too dark to tell (room 4018)

<<20>>
```

</details>

### Step 825: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4025  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the north end of a cave.  To the east you see many tunnels.
Characters: harnessimp garter.
Objects:   .
Door: 1.  To: 4026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 826: `Harnessimp: look garter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks harmless enough.  Or is it?
The garter snake is in excellent condition.

<<20>>
```

</details>

### Step 827: `Harnessimp: stat mob garter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: garter snake
Vnum: 4001  Format: new  Race: snake  Group: 0  Sex: female  Room: 4025
Count: 2  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 12(12)
Hp: 93/93  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 20  bash: 30  slash: 50  magic: 80
Hit: 0  Dam: 1  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d10  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Resist: blunt poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the garter snake
Long  description: A small green garter snake slithers along the floor.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 828: `Harnessimp: goto 4026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The many tunnels [Room 4026]
  You are at the intersection of many tunnels.

<<20>>
```

</details>

### Step 829: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The many tunnels [Room 4026]
  You are at the intersection of many tunnels.

<<20>>
```

</details>

### Step 830: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4026:
North - Too dark to tell (room 4028)
East  - Too dark to tell (room 4027)
South - Too dark to tell (room 4019)
West  - Too dark to tell (room 4025)

<<20>>
```

</details>

### Step 831: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The many tunnels'
Area: 'Moria'
Vnum: 4026  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the intersection of many tunnels.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 832: `Harnessimp: goto 4027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4027]
  You are in a north-south leading tunnel, you also notice a tunnel to
the west. From the north you sense the fresh air!
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 833: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4027]
  You are in a north-south leading tunnel, you also notice a tunnel to
the west. From the north you sense the fresh air!
An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 834: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4027:
North - Too dark to tell (room 4029)
South - Too dark to tell (room 4020)
West  - Too dark to tell (room 4026)

<<20>>
```

</details>

### Step 835: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4027  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel, you also notice a tunnel to
the west. From the north you sense the fresh air!
Characters: harnessimp kobold.
Objects:   .
Door: 0.  To: 4029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 836: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
It looks ugly enough to scare its own mother.
The kobold is in excellent condition.

The kobold is using:
<wielded>           a small sword

<<20>>
```

</details>

### Step 837: `Harnessimp: stat mob kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: kobold
Vnum: 4003  Format: new  Race: kobold  Group: 0  Sex: male  Room: 4027
Count: 3  Killed: 0
Str: 14(14)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 49/49  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: -100  Gold: 0  Silver: 18  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 2  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d4  Message:  claw
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: assist_race
Resist: poison
Vulnerable: magic
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes tail
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the kobold
Long  description: An ugly kobold mumbles something under its breath.

<<20>>
```

</details>

### Step 838: `Harnessimp: goto 4028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smelly tunnel [Room 4028]
  You are in a north-south leading tunnel, you see a small light
to the north. You notice a strange smell from the north..
This orc is frothing around the mouth.  Better stay away.

<<20>>
```

</details>

### Step 839: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smelly tunnel [Room 4028]
  You are in a north-south leading tunnel, you see a small light
to the north. You notice a strange smell from the north..
This orc is frothing around the mouth.  Better stay away.

<<20>>
```

</details>

### Step 840: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4028:
North - Too dark to tell (room 4030)
South - Too dark to tell (room 4026)

<<20>>
```

</details>

### Step 841: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The smelly tunnel'
Area: 'Moria'
Vnum: 4028  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel, you see a small light
to the north. You notice a strange smell from the north..
Characters: harnessimp orc.
Objects:   .
Door: 0.  To: 4030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 842: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You notice a slight tinge of madness in his eyes.
The orc is in excellent condition.

The orc is using:
<wielded>           a bullwhip

<<20>>
```

</details>

### Step 843: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4004  Format: new  Race: orc  Group: 0  Sex: male  Room: 4028
Count: 2  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 72/72  Mana: 200/200  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -400  Gold: 0  Silver: 68  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 4  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk trip assist_race
Resist: magic disease
Vulnerable: light
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: This orc is frothing around the mouth.  Better stay away.

<<20>>
```

</details>

### Step 844: `Harnessimp: goto 4029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4029]
  You are in a cave that is filled with fresh air, you sense the
wind blowing from the north. To the south you see a small tunnel
continue into the mountain.

<<20>>
```

</details>

### Step 845: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4029]
  You are in a cave that is filled with fresh air, you sense the
wind blowing from the north. To the south you see a small tunnel
continue into the mountain.

<<20>>
```

</details>

### Step 846: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4029:
North - Too dark to tell (room 4031)
South - Too dark to tell (room 4027)

<<20>>
```

</details>

### Step 847: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4029  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are in a cave that is filled with fresh air, you sense the
wind blowing from the north. To the south you see a small tunnel
continue into the mountain.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 848: `Harnessimp: goto 4030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4030]
  You are in a light cave, through a hole large above you, you see
the sky. A small tunnel to the south is the only way out.
The huge python rears its head and hisses at you.

<<20>>
```

</details>

### Step 849: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4030]
  You are in a light cave, through a hole large above you, you see
the sky. A small tunnel to the south is the only way out.
The huge python rears its head and hisses at you.

<<20>>
```

</details>

### Step 850: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4030:
South - Too dark to tell (room 4028)

<<20>>
```

</details>

### Step 851: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The light cave'
Area: 'Moria'
Vnum: 4030  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a light cave, through a hole large above you, you see
the sky. A small tunnel to the south is the only way out.
Characters: harnessimp python.
Objects:   .
Door: 2.  To: 4028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 852: `Harnessimp: look python`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It sways back and forth contemplating whether or not to eat you.
The huge python is in excellent condition.

<<20>>
```

</details>

### Step 853: `Harnessimp: stat mob python`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: python snake
Vnum: 4000  Format: new  Race: snake  Group: 0  Sex: female  Room: 4030
Count: 1  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 167/167  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -20  bash: -10  slash: 20  magic: 50
Hit: 2  Dam: 3  Saves: 0  Size: large  Position: standing  Wimpy: 0
Damage: 3d4  Message:  bite
Fighting: (none)
Carry number: 2  Carry weight: 601
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast trip crush assist_race
Resist: piercing poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the huge python
Long  description: The huge python rears its head and hisses at you.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 854: `Harnessimp: goto 4031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The valley [Room 4031]
  You are in a small valley, surrounded by hills and a mountain to
the south. In the mountain there is a cave.

<<20>>
```

</details>

### Step 855: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The valley [Room 4031]
  You are in a small valley, surrounded by hills and a mountain to
the south. In the mountain there is a cave.

<<20>>
```

</details>

### Step 856: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4031:
North - Too dark to tell (room 4032)
South - Too dark to tell (room 4029)

<<20>>
```

</details>

### Step 857: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The valley'
Area: 'Moria'
Vnum: 4031  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a small valley, surrounded by hills and a mountain to
the south. In the mountain there is a cave.
Extra description keywords: 'cave'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 858: `Harnessimp: goto 4032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The foothills [Room 4032]
  You are on a winding path that leads through the foothills on the
other side of the mountain.  The path continues north.

<<20>>
```

</details>

### Step 859: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The foothills [Room 4032]
  You are on a winding path that leads through the foothills on the
other side of the mountain.  The path continues north.

<<20>>
```

</details>

### Step 860: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4032:
North - Too dark to tell (room 4033)
South - Too dark to tell (room 4031)

<<20>>
```

</details>

### Step 861: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The foothills'
Area: 'Moria'
Vnum: 4032  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a winding path that leads through the foothills on the
other side of the mountain.  The path continues north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 862: `Harnessimp: goto 4033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The intersection in the foothills [Room 4033]
  The small path you are following splits here.  The path continues
north and south or you can follow a trail east into the mountains.

<<20>>
```

</details>

### Step 863: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The intersection in the foothills [Room 4033]
  The small path you are following splits here.  The path continues
north and south or you can follow a trail east into the mountains.

<<20>>
```

</details>

### Step 864: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4033:
North - Too dark to tell (room 4034)
East  - Too dark to tell (room 4037)
South - Too dark to tell (room 4032)

<<20>>
```

</details>

### Step 865: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The intersection in the foothills'
Area: 'Moria'
Vnum: 4033  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The small path you are following splits here.  The path continues
north and south or you can follow a trail east into the mountains.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 866: `Harnessimp: goto 4034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The grassy area of the foothills [Room 4034]
  The grass here is unusually high.  You notice several areas where
someone or something large has crushed spots of the grass down.  Several very
large rocks litter this area.  You can go north, west or south.

<<20>>
```

</details>

### Step 867: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The grassy area of the foothills [Room 4034]
  The grass here is unusually high.  You notice several areas where
someone or something large has crushed spots of the grass down.  Several very
large rocks litter this area.  You can go north, west or south.

<<20>>
```

</details>

### Step 868: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4034:
North - Too dark to tell (room 4035)
South - Too dark to tell (room 4033)
West  - Too dark to tell (room 4042)

<<20>>
```

</details>

### Step 869: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The grassy area of the foothills'
Area: 'Moria'
Vnum: 4034  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The grass here is unusually high.  You notice several areas where
someone or something large has crushed spots of the grass down.  Several very
large rocks litter this area.  You can go north, west or south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4042.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 870: `Harnessimp: goto 4035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The foothills end [Room 4035]
  At this point you are leaving the foothills.  You see a plains area
to the north of here.  You can spot a small city in the distance from
here.

<<20>>
```

</details>

### Step 871: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The foothills end [Room 4035]
  At this point you are leaving the foothills.  You see a plains area
to the north of here.  You can spot a small city in the distance from
here.

<<20>>
```

</details>

### Step 872: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4035:
North - Too dark to tell (room 4036)
South - Too dark to tell (room 4034)

<<20>>
```

</details>

### Step 873: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The foothills end'
Area: 'Moria'
Vnum: 4035  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
At this point you are leaving the foothills.  You see a plains area
to the north of here.  You can spot a small city in the distance from
here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4036.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 874: `Harnessimp: goto 4036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The plains [Room 4036]
  The plains.  Exits are south.

<<20>>
```

</details>

### Step 875: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The plains [Room 4036]
  The plains.  Exits are south.

<<20>>
```

</details>

### Step 876: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4036:
South - Too dark to tell (room 4035)

<<20>>
```

</details>

### Step 877: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The plains'
Area: 'Moria'
Vnum: 4036  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The plains.  Exits are south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4035.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 878: `Harnessimp: goto 4037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The foothills path [Room 4037]
  Exits are east and west.

<<20>>
```

</details>

### Step 879: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The foothills path [Room 4037]
  Exits are east and west.

<<20>>
```

</details>

### Step 880: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4037:
East  - Too dark to tell (room 4038)
West  - Too dark to tell (room 4033)

<<20>>
```

</details>

### Step 881: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The foothills path'
Area: 'Moria'
Vnum: 4037  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4033.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 882: `Harnessimp: goto 4038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Base of the mountain [Room 4038]
  Exits are east and west.

<<20>>
```

</details>

### Step 883: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Base of the mountain [Room 4038]
  Exits are east and west.

<<20>>
```

</details>

### Step 884: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4038:
East  - Too dark to tell (room 4039)
West  - Too dark to tell (room 4037)

<<20>>
```

</details>

### Step 885: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Base of the mountain'
Area: 'Moria'
Vnum: 4038  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4037.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 886: `Harnessimp: goto 4039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A trail up the mountain [Room 4039]
  Exits are east and west.

<<20>>
```

</details>

### Step 887: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A trail up the mountain [Room 4039]
  Exits are east and west.

<<20>>
```

</details>

### Step 888: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4039:
East  - Too dark to tell (room 4040)
West  - Too dark to tell (room 4038)

<<20>>
```

</details>

### Step 889: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A trail up the mountain'
Area: 'Moria'
Vnum: 4039  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4040.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4038.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 890: `Harnessimp: goto 4040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mountain top. [Room 4040]
  Exits are north, east, and west.

<<20>>
```

</details>

### Step 891: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mountain top. [Room 4040]
  Exits are north, east, and west.

<<20>>
```

</details>

### Step 892: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4040:
North - Too dark to tell (room 4041)
East  - Mid-air (room 7114)
West  - Too dark to tell (room 4039)

<<20>>
```

</details>

### Step 893: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The mountain top.'
Area: 'Moria'
Vnum: 4040  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are north, east, and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4041.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 7114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It doesn't look safe this way.
Door: 3.  To: 4039.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 894: `Harnessimp: goto 4041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The lion's den [Room 4041]
  Exits are south.

<<20>>
```

</details>

### Step 895: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The lion's den [Room 4041]
  Exits are south.

<<20>>
```

</details>

### Step 896: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4041:
South - Too dark to tell (room 4040)

<<20>>
```

</details>

### Step 897: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The lion's den'
Area: 'Moria'
Vnum: 4041  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4040.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 898: `Harnessimp: goto 4042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The level foothills [Room 4042]
  Exits are east and west.
A mountain lion bears its teeth at the sight of more food.

<<20>>
```

</details>

### Step 899: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The level foothills [Room 4042]
  Exits are east and west.
A mountain lion bears its teeth at the sight of more food.

<<20>>
```

</details>

### Step 900: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4042:
East  - Too dark to tell (room 4034)
West  - Too dark to tell (room 4043)

<<20>>
```

</details>

### Step 901: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The level foothills'
Area: 'Moria'
Vnum: 4042  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east and west.
Characters: harnessimp lion.
Objects:   .
Door: 1.  To: 4034.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4043.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 902: `Harnessimp: look lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Huge claws and big teeth make quite a fearsome opponent for
the weary.  Are you next?
The mountain lion is in excellent condition.

<<20>>
```

</details>

### Step 903: `Harnessimp: stat mob lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: lion mountain
Vnum: 4057  Format: new  Race: cat  Group: 0  Sex: female  Room: 4042
Count: 1  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 132/132  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 30
Hit: 2  Dam: 2  Saves: 0  Size: large  Position: standing  Wimpy: 0
Damage: 2d6  Message:  claw
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge fast assist_race
Resist: blunt
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes tail claws fangs
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mountain lion
Long  description: A mountain lion bears its teeth at the sight of more food.

<<20>>
```

</details>

### Step 904: `Harnessimp: goto 4043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cave entrance [Room 4043]
  Exits are east and west.

<<20>>
```

</details>

### Step 905: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cave entrance [Room 4043]
  Exits are east and west.

<<20>>
```

</details>

### Step 906: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4043:
East  - Too dark to tell (room 4042)
West  - Too dark to tell (room 4044)

<<20>>
```

</details>

### Step 907: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The cave entrance'
Area: 'Moria'
Vnum: 4043  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4042.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4044.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 908: `Harnessimp: goto 4044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hill giant cave [Room 4044]
  Exits are east.
A hill giant is here tossing rocks around.  Marbles perhaps?

<<20>>
```

</details>

### Step 909: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hill giant cave [Room 4044]
  Exits are east.
A hill giant is here tossing rocks around.  Marbles perhaps?

<<20>>
```

</details>

### Step 910: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4044:
East  - Too dark to tell (room 4043)

<<20>>
```

</details>

### Step 911: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The hill giant cave'
Area: 'Moria'
Vnum: 4044  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Exits are east.
Characters: harnessimp giant.
Objects:   .
Door: 1.  To: 4043.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 912: `Harnessimp: look giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The hill giant looks like he's about 9 feet tall. By his actions you
come to the conclusion that he's not very intelligent.  A perfect
playmate for you.
The hill giant is in excellent condition.

The hill giant is using:
<worn about body>   some smelly furs
<wielded>           a huge club

<<20>>
```

</details>

### Step 913: `Harnessimp: stat mob giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: giant hill
Vnum: 4058  Format: new  Race: giant  Group: 0  Sex: male  Room: 4044
Count: 1  Killed: 0
Str: 19(19)  Int: 13(13)  Wis: 14(14)  Dex: 14(13)  Con: 17(17)
Hp: 193/193  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 13  Class: mobile  Align: 0  Gold: 2  Silver: 182  Exp: 0
Armor: pierce: -10  bash: -32  slash: -10  magic: 38
Hit: 3  Dam: 10  Saves: 0  Size: huge  Position: standing  Wimpy: 0
Damage: 2d6  Message:  smash
Fighting: (none)
Carry number: 2  Carry weight: 36
Act: npc stay_area warrior
Comm: no_shout no_tell no_channels
Offense: berserk crush assist_race
Resist: weapon fire cold
Vulnerable: lightning mental
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the hill giant
Long  description: A hill giant is here tossing rocks around.  Marbles perhaps?

<<20>>
```

</details>

### Step 914: `Harnessimp: goto 4050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4050]
  The tunnel turns here, continuing to the east and south.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 915: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4050]
  The tunnel turns here, continuing to the east and south.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 916: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4050:
East  - Too dark to tell (room 4051)
South - Too dark to tell (room 4053)

<<20>>
```

</details>

### Step 917: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4050  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel turns here, continuing to the east and south.
Characters: harnessimp warrior.
Objects:   .
Door: 1.  To: 4051.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4053.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 918: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He seems to know his way with weapons.  And he wants
to show you what he can do!
The warrior is in excellent condition.

The warrior is using:
<worn on arms>      a pair of scale mail sleeves
<wielded>           a two-headed flail

<<20>>
```

</details>

### Step 919: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: warrior
Vnum: 4051  Format: new  Race: human  Group: 0  Sex: male  Room: 4050
Count: 4  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 89/89  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -400  Gold: 0  Silver: 148  Exp: 0
Armor: pierce: 38  bash: 47  slash: 37  magic: 81
Hit: 3  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 14
Act: npc scavenger aggressive warrior
Comm: no_shout no_tell no_channels
Offense: bash kick assist_align assist_race
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the warrior
Long  description: This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 920: `Harnessimp: goto 4051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4051]
  You are in a narrow east-west tunnel.

<<20>>
```

</details>

### Step 921: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4051]
  You are in a narrow east-west tunnel.

<<20>>
```

</details>

### Step 922: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4051:
East  - Too dark to tell (room 4052)
West  - Too dark to tell (room 4050)

<<20>>
```

</details>

### Step 923: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4051  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a narrow east-west tunnel.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4052.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4050.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 924: `Harnessimp: goto 4052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4052]
  You are at a turn, the tunnel continues south and west.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 925: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4052]
  You are at a turn, the tunnel continues south and west.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 926: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4052:
South - Too dark to tell (room 4100)
West  - Too dark to tell (room 4051)

<<20>>
```

</details>

### Step 927: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4052  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at a turn, the tunnel continues south and west.
Characters: harnessimp centipede.
Objects:   .
Door: 2.  To: 4100.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4051.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 928: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The centipede doesn't really seem to notice you.
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 929: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4054  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4052
Count: 3  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 70  slash: 50  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d8  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 930: `Harnessimp: goto 4053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4053]
  You are at a turn, the tunnel continues north and east.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 931: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4053]
  You are at a turn, the tunnel continues north and east.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 932: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4053:
North - Too dark to tell (room 4050)
East  - Too dark to tell (room 4054)

<<20>>
```

</details>

### Step 933: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4053  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at a turn, the tunnel continues north and east.
Characters: harnessimp centipede.
Objects:   .
Door: 0.  To: 4050.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4054.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 934: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The centipede doesn't really seem to notice you.
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 935: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4054  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4053
Count: 3  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 58/58  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 70  slash: 50  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d8  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 936: `Harnessimp: goto 4054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4054]
  You are in a cave, to south from you there is a large fire that lights
the entire cave, to the east and west tunnels leads off.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 937: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4054]
  You are in a cave, to south from you there is a large fire that lights
the entire cave, to the east and west tunnels leads off.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 938: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4054:
East  - Too dark to tell (room 4055)
South - Too dark to tell (room 4056)
West  - Too dark to tell (room 4053)

<<20>>
```

</details>

### Step 939: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The light cave'
Area: 'Moria'
Vnum: 4054  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a cave, to south from you there is a large fire that lights
the entire cave, to the east and west tunnels leads off.
Characters: harnessimp warrior.
Objects:   .
Door: 1.  To: 4055.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4056.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4053.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 940: `Harnessimp: goto 4055`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4055]
  You are in a maze of small damp tunnels.  The only exit is west.

<<20>>
```

</details>

### Step 941: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4055]
  You are in a maze of small damp tunnels.  The only exit is west.

<<20>>
```

</details>

### Step 942: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4055:
West  - Too dark to tell (room 4054)

<<20>>
```

</details>

### Step 943: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4055  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.  The only exit is west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 4054.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 944: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 945: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle skeletal warrior
Vnum: 10413  Format: new  Race: human  Group: 0  Sex: none  Room: 10428
Count: 2  Killed: 0
Str: 19(19)  Int: 19(19)  Wis: 19(19)  Dex: 19(23)  Con: 19(19)
Hp: 1364/1364  Mana: 198/198  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: -743  Gold: 43  Silver: 718  Exp: 0
Armor: pierce: -224  bash: -224  slash: -224  magic: -40
Hit: 3  Dam: 19  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 17
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared haste
Master: (none)  Leader: (none)  Pet: (none)
Short description: skeletal warrior
Long  description: A skeletal warrior wanders the planes of Hell.
Spell: 'haste' modifies dexterity by 4 for -1 hours with bits haste, level 35.

<<20>>
```

</details>

### Step 946: `Harnessimp: goto 4056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4056]
  You are in a light cave, a large fire in front of you lights the room.
The cave continues to the north and south.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 947: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The light cave [Room 4056]
  You are in a light cave, a large fire in front of you lights the room.
The cave continues to the north and south.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 948: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4056:
North - Too dark to tell (room 4054)
South - Too dark to tell (room 4061)

<<20>>
```

</details>

### Step 949: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The light cave'
Area: 'Moria'
Vnum: 4056  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a light cave, a large fire in front of you lights the room.
The cave continues to the north and south.
Characters: harnessimp hobgoblin.
Objects:   .
Door: 0.  To: 4054.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4061.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 950: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Looking into the eyes of this poor soul makes you feel
sad as you see the terror and fear in its eyes.  Why
don't you put it out of its misery?
The hobgoblin is in excellent condition.

The hobgoblin is using:
<wielded>           a club

<<20>>
```

</details>

### Step 951: `Harnessimp: stat mob hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: hobgoblin
Vnum: 4052  Format: new  Race: hobgoblin  Group: 0  Sex: male  Room: 4056
Count: 3  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 62/62  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 60  bash: 50  slash: 50  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: trip
Resist: poison disease
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the hobgoblin
Long  description: A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 952: `Harnessimp: goto 4057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4057]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 953: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4057]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 954: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4057:
East  - Too dark to tell (room 4058)
South - Too dark to tell (room 4062)

<<20>>
```

</details>

### Step 955: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4057  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4058.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4062.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 956: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 957: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4160  Format: new  Race: orc  Group: 0  Sex: female  Room: 4161
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 118/118  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -200  Gold: 1  Silver: 93  Exp: 0
Armor: pierce: 5  bash: 8  slash: -5  magic: 50
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 2  Carry weight: 27
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt trip assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: A large orc growls in your face.

<<20>>
```

</details>

### Step 958: `Harnessimp: goto 4058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The maze [Room 4058]
  You are in a maze of small damp tunnels.
A sickly brown snake watches you with caution.

<<20>>
```

</details>

### Step 959: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The maze [Room 4058]
  You are in a maze of small damp tunnels.
A sickly brown snake watches you with caution.

<<20>>
```

</details>

### Step 960: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4058:
South - Too dark to tell (room 4063)
West  - Too dark to tell (room 4057)

<<20>>
```

</details>

### Step 961: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4058  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp snake.
Objects:   .
Door: 2.  To: 4063.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4057.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 962: `Harnessimp: look snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A closer look reveals a hungry demeanor.  Don't get too close!
The snake is in excellent condition.

<<20>>
```

</details>

### Step 963: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: snake
Vnum: 4053  Format: new  Race: snake  Group: 0  Sex: male  Room: 4058
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 125/125  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -600  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 0  bash: 20  slash: 20  magic: 50
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive no_align
Comm: no_shout no_tell no_channels
Offense: dodge fade trip assist_race
Resist: blunt piercing poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the snake
Long  description: A sickly brown snake watches you with caution.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 964: `Harnessimp: goto 4059`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4059]
  You are in a tunnel, only exit is to the east. You sense that the
tunnel leads slightly down.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 965: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4059]
  You are in a tunnel, only exit is to the east. You sense that the
tunnel leads slightly down.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 966: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4059:
North - Too dark to tell (room 4024)
East  - Too dark to tell (room 4060)

<<20>>
```

</details>

### Step 967: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4059  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are in a tunnel, only exit is to the east. You sense that the
tunnel leads slightly down.
Characters: harnessimp hobgoblin.
Objects:   .
Door: 0.  To: 4024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4060.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 968: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Looking into the eyes of this poor soul makes you feel
sad as you see the terror and fear in its eyes.  Why
don't you put it out of its misery?
The hobgoblin is in excellent condition.

The hobgoblin is using:
<wielded>           a wooden staff

<<20>>
```

</details>

### Step 969: `Harnessimp: stat mob hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: hobgoblin
Vnum: 4052  Format: new  Race: hobgoblin  Group: 0  Sex: male  Room: 4059
Count: 3  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 65/65  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 8  Exp: 0
Armor: pierce: 58  bash: 48  slash: 48  magic: 78
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 4
Act: npc scavenger stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: trip
Resist: poison disease
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the hobgoblin
Long  description: A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 970: `Harnessimp: goto 4060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4060]
  You are in a small tunnel, to the west the tunnel continues and
to the east you see some light.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 971: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4060]
  You are in a small tunnel, to the west the tunnel continues and
to the east you see some light.
A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 972: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4060:
East  - Too dark to tell (room 4061)
West  - Too dark to tell (room 4059)

<<20>>
```

</details>

### Step 973: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4060  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small tunnel, to the west the tunnel continues and
to the east you see some light.
Characters: harnessimp centipede.
Objects:   .
Door: 1.  To: 4061.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4059.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 974: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The centipede doesn't really seem to notice you.
The centipede is in excellent condition.

<<20>>
```

</details>

### Step 975: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4054  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4060
Count: 3  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 70  slash: 50  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 1d8  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the centipede
Long  description: A white centipede crawls along the cave floors randomly.

<<20>>
```

</details>

### Step 976: `Harnessimp: goto 4061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The light cave [Room 4061]
  You are in the south end of a light cave.

<<20>>
```

</details>

### Step 977: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The light cave [Room 4061]
  You are in the south end of a light cave.

<<20>>
```

</details>

### Step 978: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4061:
North - Too dark to tell (room 4056)
West  - Too dark to tell (room 4060)

<<20>>
```

</details>

### Step 979: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The light cave'
Area: 'Moria'
Vnum: 4061  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in the south end of a light cave.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4056.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4060.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 980: `Harnessimp: goto 4062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The maze [Room 4062]
  You are in a maze of small damp tunnels.
An orc is here, looking for something (or perhaps someone) to eat.
This tall warrior has more scars than even you!

<<20>>
```

</details>

### Step 981: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The maze [Room 4062]
  You are in a maze of small damp tunnels.
An orc is here, looking for something (or perhaps someone) to eat.
This tall warrior has more scars than even you!

<<20>>
```

</details>

### Step 982: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4062:
North - Too dark to tell (room 4057)
East  - Too dark to tell (room 4065)

<<20>>
```

</details>

### Step 983: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4062  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp orc warrior.
Objects:   .
Door: 0.  To: 4057.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4065.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 984: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He's surely a strong, brainless fighter.  Like you.
The warrior is in excellent condition.

The warrior is using:
<worn on head>      a metal helmet
<worn as shield>    a large metal shield
<wielded>           a war axe

<<20>>
```

</details>

### Step 985: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: warrior
Vnum: 4050  Format: new  Race: human  Group: 0  Sex: male  Room: 4062
Count: 1  Killed: 0
Str: 17(17)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 16(16)
Hp: 206/206  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: -300  Gold: 2  Silver: 231  Exp: 0
Armor: pierce: -3  bash: -23  slash: 9  magic: 44
Hit: 5  Dam: 8  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  punch
Fighting: (none)
Carry number: 3  Carry weight: 23
Act: npc sentinel scavenger aggressive warrior
Comm: no_shout no_tell no_channels
Offense: bash kick assist_align assist_race
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the warrior
Long  description: This tall warrior has more scars than even you!

<<20>>
```

</details>

### Step 986: `Harnessimp: goto 4063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4063]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 987: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4063]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 988: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4063:
North - Too dark to tell (room 4058)
East  - Too dark to tell (room 4064)

<<20>>
```

</details>

### Step 989: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4063  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4058.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4064.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 990: `Harnessimp: goto 4064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4064]
  You are at the eastern end of a tunnel.
A large hobgoblin is here wondering if he should tear you apart.

<<20>>
```

</details>

### Step 991: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4064]
  You are at the eastern end of a tunnel.
A large hobgoblin is here wondering if he should tear you apart.

<<20>>
```

</details>

### Step 992: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4064:
West  - Too dark to tell (room 4063)
Up    - Too dark to tell (room 4020)

<<20>>
```

</details>

### Step 993: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4064  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the eastern end of a tunnel.
Characters: harnessimp hobgoblin.
Objects:   .
Door: 3.  To: 4063.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 4020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 994: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Red, bloodshot eyes and drool dripping from its mouth makes you
wonder just how far away you should be.
The large hobgoblin is in excellent condition.

The large hobgoblin is using:
<wielded>           a falchion

<<20>>
```

</details>

### Step 995: `Harnessimp: stat mob hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: hobgoblin
Vnum: 4055  Format: new  Race: hobgoblin  Group: 0  Sex: male  Room: 4064
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 132/132  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -500  Gold: 1  Silver: 86  Exp: 0
Armor: pierce: 20  bash: 20  slash: 10  magic: 50
Hit: 3  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 9
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk kick_dirt assist_race
Resist: magic poison disease
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large hobgoblin
Long  description: A large hobgoblin is here wondering if he should tear you apart.

<<20>>
```

</details>

### Step 996: `Harnessimp: goto 4065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The maze [Room 4065]
  You are in a maze of small damp tunnels.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 997: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The maze [Room 4065]
  You are in a maze of small damp tunnels.
A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 998: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4065:
East  - Too dark to tell (room 4066)
West  - Too dark to tell (room 4062)

<<20>>
```

</details>

### Step 999: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4065  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp hobgoblin.
Objects:   .
Door: 1.  To: 4066.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4062.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1000: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Looking into the eyes of this poor soul makes you feel
sad as you see the terror and fear in its eyes.  Why
don't you put it out of its misery?
The hobgoblin is in excellent condition.

The hobgoblin is using:
<wielded>           a hand axe

<<20>>
```

</details>

### Step 1001: `Harnessimp: stat mob hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: hobgoblin
Vnum: 4052  Format: new  Race: hobgoblin  Group: 0  Sex: male  Room: 4065
Count: 3  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 61/61  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: -300  Gold: 0  Silver: 17  Exp: 0
Armor: pierce: 60  bash: 50  slash: 50  magic: 80
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc scavenger stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: trip
Resist: poison disease
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the hobgoblin
Long  description: A small beat-up hobgoblin cringes in the corner.

<<20>>
```

</details>

### Step 1002: `Harnessimp: goto 4066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4066]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 1003: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4066]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 1004: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4066:
East  - Too dark to tell (room 4067)
South - Too dark to tell (room 4069)
West  - Too dark to tell (room 4065)

<<20>>
```

</details>

### Step 1005: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4066  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4067.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4069.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4065.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1006: `Harnessimp: goto 4067`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4067]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 1007: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The maze [Room 4067]
  You are in a maze of small damp tunnels.

<<20>>
```

</details>

### Step 1008: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4067:
West  - Too dark to tell (room 4066)

<<20>>
```

</details>

### Step 1009: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The maze'
Area: 'Moria'
Vnum: 4067  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze of small damp tunnels.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 4066.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1010: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1011: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4160  Format: new  Race: orc  Group: 0  Sex: female  Room: 4161
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 118/118  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -200  Gold: 1  Silver: 93  Exp: 0
Armor: pierce: 5  bash: 8  slash: -5  magic: 50
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 2  Carry weight: 27
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt trip assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: A large orc growls in your face.

<<20>>
```

</details>

### Step 1012: `Harnessimp: goto 4068`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large cave [Room 4068]
  You are in the northwest end of a large cave.
     A small mushroom is here.
This veteran warrior is old enough to be your father.
A sickly brown snake watches you with caution.

<<20>>
```

</details>

### Step 1013: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large cave [Room 4068]
  You are in the northwest end of a large cave.
     A small mushroom is here.
This veteran warrior is old enough to be your father.
A sickly brown snake watches you with caution.

<<20>>
```

</details>

### Step 1014: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4068:
East  - Too dark to tell (room 4069)
South - Too dark to tell (room 4070)

<<20>>
```

</details>

### Step 1015: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4068  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the northwest end of a large cave.
Characters: harnessimp warrior snake.
Objects:    mushroom.
Door: 1.  To: 4069.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4070.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1016: `Harnessimp: look snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A closer look reveals a hungry demeanor.  Don't get too close!
The snake is in excellent condition.

<<20>>
```

</details>

### Step 1017: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: snake
Vnum: 4053  Format: new  Race: snake  Group: 0  Sex: male  Room: 4068
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 129/129  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -600  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 0  bash: 20  slash: 20  magic: 50
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive no_align
Comm: no_shout no_tell no_channels
Offense: dodge fade trip assist_race
Resist: blunt piercing poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the snake
Long  description: A sickly brown snake watches you with caution.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1018: `Harnessimp: goto 4069`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large cave [Room 4069]
  You are in the northeast end of a large cave. To the north the
is a small damp tunnel.
     A small mushroom is here.
An orc is here, looking for something (or perhaps someone) to eat.

<<20>>
```

</details>

### Step 1019: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large cave [Room 4069]
  You are in the northeast end of a large cave. To the north the
is a small damp tunnel.
     A small mushroom is here.
An orc is here, looking for something (or perhaps someone) to eat.

<<20>>
```

</details>

### Step 1020: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4069:
North - Too dark to tell (room 4066)
South - Too dark to tell (room 4071)
West  - Too dark to tell (room 4068)

<<20>>
```

</details>

### Step 1021: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4069  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the northeast end of a large cave. To the north the
is a small damp tunnel.
Characters: harnessimp orc.
Objects:    mushroom.
Door: 0.  To: 4066.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4071.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4068.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1022: `Harnessimp: goto 4070`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large cave [Room 4070]
  You are in the southwest end of a large cave.
     A small mushroom is here.

<<20>>
```

</details>

### Step 1023: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large cave [Room 4070]
  You are in the southwest end of a large cave.
     A small mushroom is here.
The large hobgoblin has arrived.

<<20>>
```

</details>

### Step 1024: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4070:
North - Too dark to tell (room 4068)
East  - Too dark to tell (room 4071)

<<20>>
```

</details>

### Step 1025: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4070  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the southwest end of a large cave.
Characters: hobgoblin harnessimp.
Objects:    mushroom.
Door: 0.  To: 4068.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4071.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1026: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1027: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle skeletal warrior
Vnum: 10413  Format: new  Race: human  Group: 0  Sex: none  Room: 10428
Count: 2  Killed: 0
Str: 19(19)  Int: 19(19)  Wis: 19(19)  Dex: 19(23)  Con: 19(19)
Hp: 1364/1364  Mana: 198/198  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: -743  Gold: 43  Silver: 718  Exp: 0
Armor: pierce: -224  bash: -224  slash: -224  magic: -40
Hit: 3  Dam: 19  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 17
Act: npc
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared haste
Master: (none)  Leader: (none)  Pet: (none)
Short description: skeletal warrior
Long  description: A skeletal warrior wanders the planes of Hell.
Spell: 'haste' modifies dexterity by 4 for -1 hours with bits haste, level 35.

<<20>>
```

</details>

### Step 1028: `Harnessimp: goto 4071`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large cave [Room 4071]
  You are in the southeast end of a large cave. To the east you
notice a small tunnel.
     A small mushroom is here.

<<20>>
```

</details>

### Step 1029: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large cave [Room 4071]
  You are in the southeast end of a large cave. To the east you
notice a small tunnel.
     A small mushroom is here.

<<20>>
```

</details>

### Step 1030: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4071:
North - Too dark to tell (room 4069)
East  - Too dark to tell (room 4072)
West  - Too dark to tell (room 4070)

<<20>>
```

</details>

### Step 1031: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The large cave'
Area: 'Moria'
Vnum: 4071  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in the southeast end of a large cave. To the east you
notice a small tunnel.
Characters: harnessimp.
Objects:    mushroom.
Door: 0.  To: 4069.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4072.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4070.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1032: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1033: `Harnessimp: stat mob hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: hobgoblin
Vnum: 4055  Format: new  Race: hobgoblin  Group: 0  Sex: male  Room: 4070
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 131/131  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -500  Gold: 2  Silver: 14  Exp: 0
Armor: pierce: 19  bash: 19  slash: 9  magic: 49
Hit: 3  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 13
Act: npc scavenger stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk kick_dirt assist_race
Resist: magic poison disease
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the large hobgoblin
Long  description: A large hobgoblin is here wondering if he should tear you apart.

<<20>>
```

</details>

### Step 1034: `Harnessimp: goto 4072`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4072]
  You are in a narrow tunnel, which leads both to the east and the
south. There is also an exit towards the west, where you see a large
cave.

<<20>>
```

</details>

### Step 1035: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4072]
  You are in a narrow tunnel, which leads both to the east and the
south. There is also an exit towards the west, where you see a large
cave.

<<20>>
```

</details>

### Step 1036: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4072:
East  - Too dark to tell (room 4073)
South - Too dark to tell (room 4074)
West  - Too dark to tell (room 4071)

<<20>>
```

</details>

### Step 1037: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4072  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a narrow tunnel, which leads both to the east and the
south. There is also an exit towards the west, where you see a large
cave.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4073.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4074.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4071.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1038: `Harnessimp: goto 4073`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
End of tunnel [Room 4073]
  The tunnel stops here.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 1039: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
End of tunnel [Room 4073]
  The tunnel stops here.
This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 1040: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4073:
West  - Too dark to tell (room 4072)

<<20>>
```

</details>

### Step 1041: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'End of tunnel'
Area: 'Moria'
Vnum: 4073  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel stops here.
Characters: harnessimp warrior.
Objects:   .
Door: 3.  To: 4072.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1042: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He seems to know his way with weapons.  And he wants
to show you what he can do!
The warrior is in excellent condition.

The warrior is using:
<worn on torso>     a scale mail jerkin
<wielded>           a broad sword

<<20>>
```

</details>

### Step 1043: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: warrior
Vnum: 4051  Format: new  Race: human  Group: 0  Sex: male  Room: 4073
Count: 4  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 94/94  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -400  Gold: 2  Silver: 7  Exp: 0
Armor: pierce: 31  bash: 38  slash: 28  magic: 80
Hit: 3  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 22
Act: npc scavenger aggressive warrior
Comm: no_shout no_tell no_channels
Offense: bash kick assist_align assist_race
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the warrior
Long  description: This veteran warrior is old enough to be your father.

<<20>>
```

</details>

### Step 1044: `Harnessimp: goto 4074`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4074]
  You are at a small hole in the floor, you can either leave north
or try your luck and leave down into the unknown!

<<20>>
```

</details>

### Step 1045: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hole [Room 4074]
  You are at a small hole in the floor, you can either leave north
or try your luck and leave down into the unknown!

<<20>>
```

</details>

### Step 1046: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4074:
North - Too dark to tell (room 4072)
Down  - Too dark to tell (room 4171)

<<20>>
```

</details>

### Step 1047: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The hole'
Area: 'Moria'
Vnum: 4074  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at a small hole in the floor, you can either leave north
or try your luck and leave down into the unknown!
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4072.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 4171.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1048: `Harnessimp: goto 4100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4100]
  Suddenly you feel that the tunnel leads slightly down.

<<20>>
```

</details>

### Step 1049: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4100]
  Suddenly you feel that the tunnel leads slightly down.

<<20>>
```

</details>

### Step 1050: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4100:
North - Too dark to tell (room 4052)
West  - Too dark to tell (room 4101)

<<20>>
```

</details>

### Step 1051: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4100  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
Suddenly you feel that the tunnel leads slightly down.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4052.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4101.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1052: `Harnessimp: goto 4101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4101]
  You are in a long east-west leading tunnel. The tunnel is quite
wide at this point.

<<20>>
```

</details>

### Step 1053: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4101]
  You are in a long east-west leading tunnel. The tunnel is quite
wide at this point.

<<20>>
```

</details>

### Step 1054: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4101:
East  - Too dark to tell (room 4100)
West  - Too dark to tell (room 4102)

<<20>>
```

</details>

### Step 1055: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The long tunnel'
Area: 'Moria'
Vnum: 4101  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long east-west leading tunnel. The tunnel is quite
wide at this point.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4100.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4102.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1056: `Harnessimp: goto 4102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4102]
  You are in a long east-west leading tunnel. The tunnel becomes
narrow to the west.

<<20>>
```

</details>

### Step 1057: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4102]
  You are in a long east-west leading tunnel. The tunnel becomes
narrow to the west.

<<20>>
```

</details>

### Step 1058: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4102:
East  - Too dark to tell (room 4101)
West  - Too dark to tell (room 4103)

<<20>>
```

</details>

### Step 1059: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The long tunnel'
Area: 'Moria'
Vnum: 4102  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long east-west leading tunnel. The tunnel becomes
narrow to the west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4101.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1060: `Harnessimp: goto 4103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4103]
  You are in a long east-west leading tunnel. The tunnel is quite
narrow at this point. You notice a small hole leading south.
(Hide) A thief, all dressed in black.
A large green snake is guardian for something.

<<20>>
```

</details>

### Step 1061: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4103]
  You are in a long east-west leading tunnel. The tunnel is quite
narrow at this point. You notice a small hole leading south.
(Hide) A thief, all dressed in black.
A large green snake is guardian for something.

<<20>>
```

</details>

### Step 1062: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4103:
East  - Too dark to tell (room 4102)
South - The golden cave (room 4106)
West  - Too dark to tell (room 4104)

<<20>>
```

</details>

### Step 1063: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The long tunnel'
Area: 'Moria'
Vnum: 4103  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long east-west leading tunnel. The tunnel is quite
narrow at this point. You notice a small hole leading south.
Characters: harnessimp thief guardian.
Objects:   .
Door: 1.  To: 4102.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4104.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1064: `Harnessimp: look guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You take a closer look at this large snake while it tries to
bite your head off!
The guardian snake is in excellent condition.

<<20>>
```

</details>

### Step 1065: `Harnessimp: stat mob guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: guardian snake
Vnum: 4102  Format: new  Race: snake  Group: 0  Sex: male  Room: 4103
Count: 3  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 110/110  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -10  bash: -10  slash: 10  magic: 50
Hit: 2  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  bite
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: fast tail trip crush assist_race
Resist: piercing poison
Vulnerable: slashing cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guardian snake
Long  description: A large green snake is guardian for something.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1066: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Well COUNT your money!
The thief is in excellent condition.

The thief is using:
<worn on torso>     a hard leather jerkin
<worn on legs>      a pair of hard leather pants
<worn on feet>      a pair of hard leather boots
<wielded>           a thieves dirk

<<20>>
```

</details>

### Step 1067: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: thief
Vnum: 4103  Format: new  Race: human  Group: 0  Sex: male  Room: 4103
Count: 1  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 109/109  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -100  Gold: 0  Silver: 95  Exp: 0
Armor: pierce: -1  bash: 7  slash: -3  magic: 55
Hit: 2  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  punch
Fighting: (none)
Carry number: 4  Carry weight: 21
Act: npc scavenger wimpy thief
Comm: no_shout no_tell no_channels
Offense: disarm dodge kick_dirt trip
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the thief
Long  description: A thief, all dressed in black.

<<20>>
```

</details>

### Step 1068: `Harnessimp: goto 4104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4104]
  You are in a long east-west leading tunnel. The tunnel starts sloping
down towards the west.

<<20>>
```

</details>

### Step 1069: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4104]
  You are in a long east-west leading tunnel. The tunnel starts sloping
down towards the west.

<<20>>
```

</details>

### Step 1070: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4104:
East  - Too dark to tell (room 4103)
West  - Too dark to tell (room 4152)

<<20>>
```

</details>

### Step 1071: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The long tunnel'
Area: 'Moria'
Vnum: 4104  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long east-west leading tunnel. The tunnel starts sloping
down towards the west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4152.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1072: `Harnessimp: goto 4105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4105]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and west.

<<20>>
```

</details>

### Step 1073: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4105]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and west.

<<20>>
```

</details>

### Step 1074: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4105:
South - The golden cave (room 4108)
West  - The golden cave (room 4106)

<<20>>
```

</details>

### Step 1075: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The golden cave'
Area: 'Moria'
Vnum: 4105  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4108.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1076: `Harnessimp: goto 4106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4106]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and east, to the north is a narrow
tunnel.

<<20>>
```

</details>

### Step 1077: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4106]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and east, to the north is a narrow
tunnel.

<<20>>
```

</details>

### Step 1078: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4106:
North - Too dark to tell (room 4103)
East  - The golden cave (room 4105)
South - The golden cave (room 4109)

<<20>>
```

</details>

### Step 1079: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The golden cave'
Area: 'Moria'
Vnum: 4106  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south and east, to the north is a narrow
tunnel.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4105.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4109.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1080: `Harnessimp: goto 4107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The passage [Room 4107]
  You are in a small passage, it leads south, to the west is a golden
cave.

<<20>>
```

</details>

### Step 1081: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The passage [Room 4107]
  You are in a small passage, it leads south, to the west is a golden
cave.

<<20>>
```

</details>

### Step 1082: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4107:
South - Too dark to tell (room 4113)
West  - The golden cave (room 4108)

<<20>>
```

</details>

### Step 1083: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The passage'
Area: 'Moria'
Vnum: 4107  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small passage, it leads south, to the west is a golden
cave.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4113.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4108.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1084: `Harnessimp: goto 4108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4108]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north and west, east from you there is
a small passage.
A small harmless centipede is here looking for some vegetation to eat.

<<20>>
```

</details>

### Step 1085: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4108]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north and west, east from you there is
a small passage.
A small harmless centipede is here looking for some vegetation to eat.

<<20>>
```

</details>

### Step 1086: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4108:
North - The golden cave (room 4105)
East  - Too dark to tell (room 4107)
West  - The golden cave (room 4109)

<<20>>
```

</details>

### Step 1087: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The golden cave'
Area: 'Moria'
Vnum: 4108  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north and west, east from you there is
a small passage.
Characters: harnessimp centipede.
Objects:   .
Door: 0.  To: 4105.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4107.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4109.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1088: `Harnessimp: look centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It doesn't seem to pay any attention towards you.  You are probably
not important.
A centipede is in excellent condition.

<<20>>
```

</details>

### Step 1089: `Harnessimp: stat mob centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: centipede
Vnum: 4105  Format: new  Race: centipede  Group: 0  Sex: none  Room: 4108
Count: 1  Killed: 0
Str: 11(11)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 77/77  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 6  Class: mobile  Align: 300  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 30  bash: 60  slash: 40  magic: 100
Hit: 1  Dam: 1  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 2d4  Message:  sting
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel no_align
Comm: no_shout no_tell no_channels
Offense: dodge assist_race
Resist: piercing cold
Vulnerable: blunt
Form: poison animal insect
Parts: head legs eyes
Affected by dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: a centipede
Long  description: A small harmless centipede is here looking for some vegetation to eat.

<<20>>
```

</details>

### Step 1090: `Harnessimp: goto 4109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4109]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south, east and north.

<<20>>
```

</details>

### Step 1091: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4109]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south, east and north.

<<20>>
```

</details>

### Step 1092: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4109:
North - The golden cave (room 4106)
East  - The golden cave (room 4108)
South - The golden cave (room 4114)

<<20>>
```

</details>

### Step 1093: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The golden cave'
Area: 'Moria'
Vnum: 4109  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the south, east and north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4108.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1094: `Harnessimp: goto 4110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4110]
  You are at the end of the tunnel.

<<20>>
```

</details>

### Step 1095: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4110]
  You are at the end of the tunnel.

<<20>>
```

</details>

### Step 1096: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4110:
West  - Too dark to tell (room 4111)

<<20>>
```

</details>

### Step 1097: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4110  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are at the end of the tunnel.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 4111.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1098: `Harnessimp: goto 4111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4111]
  You are in a small tunnel, it leads from east to the west.
A large green snake is guardian for something.
A large green snake is guardian for something.

<<20>>
```

</details>

### Step 1099: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4111]
  You are in a small tunnel, it leads from east to the west.
A large green snake is guardian for something.
A large green snake is guardian for something.

<<20>>
```

</details>

### Step 1100: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4111:
East  - Too dark to tell (room 4110)
West  - Too dark to tell (room 4112)

<<20>>
```

</details>

### Step 1101: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4111  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small tunnel, it leads from east to the west.
Characters: harnessimp guardian guardian.
Objects:   .
Door: 1.  To: 4110.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4112.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1102: `Harnessimp: look guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You take a closer look at this large snake while it tries to
bite your head off!
The guardian snake is in excellent condition.

<<20>>
```

</details>

### Step 1103: `Harnessimp: stat mob guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: guardian snake
Vnum: 4102  Format: new  Race: snake  Group: 0  Sex: male  Room: 4111
Count: 3  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 15(15)  Con: 13(13)
Hp: 131/131  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -700  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -10  bash: -10  slash: 10  magic: 50
Hit: 2  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  bite
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: fast tail trip crush assist_race
Resist: piercing poison
Vulnerable: slashing cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the guardian snake
Long  description: A large green snake is guardian for something.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1104: `Harnessimp: goto 4112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4112]
  You are in a larger tunnel, it leads from west to east.

<<20>>
```

</details>

### Step 1105: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4112]
  You are in a larger tunnel, it leads from west to east.

<<20>>
```

</details>

### Step 1106: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4112:
East  - Too dark to tell (room 4111)
West  - Too dark to tell (room 4113)

<<20>>
```

</details>

### Step 1107: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4112  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a larger tunnel, it leads from west to east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4111.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4113.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1108: `Harnessimp: goto 4113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The passage [Room 4113]
  You are in a passage that leads towards the south. To the east
you see a tunnel.
A human warrior grins an evil grin in your face.

<<20>>
```

</details>

### Step 1109: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The passage [Room 4113]
  You are in a passage that leads towards the south. To the east
you see a tunnel.
A human warrior grins an evil grin in your face.

<<20>>
```

</details>

### Step 1110: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4113:
North - Too dark to tell (room 4107)
East  - Too dark to tell (room 4112)
South - Too dark to tell (room 4116)

<<20>>
```

</details>

### Step 1111: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The passage'
Area: 'Moria'
Vnum: 4113  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a passage that leads towards the south. To the east
you see a tunnel.
Characters: harnessimp warrior.
Objects:   .
Door: 0.  To: 4107.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4112.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4116.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1112: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He doesn't look friendly at all...  He is no Mr. Rogers!
The Warrior is in excellent condition.

The Warrior is using:
<worn on hands>     swordsman's gloves
<wielded>           an iron-shod staff

<<20>>
```

</details>

### Step 1113: `Harnessimp: stat mob warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: warrior
Vnum: 4106  Format: new  Race: human  Group: 0  Sex: male  Room: 4113
Count: 1  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 145/145  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -300  Gold: 2  Silver: 63  Exp: 0
Armor: pierce: 27  bash: 15  slash: 35  magic: 57
Hit: 4  Dam: 6  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 7
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt assist_align assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Warrior
Long  description: A human warrior grins an evil grin in your face.

<<20>>
```

</details>

### Step 1114: `Harnessimp: goto 4114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4114]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north, to the west you see a dark
passage.
A small intelligent looking mage is standing here. It looks like he
knows his way with magic.

<<20>>
```

</details>

### Step 1115: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The golden cave [Room 4114]
  You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north, to the west you see a dark
passage.
A small intelligent looking mage is standing here. It looks like he
knows his way with magic.

<<20>>
```

</details>

### Step 1116: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4114:
North - The golden cave (room 4109)
West  - Too dark to tell (room 4115)

<<20>>
```

</details>

### Step 1117: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The golden cave'
Area: 'Moria'
Vnum: 4114  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a giant cave, all the walls are shining with a soft golden
light. The cave continues to the north, to the west you see a dark
passage.
Characters: harnessimp mage.
Objects:   .
Door: 0.  To: 4109.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4115.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1118: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This guy can ace the SAT with his frontal lobe tied behind his back.
The Mage is in excellent condition.

The Mage is using:
<wielded>           a standard issue dagger

<<20>>
```

</details>

### Step 1119: `Harnessimp: stat mob mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: mage
Vnum: 4100  Format: new  Race: human  Group: 0  Sex: male  Room: 4114
Count: 1  Killed: 0
Str: 13(13)  Int: 17(17)  Wis: 14(14)  Dex: 15(15)  Con: 14(14)
Hp: 149/149  Mana: 159/159  Move: 100/100  Practices: 0
Lv: 13  Class: mobile  Align: -100  Gold: 2  Silver: 140  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 10
Hit: 2  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  punch
Fighting: (none)
Carry number: 3  Carry weight: 5
Act: npc sentinel scavenger aggressive mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_align
Resist: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Mage
Long  description: A small intelligent looking mage is standing here. It looks like he
knows his way with magic.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1120: `Harnessimp: goto 4115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dark passage. [Room 4115]
  You are in a dark passage, that leads east. In the ceiling you notice
a small hole, just big enough to pass through.

<<20>>
```

</details>

### Step 1121: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dark passage. [Room 4115]
  You are in a dark passage, that leads east. In the ceiling you notice
a small hole, just big enough to pass through.

<<20>>
```

</details>

### Step 1122: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4115:
East  - The golden cave (room 4114)
Up    - Too dark to tell (room 4021)

<<20>>
```

</details>

### Step 1123: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dark passage.'
Area: 'Moria'
Vnum: 4115  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a dark passage, that leads east. In the ceiling you notice
a small hole, just big enough to pass through.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 4021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1124: `Harnessimp: goto 4116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The passage [Room 4116]
  You are in a passage that leads north-south. You notice a small
light to the south.

<<20>>
```

</details>

### Step 1125: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The passage [Room 4116]
  You are in a passage that leads north-south. You notice a small
light to the south.

<<20>>
```

</details>

### Step 1126: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4116:
North - Too dark to tell (room 4113)
South - Too dark to tell (room 4120)

<<20>>
```

</details>

### Step 1127: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The passage'
Area: 'Moria'
Vnum: 4116  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a passage that leads north-south. You notice a small
light to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4113.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4120.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1128: `Harnessimp: goto 4117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The secret chamber [Room 4117]
  You are in a secret chamber.

<<20>>
```

</details>

### Step 1129: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The secret chamber [Room 4117]
  You are in a secret chamber.

<<20>>
```

</details>

### Step 1130: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4117:
South - Too dark to tell (room 4122)

<<20>>
```

</details>

### Step 1131: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'The secret chamber'
Area: 'Moria'
Vnum: 4117  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a secret chamber.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4122.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1132: `Harnessimp: goto 4118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4118]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the west and south.
To the north a small hole leads to a tunnel.

<<20>>
```

</details>

### Step 1133: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4118]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the west and south.
To the north a small hole leads to a tunnel.

<<20>>
```

</details>

### Step 1134: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4118:
South - The cave (room 4123)
West  - The cave (room 4119)

<<20>>
```

</details>

### Step 1135: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4118  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the west and south.
To the north a small hole leads to a tunnel.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4123.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4119.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1136: `Harnessimp: goto 4119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4119]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and south.
A green kobold hobbles along the cave walls puking periodically.

<<20>>
```

</details>

### Step 1137: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave [Room 4119]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and south.
A green kobold hobbles along the cave walls puking periodically.

<<20>>
```

</details>

### Step 1138: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4119:
East  - The cave (room 4118)
South - The cave (room 4124)
West  - Too dark to tell (room 4121)

<<20>>
```

</details>

### Step 1139: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4119  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and south.
Characters: harnessimp kobold.
Objects:   .
Door: 1.  To: 4118.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4124.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4121.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1140: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
It looks a little sick.  Something he ate maybe?
The green kobold is in excellent condition.

The green kobold is using:
<wielded>           a club

<<20>>
```

</details>

### Step 1141: `Harnessimp: stat mob kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: kobold
Vnum: 4107  Format: new  Race: kobold  Group: 0  Sex: female  Room: 4119
Count: 1  Killed: 0
Str: 14(14)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 67/67  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 28  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 100
Hit: 0  Dam: 2  Saves: 0  Size: small  Position: standing  Wimpy: 0
Damage: 2d4  Message:  claw
Fighting: (none)
Carry number: 2  Carry weight: 4
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: trip assist_race
Resist: poison
Vulnerable: magic
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes tail
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the green kobold
Long  description: A green kobold hobbles along the cave walls puking periodically.

<<20>>
```

</details>

### Step 1142: `Harnessimp: goto 4120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The passage [Room 4120]
  You are in a north-south leading passage. To the south you see light.

<<20>>
```

</details>

### Step 1143: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The passage [Room 4120]
  You are in a north-south leading passage. To the south you see light.

<<20>>
```

</details>

### Step 1144: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4120:
North - Too dark to tell (room 4116)
South - Too dark to tell (room 4125)

<<20>>
```

</details>

### Step 1145: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The passage'
Area: 'Moria'
Vnum: 4120  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading passage. To the south you see light.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4116.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4125.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1146: `Harnessimp: goto 4121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The secret tunnel [Room 4121]
  You are in a secret tunnel that leads west, you feel evilness
approaching you as you continue west.

<<20>>
```

</details>

### Step 1147: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The secret tunnel [Room 4121]
  You are in a secret tunnel that leads west, you feel evilness
approaching you as you continue west.

<<20>>
```

</details>

### Step 1148: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4121:
East  - The cave (room 4119)
West  - Too dark to tell (room 4122)

<<20>>
```

</details>

### Step 1149: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The secret tunnel'
Area: 'Moria'
Vnum: 4121  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a secret tunnel that leads west, you feel evilness
approaching you as you continue west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4119.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4122.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1150: `Harnessimp: goto 4122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The secret chamber [Room 4122]
  You are in a secret chamber, the room is filled with an evil
feeling.
This large mean-looking troll wants to take a closer look at you.

<<20>>
```

</details>

### Step 1151: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The secret chamber [Room 4122]
  You are in a secret chamber, the room is filled with an evil
feeling.
This large mean-looking troll wants to take a closer look at you.

<<20>>
```

</details>

### Step 1152: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4122:
North - Too dark to tell (room 4117)
East  - Too dark to tell (room 4121)

<<20>>
```

</details>

### Step 1153: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The secret chamber'
Area: 'Moria'
Vnum: 4122  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a secret chamber, the room is filled with an evil
feeling.
Characters: harnessimp troll.
Objects:   .
Door: 0.  To: 4117.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4121.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1154: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Whilst you look at this troll, you realize he is trying to
figure just how tender you are.
The troll is in excellent condition.

The troll is using:
<wielded>           the black demon blade

<<20>>
```

</details>

### Step 1155: `Harnessimp: stat mob troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: troll
Vnum: 4101  Format: new  Race: troll  Group: 0  Sex: male  Room: 4122
Count: 1  Killed: 0
Str: 18(18)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 16(16)
Hp: 192/192  Mana: 134/134  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: -800  Gold: 2  Silver: 73  Exp: 0
Armor: pierce: 0  bash: -30  slash: 20  magic: 60
Hit: 4  Dam: 6  Saves: 0  Size: large  Position: standing  Wimpy: 0
Damage: 2d7  Message:  claw
Fighting: (none)
Carry number: 1  Carry weight: 8
Act: npc sentinel scavenger aggressive warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm crush assist_race
Resist: charm blunt
Vulnerable: fire acid
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes claws fangs
Affected by detect_hidden infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the troll
Long  description: This large mean-looking troll wants to take a closer look at you.

<<20>>
```

</details>

### Step 1156: `Harnessimp: goto 4123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4123]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the north and west.

<<20>>
```

</details>

### Step 1157: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cave [Room 4123]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the north and west.

<<20>>
```

</details>

### Step 1158: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4123:
North - The cave (room 4118)
West  - The cave (room 4124)

<<20>>
```

</details>

### Step 1159: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4123  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the north and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4118.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4124.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1160: `Harnessimp: goto 4124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cave [Room 4124]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and north.
To the west a passage leads north.
An ugly orc is standing here waiting for someone to practice on.

<<20>>
```

</details>

### Step 1161: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The cave [Room 4124]
  You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and north.
To the west a passage leads north.
An ugly orc is standing here waiting for someone to practice on.

<<20>>
```

</details>

### Step 1162: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4124:
North - The cave (room 4119)
East  - The cave (room 4123)
West  - Too dark to tell (room 4125)

<<20>>
```

</details>

### Step 1163: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The cave'
Area: 'Moria'
Vnum: 4124  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a light cave, from torches several feet above your
head fire lights the room. The cave continues to the east and north.
To the west a passage leads north.
Characters: harnessimp orc.
Objects:   .
Door: 0.  To: 4119.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4123.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4125.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1164: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Yrkk..  He belches in your face!
The orc is in excellent condition.

The orc is using:
<wielded>           a heavy iron mace

<<20>>
```

</details>

### Step 1165: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4104  Format: new  Race: orc  Group: 0  Sex: male  Room: 4124
Count: 1  Killed: 0
Str: 15(15)  Int: 11(11)  Wis: 12(12)  Dex: 12(12)  Con: 14(14)
Hp: 100/100  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -200  Gold: 0  Silver: 186  Exp: 0
Armor: pierce: 40  bash: 50  slash: 50  magic: 80
Hit: 2  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  punch
Fighting: (none)
Carry number: 2  Carry weight: 12
Act: npc scavenger aggressive stay_area wimpy warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: An ugly orc is standing here waiting for someone to practice on.

<<20>>
```

</details>

### Step 1166: `Harnessimp: goto 4125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The passage [Room 4125]
  You are in a passage, to the east you see a cave. Light from the
cave lights up the passage. To the north the passage leads into
the darkness.

<<20>>
```

</details>

### Step 1167: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The passage [Room 4125]
  You are in a passage, to the east you see a cave. Light from the
cave lights up the passage. To the north the passage leads into
the darkness.

<<20>>
```

</details>

### Step 1168: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4125:
North - Too dark to tell (room 4120)
East  - The cave (room 4124)

<<20>>
```

</details>

### Step 1169: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The passage'
Area: 'Moria'
Vnum: 4125  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a passage, to the east you see a cave. Light from the
cave lights up the passage. To the north the passage leads into
the darkness.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4120.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4124.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1170: `Harnessimp: goto 4150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The dark hole [Room 4150]
  You are standing at a hole, a small passage leads south. You see
some inscriptions on the wall, most of 'em the usual stuff, like:
'Super Snude was here' and 'Why does the mayor likes secretaries with
small hands?' - But one inscription gets your attention, it says:
The Balrog is ALIVE ...

<<20>>
```

</details>

### Step 1171: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The dark hole [Room 4150]
  You are standing at a hole, a small passage leads south. You see
some inscriptions on the wall, most of 'em the usual stuff, like:
'Super Snude was here' and 'Why does the mayor likes secretaries with
small hands?' - But one inscription gets your attention, it says:
The Balrog is ALIVE ...

<<20>>
```

</details>

### Step 1172: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4150:
South - Too dark to tell (room 4151)

<<20>>
```

</details>

### Step 1173: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The dark hole'
Area: 'Moria'
Vnum: 4150  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are standing at a hole, a small passage leads south. You see
some inscriptions on the wall, most of 'em the usual stuff, like:
'Super Snude was here' and 'Why does the mayor likes secretaries with
small hands?' - But one inscription gets your attention, it says:
The Balrog is ALIVE ...
Characters: harnessimp.
Objects:   .
Door: 2.  To: 4151.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1174: `Harnessimp: goto 4151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small passage [Room 4151]
  You are in a small passage, to the north you see a hole, and to
the south you see a large tunnel. The air is damp in this area.
A large ugly troll is here mumbling something.

<<20>>
```

</details>

### Step 1175: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small passage [Room 4151]
  You are in a small passage, to the north you see a hole, and to
the south you see a large tunnel. The air is damp in this area.
A large ugly troll is here mumbling something.

<<20>>
```

</details>

### Step 1176: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4151:
North - Too dark to tell (room 4150)
South - Too dark to tell (room 4156)
West  - Too dark to tell (room 4155)

<<20>>
```

</details>

### Step 1177: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The small passage'
Area: 'Moria'
Vnum: 4151  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small passage, to the north you see a hole, and to
the south you see a large tunnel. The air is damp in this area.
Characters: harnessimp troll.
Objects:   .
Door: 0.  To: 4150.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4156.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4155.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1178: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He looks quite mean.  Don't mess with him.
The troll is in excellent condition.

The troll is using:
<wielded>           an iron-shod staff

<<20>>
```

</details>

### Step 1179: `Harnessimp: stat mob troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: troll
Vnum: 4156  Format: new  Race: troll  Group: 0  Sex: male  Room: 4151
Count: 1  Killed: 0
Str: 19(19)  Int: 13(13)  Wis: 14(14)  Dex: 14(14)  Con: 17(17)
Hp: 223/223  Mana: 135/135  Move: 100/100  Practices: 0
Lv: 14  Class: mobile  Align: -700  Gold: 7  Silver: 307  Exp: 0
Armor: pierce: -12  bash: -32  slash: -12  magic: 38
Hit: 6  Dam: 9  Saves: 0  Size: huge  Position: standing  Wimpy: 0
Damage: 3d4  Message:  claw
Fighting: (none)
Carry number: 1  Carry weight: 9
Act: npc sentinel scavenger aggressive warrior
Comm: no_shout no_tell no_channels
Offense: bash berserk disarm crush assist_race
Resist: charm blunt
Vulnerable: magic fire acid
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes claws fangs
Affected by detect_hidden infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the troll
Long  description: A large ugly troll is here mumbling something.

<<20>>
```

</details>

### Step 1180: `Harnessimp: goto 4152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4152]
  You suddenly feel that the tunnel leads down.

<<20>>
```

</details>

### Step 1181: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tunnel [Room 4152]
  You suddenly feel that the tunnel leads down.

<<20>>
```

</details>

### Step 1182: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4152:
East  - Too dark to tell (room 4104)
South - Too dark to tell (room 4153)

<<20>>
```

</details>

### Step 1183: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The tunnel'
Area: 'Moria'
Vnum: 4152  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You suddenly feel that the tunnel leads down.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4104.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4153.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1184: `Harnessimp: goto 4153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4153]
  You are in a large tunnel leading from the south to the east. The
air is damp in the area.
A 'small' troll is here happily dancing.  Trala-la-la.  La-la.

<<20>>
```

</details>

### Step 1185: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4153]
  You are in a large tunnel leading from the south to the east. The
air is damp in the area.
A 'small' troll is here happily dancing.  Trala-la-la.  La-la.

<<20>>
```

</details>

### Step 1186: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4153:
North - Too dark to tell (room 4152)
East  - Too dark to tell (room 4154)
South - Too dark to tell (room 4157)

<<20>>
```

</details>

### Step 1187: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The large tunnel'
Area: 'Moria'
Vnum: 4153  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a large tunnel leading from the south to the east. The
air is damp in the area.
Characters: harnessimp troll.
Objects:   .
Door: 0.  To: 4152.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4154.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4157.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1188: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is so happy, you are disgusted.  Kill him now!
The small troll is in excellent condition.

<<20>>
```

</details>

### Step 1189: `Harnessimp: stat mob troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: troll
Vnum: 4159  Format: new  Race: troll  Group: 0  Sex: male  Room: 4153
Count: 2  Killed: 0
Str: 17(17)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 100/100  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -300  Gold: 0  Silver: 139  Exp: 0
Armor: pierce: 30  bash: 10  slash: 30  magic: 60
Hit: 4  Dam: 5  Saves: 0  Size: large  Position: standing  Wimpy: 0
Damage: 2d5  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: berserk disarm kick_dirt assist_race
Resist: charm blunt
Vulnerable: fire acid
Form: poison sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes claws fangs
Affected by detect_hidden infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the small troll
Long  description: A 'small' troll is here happily dancing.  Trala-la-la.  La-la.

<<20>>
```

</details>

### Step 1190: `Harnessimp: goto 4154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4154]
  You are in a large east-west leading tunnel, the air is damp and
the floor is wet.

<<20>>
```

</details>

### Step 1191: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4154]
  You are in a large east-west leading tunnel, the air is damp and
the floor is wet.

<<20>>
```

</details>

### Step 1192: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4154:
East  - Too dark to tell (room 4155)
West  - Too dark to tell (room 4153)

<<20>>
```

</details>

### Step 1193: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The large tunnel'
Area: 'Moria'
Vnum: 4154  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a large east-west leading tunnel, the air is damp and
the floor is wet.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 4155.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4153.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1194: `Harnessimp: goto 4155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4155]
  You are in a large tunnel, the tunnel leads west, and to the east
you notice a long tunnel. The air is damp in this area.
A green bat flies from wall to wall leaving an awful smell.
A blue bat flies in circles while electrical charges arc here and there.

<<20>>
```

</details>

### Step 1195: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The large tunnel [Room 4155]
  You are in a large tunnel, the tunnel leads west, and to the east
you notice a long tunnel. The air is damp in this area.
A green bat flies from wall to wall leaving an awful smell.
A blue bat flies in circles while electrical charges arc here and there.

<<20>>
```

</details>

### Step 1196: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4155:
East  - Too dark to tell (room 4151)
West  - Too dark to tell (room 4154)

<<20>>
```

</details>

### Step 1197: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The large tunnel'
Area: 'Moria'
Vnum: 4155  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a large tunnel, the tunnel leads west, and to the east
you notice a long tunnel. The air is damp in this area.
Characters: harnessimp bat bat.
Objects:   .
Door: 1.  To: 4151.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4154.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1198: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Whew!  What a stinker!
The green bat is in excellent condition.

<<20>>
```

</details>

### Step 1199: `Harnessimp: stat mob bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: bat green
Vnum: 4152  Format: new  Race: bat  Group: 0  Sex: male  Room: 4155
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 11(11)
Hp: 88/88  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d9  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Immune: poison
Vulnerable: light
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes wings
Affected by flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the green bat
Long  description: A green bat flies from wall to wall leaving an awful smell.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 1200: `Harnessimp: goto 4156`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4156]
  You are standing in a long north-south tunnel.

<<20>>
```

</details>

### Step 1201: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The long tunnel [Room 4156]
  You are standing in a long north-south tunnel.

<<20>>
```

</details>

### Step 1202: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4156:
North - Too dark to tell (room 4151)
South - Too dark to tell (room 4160)

<<20>>
```

</details>

### Step 1203: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The long tunnel'
Area: 'Moria'
Vnum: 4156  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in a long north-south tunnel.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4151.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4160.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1204: `Harnessimp: goto 4157`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The wet tunnel [Room 4157]
  You are in a wet, north-south leading tunnel, the floor is
partly covered by water.
A black bat flies from wall to wall leaving something hissing behind.
A red bat hangs upside down from the ceiling, glowing.

<<20>>
```

</details>

### Step 1205: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The wet tunnel [Room 4157]
  You are in a wet, north-south leading tunnel, the floor is
partly covered by water.
A black bat flies from wall to wall leaving something hissing behind.
A red bat hangs upside down from the ceiling, glowing.

<<20>>
```

</details>

### Step 1206: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4157:
North - Too dark to tell (room 4153)
East  - Too dark to tell (room 4158)
South - Too dark to tell (room 4161)

<<20>>
```

</details>

### Step 1207: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The wet tunnel'
Area: 'Moria'
Vnum: 4157  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a wet, north-south leading tunnel, the floor is
partly covered by water.
Characters: harnessimp bat bat.
Objects:   .
Door: 0.  To: 4153.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4158.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4161.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1208: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Amazing!  This bat is grooming itself with acid!
The black bat is in excellent condition.

<<20>>
```

</details>

### Step 1209: `Harnessimp: stat mob bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: bat black
Vnum: 4154  Format: new  Race: bat  Group: 0  Sex: male  Room: 4157
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 11(11)
Hp: 76/76  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d9  Message:  acidic bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Immune: acid
Vulnerable: light
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes wings
Affected by flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the black bat
Long  description: A black bat flies from wall to wall leaving something hissing behind.
Mobile has special procedure spec_breath_acid.

<<20>>
```

</details>

### Step 1210: `Harnessimp: goto 4158`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small maze [Room 4158]
  You are in a small maze, exits leads off to the east,  south
and west. The floor is partly covered by water.
(Invis) (Hide) A sneaky thief appears and disappears within the shadows.

<<20>>
```

</details>

### Step 1211: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small maze [Room 4158]
  You are in a small maze, exits leads off to the east,  south
and west. The floor is partly covered by water.
(Invis) (Hide) A sneaky thief appears and disappears within the shadows.

<<20>>
```

</details>

### Step 1212: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4158:
East  - Too dark to tell (room 4159)
South - Too dark to tell (room 4162)
West  - Too dark to tell (room 4157)

<<20>>
```

</details>

### Step 1213: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The small maze'
Area: 'Moria'
Vnum: 4158  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small maze, exits leads off to the east,  south
and west. The floor is partly covered by water.
Characters: harnessimp thief.
Objects:   .
Door: 1.  To: 4159.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4162.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4157.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1214: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He definitely knows what he's doing.  Trust him.
The thief is in excellent condition.

The thief is using:
<wielded>           a light silver dagger

<<20>>
```

</details>

### Step 1215: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: thief
Vnum: 4155  Format: new  Race: human  Group: 0  Sex: male  Room: 4158
Count: 1  Killed: 0
Str: 14(14)  Int: 15(15)  Wis: 13(13)  Dex: 17(17)  Con: 14(14)
Hp: 157/157  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 400  Gold: 3  Silver: 142  Exp: 0
Armor: pierce: -1  bash: -21  slash: -21  magic: 39
Hit: 3  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  punch
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area thief
Comm: no_shout no_tell no_channels
Offense: backstab dodge kick_dirt trip assist_align assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by invisible hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the thief
Long  description: A sneaky thief appears and disappears within the shadows.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 1216: `Harnessimp: goto 4159`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The small maze [Room 4159]
  You are in a small maze, exits leads off only to the south
and west. The air is damp in this maze.
A green bat flies from wall to wall leaving an awful smell.
A red bat hangs upside down from the ceiling, glowing.

<<20>>
```

</details>

### Step 1217: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The small maze [Room 4159]
  You are in a small maze, exits leads off only to the south
and west. The air is damp in this maze.
A green bat flies from wall to wall leaving an awful smell.
A red bat hangs upside down from the ceiling, glowing.

<<20>>
```

</details>

### Step 1218: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4159:
South - Too dark to tell (room 4163)
West  - Too dark to tell (room 4158)

<<20>>
```

</details>

### Step 1219: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The small maze'
Area: 'Moria'
Vnum: 4159  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small maze, exits leads off only to the south
and west. The air is damp in this maze.
Characters: harnessimp bat bat.
Objects:   .
Door: 2.  To: 4163.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4158.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1220: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Whew!  What a stinker!
The green bat is in excellent condition.

<<20>>
```

</details>

### Step 1221: `Harnessimp: stat mob bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: bat green
Vnum: 4152  Format: new  Race: bat  Group: 0  Sex: female  Room: 4159
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 11(11)
Hp: 79/79  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d9  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Immune: poison
Vulnerable: light
Form: poison animal mammal
Parts: head legs heart brains guts feet ears eyes wings
Affected by flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the green bat
Long  description: A green bat flies from wall to wall leaving an awful smell.
Mobile has special procedure spec_breath_gas.

<<20>>
```

</details>

### Step 1222: `Harnessimp: goto 4160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the tunnel at the inscription [Room 4160]
  You are in a north-south leading tunnel, the air is damp. On
the wall there is an inscription.
A large orc growls in your face.

<<20>>
```

</details>

### Step 1223: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the tunnel at the inscription [Room 4160]
  You are in a north-south leading tunnel, the air is damp. On
the wall there is an inscription.
A large orc growls in your face.

<<20>>
```

</details>

### Step 1224: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4160:
North - Too dark to tell (room 4156)
South - Too dark to tell (room 4164)

<<20>>
```

</details>

### Step 1225: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'In the tunnel at the inscription'
Area: 'Moria'
Vnum: 4160  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel, the air is damp. On
the wall there is an inscription.
Extra description keywords: 'inscription'.
Characters: harnessimp orc.
Objects:   .
Door: 0.  To: 4156.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4164.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1226: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He is just looking for a fight isn't he?
The orc is in excellent condition.

The orc is using:
<worn on torso>     a scale mail jacket
<wielded>           a broad sword

<<20>>
```

</details>

### Step 1227: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4160  Format: new  Race: orc  Group: 0  Sex: male  Room: 4160
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 107/107  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -200  Gold: 1  Silver: 79  Exp: 0
Armor: pierce: 11  bash: 8  slash: -2  magic: 50
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 3  Carry weight: 25
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt trip assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: A large orc growls in your face.

<<20>>
```

</details>

### Step 1228: `Harnessimp: goto 4161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wet tunnel [Room 4161]
  You are in a north-south leading tunnel.  The floor is fully
covered by water.
A large orc growls in your face.

<<20>>
```

</details>

### Step 1229: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wet tunnel [Room 4161]
  You are in a north-south leading tunnel.  The floor is fully
covered by water.
A large orc growls in your face.

<<20>>
```

</details>

### Step 1230: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4161:
North - Too dark to tell (room 4157)
South - Too dark to tell (room 4165)

<<20>>
```

</details>

### Step 1231: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The wet tunnel'
Area: 'Moria'
Vnum: 4161  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel.  The floor is fully
covered by water.
Characters: harnessimp orc.
Objects:   .
Door: 0.  To: 4157.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4165.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1232: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He is just looking for a fight isn't he?
The orc is in excellent condition.

The orc is using:
<worn on torso>     a chain mail shirt
<wielded>           a battle axe

<<20>>
```

</details>

### Step 1233: `Harnessimp: stat mob orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: orc
Vnum: 4160  Format: new  Race: orc  Group: 0  Sex: female  Room: 4161
Count: 2  Killed: 0
Str: 16(16)  Int: 12(12)  Wis: 13(13)  Dex: 13(13)  Con: 15(15)
Hp: 118/118  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -200  Gold: 1  Silver: 93  Exp: 0
Armor: pierce: 5  bash: 8  slash: -5  magic: 50
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 2  Carry weight: 27
Act: npc scavenger aggressive stay_area warrior
Comm: no_shout no_tell no_channels
Offense: bash kick_dirt trip assist_race
Resist: disease
Vulnerable: light
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the orc
Long  description: A large orc growls in your face.

<<20>>
```

</details>

### Step 1234: `Harnessimp: goto 4162`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small maze [Room 4162]
  You are in a small maze. The floor is mainly covered by
water, exits leads north, east and south.
A brown snake hisses at you.

<<20>>
```

</details>

### Step 1235: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small maze [Room 4162]
  You are in a small maze. The floor is mainly covered by
water, exits leads north, east and south.
A brown snake hisses at you.

<<20>>
```

</details>

### Step 1236: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4162:
North - Too dark to tell (room 4158)
East  - Too dark to tell (room 4163)
South - Too dark to tell (room 4166)

<<20>>
```

</details>

### Step 1237: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The small maze'
Area: 'Moria'
Vnum: 4162  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small maze. The floor is mainly covered by
water, exits leads north, east and south.
Characters: harnessimp snake.
Objects:   .
Door: 0.  To: 4158.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4163.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4166.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1238: `Harnessimp: look snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sickly brown as it is, you know what it really wants is you
for dinner.
The snake is in excellent condition.

<<20>>
```

</details>

### Step 1239: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: snake
Vnum: 4158  Format: new  Race: snake  Group: 0  Sex: female  Room: 4162
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 111/111  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 30  slash: 30  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: fighting  Wimpy: 0
Damage: 1d12  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive no_align
Comm: no_shout no_tell no_channels
Offense: dodge fade trip assist_race
Resist: blunt piercing poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the snake
Long  description: A brown snake hisses at you.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1240: `Harnessimp: goto 4163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The small maze [Room 4163]
  You are in a small maze, where the air is damp. Exits
leads to the north and east.

<<20>>
```

</details>

### Step 1241: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The small maze [Room 4163]
  You are in a small maze, where the air is damp. Exits
leads to the north and east.

<<20>>
```

</details>

### Step 1242: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4163:
North - Too dark to tell (room 4159)
East  - Too dark to tell (room 4164)
West  - Too dark to tell (room 4162)

<<20>>
```

</details>

### Step 1243: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The small maze'
Area: 'Moria'
Vnum: 4163  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small maze, where the air is damp. Exits
leads to the north and east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4159.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4164.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4162.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1244: `Harnessimp: goto 4164`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The entrance to the small maze [Room 4164]
  You are in a north-south leading tunnel, and the air is damp.
To the west you see a small maze.
A black bat flies from wall to wall leaving something hissing behind.
A white bat rests on the ceiling.  You wonder where the cold is coming from.

<<20>>
```

</details>

### Step 1245: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The entrance to the small maze [Room 4164]
  You are in a north-south leading tunnel, and the air is damp.
To the west you see a small maze.
A black bat flies from wall to wall leaving something hissing behind.
A white bat rests on the ceiling.  You wonder where the cold is coming from.

<<20>>
```

</details>

### Step 1246: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4164:
North - Too dark to tell (room 4160)
South - Too dark to tell (room 4168)
West  - Too dark to tell (room 4163)

<<20>>
```

</details>

### Step 1247: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The entrance to the small maze'
Area: 'Moria'
Vnum: 4164  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a north-south leading tunnel, and the air is damp.
To the west you see a small maze.
Characters: harnessimp bat bat.
Objects:   .
Door: 0.  To: 4160.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4168.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4163.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1248: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Amazing!  This bat is grooming itself with acid!
The black bat is in excellent condition.

<<20>>
```

</details>

### Step 1249: `Harnessimp: stat mob bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: bat black
Vnum: 4154  Format: new  Race: bat  Group: 0  Sex: male  Room: 4164
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 11(11)
Hp: 93/93  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d9  Message:  acidic bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Immune: acid
Vulnerable: light
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes wings
Affected by flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the black bat
Long  description: A black bat flies from wall to wall leaving something hissing behind.
Mobile has special procedure spec_breath_acid.

<<20>>
```

</details>

### Step 1250: `Harnessimp: goto 4165`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
In the water [Room 4165]
  You are standing in water, the tunnel continues both to the
north and south.

<<20>>
```

</details>

### Step 1251: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
In the water [Room 4165]
  You are standing in water, the tunnel continues both to the
north and south.

<<20>>
```

</details>

### Step 1252: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4165:
North - Too dark to tell (room 4161)
South - Too dark to tell (room 4169)

<<20>>
```

</details>

### Step 1253: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'In the water'
Area: 'Moria'
Vnum: 4165  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in water, the tunnel continues both to the
north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4161.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4169.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1254: `Harnessimp: goto 4166`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wet maze [Room 4166]
  You are in a part of the maze where the floor is fully covered
by water. The maze continues to the north, east and south.

<<20>>
```

</details>

### Step 1255: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wet maze [Room 4166]
  You are in a part of the maze where the floor is fully covered
by water. The maze continues to the north, east and south.

<<20>>
```

</details>

### Step 1256: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4166:
North - Too dark to tell (room 4162)
East  - Too dark to tell (room 4167)
South - Too dark to tell (room 4170)

<<20>>
```

</details>

### Step 1257: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The wet maze'
Area: 'Moria'
Vnum: 4166  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a part of the maze where the floor is fully covered
by water. The maze continues to the north, east and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4162.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4167.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4170.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1258: `Harnessimp: goto 4167`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The wet maze [Room 4167]
  You are in a small maze, the floor is covered by water, the
maze continues east, west and south.
A 'small' troll is here happily dancing.  Trala-la-la.  La-la.
A small man is here researching magical incantations.

<<20>>
```

</details>

### Step 1259: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The wet maze [Room 4167]
  You are in a small maze, the floor is covered by water, the
maze continues east, west and south.
A 'small' troll is here happily dancing.  Trala-la-la.  La-la.
A small man is here researching magical incantations.

<<20>>
```

</details>

### Step 1260: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4167:
East  - Too dark to tell (room 4168)
South - Too dark to tell (room 4171)
West  - Too dark to tell (room 4166)

<<20>>
```

</details>

### Step 1261: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The wet maze'
Area: 'Moria'
Vnum: 4167  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a small maze, the floor is covered by water, the
maze continues east, west and south.
Characters: harnessimp troll mage.
Objects:   .
Door: 1.  To: 4168.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 4171.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4166.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1262: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
His little head is buried into his magic books.  He'd be very
angry should you bother his studies.
The Mage is in excellent condition.

The Mage is using:
<wielded>           a standard issue dagger

<<20>>
```

</details>

### Step 1263: `Harnessimp: stat mob mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: mage
Vnum: 4157  Format: new  Race: human  Group: 0  Sex: male  Room: 4167
Count: 2  Killed: 0
Str: 12(12)  Int: 16(16)  Wis: 13(13)  Dex: 14(14)  Con: 13(13)
Hp: 122/122  Mana: 167/167  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -200  Gold: 2  Silver: 50  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 20
Hit: 1  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  beating
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area mage
Comm: no_shout no_tell no_channels
Offense: assist_align assist_vnum
Resist: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the Mage
Long  description: A small man is here researching magical incantations.
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 1264: `Harnessimp: goto 4168`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The end of the tunnel [Room 4168]
  The tunnel suddenly stops here, only exit is to the west.
The air is damp here.
A small man is here researching magical incantations.

<<20>>
```

</details>

### Step 1265: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The end of the tunnel [Room 4168]
  The tunnel suddenly stops here, only exit is to the west.
The air is damp here.
A small man is here researching magical incantations.

<<20>>
```

</details>

### Step 1266: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4168:
North - Too dark to tell (room 4164)
West  - Too dark to tell (room 4167)

<<20>>
```

</details>

### Step 1267: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The end of the tunnel'
Area: 'Moria'
Vnum: 4168  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel suddenly stops here, only exit is to the west.
The air is damp here.
Characters: harnessimp mage.
Objects:   .
Door: 0.  To: 4164.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4167.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1268: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1269: `Harnessimp: stat mob troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle medium troll
Vnum: 2808  Format: new  Race: human  Group: 0  Sex: male  Room: 2803
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 103/103  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -500  Gold: 0  Silver: 90  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the medium troll
Long  description: A troll is wandering around, attending to his duties.

<<20>>
```

</details>

### Step 1270: `Harnessimp: goto 4169`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
In the water [Room 4169]
  You are standing in the water, exits leads both north and east.
A brown snake hisses at you.

<<20>>
```

</details>

### Step 1271: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
In the water [Room 4169]
  You are standing in the water, exits leads both north and east.
A brown snake hisses at you.

<<20>>
```

</details>

### Step 1272: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4169:
North - Too dark to tell (room 4165)
East  - Too dark to tell (room 4170)

<<20>>
```

</details>

### Step 1273: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'In the water'
Area: 'Moria'
Vnum: 4169  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in the water, exits leads both north and east.
Characters: harnessimp snake.
Objects:   .
Door: 0.  To: 4165.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4170.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1274: `Harnessimp: look snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sickly brown as it is, you know what it really wants is you
for dinner.
The snake is in excellent condition.

<<20>>
```

</details>

### Step 1275: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: snake
Vnum: 4158  Format: new  Race: snake  Group: 0  Sex: female  Room: 4169
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 117/117  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 30  slash: 30  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: fighting  Wimpy: 0
Damage: 1d12  Message:  bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive no_align
Comm: no_shout no_tell no_channels
Offense: dodge fade trip assist_race
Resist: blunt piercing poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the snake
Long  description: A brown snake hisses at you.
Mobile has special procedure spec_poison.

<<20>>
```

</details>

### Step 1276: `Harnessimp: goto 4170`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the water [Room 4170]
  You are standing in the water, it continues east and west.
A white bat rests on the ceiling.  You wonder where the cold is coming from.
A blue bat flies in circles while electrical charges arc here and there.

<<20>>
```

</details>

### Step 1277: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
In the water [Room 4170]
  You are standing in the water, it continues east and west.
A white bat rests on the ceiling.  You wonder where the cold is coming from.
A blue bat flies in circles while electrical charges arc here and there.

<<20>>
```

</details>

### Step 1278: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4170:
North - Too dark to tell (room 4166)
East  - Too dark to tell (room 4172)
West  - Too dark to tell (room 4169)

<<20>>
```

</details>

### Step 1279: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'In the water'
Area: 'Moria'
Vnum: 4170  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in the water, it continues east and west.
Characters: harnessimp bat bat.
Objects:   .
Door: 0.  To: 4166.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 4172.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 4169.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1280: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Brrr!  You almost can't distinguish this bat from an ice cube.
The white bat is in excellent condition.

<<20>>
```

</details>

### Step 1281: `Harnessimp: stat mob bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: bat white
Vnum: 4153  Format: new  Race: bat  Group: 0  Sex: male  Room: 4170
Count: 2  Killed: 0
Str: 10(10)  Int: 12(12)  Wis: 12(12)  Dex: 14(14)  Con: 11(11)
Hp: 84/84  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -100  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 60
Hit: 1  Dam: 1  Saves: 0  Size: tiny  Position: standing  Wimpy: 0
Damage: 1d9  Message:  freezing bite
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: dodge fast assist_race
Immune: cold
Vulnerable: fire light
Form: edible animal mammal
Parts: head legs heart brains guts feet ears eyes wings
Affected by flying dark_vision
Master: (none)  Leader: (none)  Pet: (none)
Short description: the white bat
Long  description: A white bat rests on the ceiling.  You wonder where the cold is coming from.
Mobile has special procedure spec_breath_frost.

<<20>>
```

</details>

### Step 1282: `Harnessimp: goto 4171`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
End of maze [Room 4171]
  You are at the end of the small maze which continues north.
Above you a hole leads up.

<<20>>
```

</details>

### Step 1283: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
End of maze [Room 4171]
  You are at the end of the small maze which continues north.
Above you a hole leads up.

<<20>>
```

</details>

### Step 1284: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4171:
North - Too dark to tell (room 4167)
Up    - Too dark to tell (room 4074)

<<20>>
```

</details>

### Step 1285: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'End of maze'
Area: 'Moria'
Vnum: 4171  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
You are at the end of the small maze which continues north.
Above you a hole leads up.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 4167.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 4074.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1286: `Harnessimp: goto 4172`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
At the sand bar [Room 4172]
  You are on a little sand bar in the water.

<<20>>
```

</details>

### Step 1287: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
At the sand bar [Room 4172]
  You are on a little sand bar in the water.

<<20>>
```

</details>

### Step 1288: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 4172:
West  - Too dark to tell (room 4170)

<<20>>
```

</details>

### Step 1289: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'At the sand bar'
Area: 'Moria'
Vnum: 4172  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a little sand bar in the water.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 4170.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1290: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6701, port 6701.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1291: `final drain`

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

- **No DRIFT START.** 4 rngcheck steps, and stock and port agree in every one.
- **Coverage.** 232 rooms in 3 areas (mirror.are, mobfact.are, moria.are), in area.lst order, with a reseed before each area: goto, look, exits, stat room. Then each mob that an 'M' reset puts in the room gets `look` (its 'E' equipment) and `stat mob` (its rolled stats, carry count and weight); a shop keeper's room gets `list` (its 'G' wares); a container that an 'O' reset puts there gets `look in`. The rngcheck after each area counts every draw of the visit, ticks and area resets included.
- A reset mob that has wandered off, or died, gives the same "not here" line on both servers (6 such lines per server).
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** The run uses the round-4 runner (bd43239). It compares every pass that brought output and the pass at which each socket closed, for every player and step. The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches. On the round-3 runner (42f63a0) the report was the same apart from its Port line.
- 1291 steps, 1368 passes on each server.
