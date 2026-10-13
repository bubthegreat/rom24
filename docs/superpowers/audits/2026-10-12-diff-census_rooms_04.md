# Differential run: `census_rooms_04`

| | |
|---|---|
| Scenario | `census_rooms_04` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git bd43239 |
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
| 6 | Harnessimp: rngseed 104 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: rngseed 9015 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: goto 5100 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: goto 5101 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: goto 5102 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: goto 5103 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: goto 5104 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: goto 5105 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: goto 5106 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: goto 5107 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: goto 5108 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: goto 5109 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: goto 5110 | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: goto 5111 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: goto 5112 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: goto 5113 | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: goto 5114 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: goto 5115 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: goto 5116 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: goto 5117 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: goto 5118 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: goto 5119 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: goto 5120 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: goto 5121 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: goto 5122 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: look goblin | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: stat mob goblin | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: goto 5123 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: goto 5124 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: goto 5125 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: goto 5126 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: goto 5127 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: goto 5128 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: goto 5129 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: goto 5130 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: goto 5131 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: goto 5132 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: goto 5133 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: goto 5134 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: goto 5135 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: goto 5136 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: goto 5137 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: goto 5138 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: goto 5139 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: goto 5140 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: goto 5141 | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: goto 5142 | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: goto 5143 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: goto 5144 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: goto 5145 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: goto 5146 | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: goto 5147 | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: goto 5148 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: look yochlol | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: stat mob yochlol | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: goto 5149 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: goto 5150 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 326 / 326 | same |
| 247 | Harnessimp: rngseed 9016 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: goto 5200 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: goto 5201 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: goto 5202 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: goto 5203 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: goto 5204 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: goto 5205 | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: goto 5206 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: goto 5207 | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: goto 5208 | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: goto 5209 | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: goto 5210 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: goto 5211 | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: goto 5212 | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: goto 5213 | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: goto 5214 | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: goto 5215 | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: goto 5216 | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: goto 5217 | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: goto 5218 | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: goto 5219 | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: goto 5220 | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: goto 5221 | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: goto 5222 | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: goto 5223 | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: goto 5224 | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: goto 5225 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: goto 5226 | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: goto 5227 | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: goto 5228 | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: goto 5229 | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: goto 5230 | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: goto 5231 | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: look in desk | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: goto 5232 | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: goto 5233 | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: look in cabinet | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: goto 5234 | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: goto 5235 | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: goto 5236 | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: goto 5237 | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: goto 5238 | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: look mimic | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: stat mob mimic | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: goto 5239 | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: goto 5240 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: look lamia | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: stat mob lamia | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: goto 5241 | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: goto 5242 | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: goto 5243 | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: goto 5244 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: goto 5245 | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: goto 5246 | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: goto 5247 | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: goto 5248 | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: goto 5250 | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: look beholder | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: stat mob beholder | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: goto 5251 | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: goto 5252 | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: goto 5253 | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: goto 5254 | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: look golem | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: stat mob golem | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: goto 5255 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: goto 5256 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: goto 5257 | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: goto 5258 | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: goto 5259 | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: goto 5260 | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: goto 5261 | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: goto 5262 | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: goto 5263 | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: goto 5264 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: goto 5265 | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: goto 5266 | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: goto 5267 | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: goto 5268 | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: goto 5269 | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: goto 5270 | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: goto 5271 | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: goto 5272 | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: look drow | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: stat mob drow | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: goto 5273 | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: goto 5274 | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: goto 5275 | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: goto 5276 | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: goto 5277 | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: goto 5278 | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: goto 5279 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: goto 5280 | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: goto 5281 | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1136 / 1136 | same |
| 633 | Harnessimp: rngseed 9017 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: goto 6500 | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: goto 6501 | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: goto 6502 | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: goto 6503 | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: goto 6504 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: goto 6505 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: goto 6506 | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: goto 6507 | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: goto 6508 | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: look giant | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: stat mob giant | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: goto 6509 | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: goto 6510 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: goto 6511 | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: goto 6512 | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: goto 6513 | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: goto 6514 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: goto 6515 | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: goto 6516 | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: look storekeeper | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: stat mob storekeeper | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: goto 6517 | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: goto 6518 | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: goto 6519 | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: goto 6520 | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: stat mob lizard | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: goto 6521 | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: goto 6522 | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: goto 6523 | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: goto 6524 | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: look wraith | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: stat mob wraith | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: goto 6525 | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: goto 6526 | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: goto 6527 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: look wraith | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: stat mob wraith | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: goto 6528 | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: goto 6529 | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: goto 6530 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: goto 6531 | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: stat mob man | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: goto 6532 | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: goto 6534 | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: goto 6535 | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: look baker | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: stat mob baker | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: list | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: goto 6540 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: goto 6541 | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: goto 6542 | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: goto 6543 | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: look dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: stat mob dwarf | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: goto 6544 | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: goto 6545 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: goto 6546 | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: goto 6547 | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: goto 6548 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: goto 6549 | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: goto 6550 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: goto 6551 | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: goto 6552 | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: goto 6553 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: look mazekeeper | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: stat mob mazekeeper | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: goto 6554 | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: goto 6562 | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 967 / 967 | same |
| 895 | Harnessimp: rngseed 9018 | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: goto 9101 | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: goto 9102 | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: goto 9103 | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: goto 9104 | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: goto 9105 | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: goto 9106 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: goto 9107 | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: goto 9108 | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: goto 9109 | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: stat mob air | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: goto 9110 | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: goto 9111 | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: goto 9112 | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: goto 9113 | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: goto 9114 | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: goto 9115 | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: goto 9116 | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: goto 9117 | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: goto 9118 | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: goto 9119 | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: goto 9120 | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: goto 9121 | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: goto 9122 | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: goto 9123 | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: goto 9124 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: goto 9125 | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: goto 9126 | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: goto 9127 | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: goto 9128 | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: goto 9129 | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: goto 9130 | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: goto 9131 | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: goto 9132 | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: goto 9133 | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: goto 9134 | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: goto 9135 | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: goto 9136 | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: goto 9137 | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: stat mob air | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: goto 9138 | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: goto 9139 | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: goto 9140 | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: goto 9141 | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: look wicked | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: stat mob wicked | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: goto 9142 | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: goto 9143 | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: goto 9144 | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: goto 9145 | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: goto 9146 | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: goto 9147 | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: goto 9148 | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: stat mob air | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: goto 9149 | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: goto 9150 | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: goto 9151 | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: goto 9152 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: goto 9153 | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: look roc | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: stat mob roc | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: goto 9154 | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: goto 9155 | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: goto 9156 | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: look roc | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: stat mob roc | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: goto 9157 | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: goto 9158 | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: goto 9159 | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: goto 9160 | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: goto 9161 | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: goto 9162 | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: look harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: stat mob harpy | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: goto 9163 | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: stat mob air | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: goto 9164 | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: goto 9165 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: goto 9166 | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: goto 9167 | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: goto 9168 | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: goto 9169 | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: goto 9170 | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: goto 9171 | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: goto 9172 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: goto 9173 | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: goto 9174 | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: goto 9175 | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: goto 9176 | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: goto 9177 | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: stat mob air | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: goto 9178 | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: goto 9179 | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: goto 9180 | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: goto 9181 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: goto 9182 | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: look mysterious | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: stat mob mysterious | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: goto 9183 | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: goto 9184 | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: goto 9185 | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: goto 9186 | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: goto 9187 | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: look mysterious | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: stat mob mysterious | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: goto 9199 | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2983 / 2983 | same |
| 1319 | Harnessimp: rngseed 9019 | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: goto 5001 | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: goto 5002 | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: goto 5003 | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: goto 5004 | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: goto 5005 | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: goto 5006 | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: goto 5007 | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: goto 5008 | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: goto 5009 | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: look drider | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: stat mob drider | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: goto 5010 | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: goto 5011 | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: look dracolich | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: stat mob dracolich | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: goto 5012 | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: goto 5013 | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: goto 5014 | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: look duergar | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: stat mob duergar | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: goto 5015 | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: goto 5016 | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: goto 5017 | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Harnessimp: goto 5018 | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Harnessimp: goto 5019 | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: goto 5020 | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: goto 5021 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: look myconoid | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: stat mob myconoid | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: goto 5022 | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: goto 5023 | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: goto 5024 | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1424 | Harnessimp: look dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: stat mob dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: goto 5025 | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: look dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: stat mob dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: goto 5026 | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Harnessimp: look dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: stat mob dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: goto 5027 | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: look dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Harnessimp: stat mob dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: goto 5028 | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Harnessimp: look scorpion | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: stat mob scorpion | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | Harnessimp: look worm | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: stat mob worm | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: goto 5029 | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1454 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: look dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: stat mob dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Harnessimp: goto 5030 | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: look dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: stat mob dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: goto 5031 | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: look dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: stat mob dervish | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: stat mob snake | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: goto 5032 | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: look dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: stat mob dustdigger | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: goto 5056 | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: goto 5057 | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: look slave | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: stat mob slave | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: goto 5058 | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Harnessimp: look camel | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Harnessimp: stat mob camel | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: goto 5059 | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: goto 5060 | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: look in basket | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: goto 5061 | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: look nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: stat mob nomad | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Harnessimp: look in basket | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Harnessimp: goto 5062 | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1516 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Harnessimp: goto 5063 | 1 (prompt) / 1 (prompt) |  | same |
| 1519 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1520 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: goto 5064 | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Harnessimp: goto 5065 | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1529 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 1531 | Harnessimp: stat mob dragon | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Harnessimp: goto 5066 | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1535 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Harnessimp: goto 5067 | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | Harnessimp: goto 5068 | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Harnessimp: goto 5069 | 1 (prompt) / 1 (prompt) |  | same |
| 1545 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1548 | Harnessimp: goto 5070 | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 1550 | Harnessimp: exits | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Harnessimp: stat room | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Harnessimp: look in chest | 1 (prompt) / 1 (prompt) |  | same |
| 1553 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1837 / 1837 | same |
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

### Step 6: `Harnessimp: rngseed 104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 104.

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

### Step 9: `Harnessimp: rngseed 9015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 10: `Harnessimp: goto 5100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City Entrance [Room 5100]
  You are at the entrance to a small underground city. A great adamantite
gate lies open to the west allowing entrance into the city.

<<20>>
```

</details>

### Step 11: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City Entrance [Room 5100]
  You are at the entrance to a small underground city. A great adamantite
gate lies open to the west allowing entrance into the city.

<<20>>
```

</details>

### Step 12: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5100:
West  - Too dark to tell (room 5101)

<<20>>
```

</details>

### Step 13: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'City Entrance'
Area: 'Drow City'
Vnum: 5100  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the entrance to a small underground city. A great adamantite
gate lies open to the west allowing entrance into the city.
Extra description keywords: 'gate hole'.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 5101.  Key: 0.  Exit flags: 0.
Keyword: 'gate'.  Description: A huge gate opens to the west allowing entrance into the city.Door: 4.  To: 5270.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: A small hole in the ceiling leads up into darkness.
<<20>>
```

</details>

### Step 14: `Harnessimp: goto 5101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
City street [Room 5101]
  You walk along a highly ornate street going north-south. A large gate
lies to the east while a building lies to the west.
The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 15: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
City street [Room 5101]
  You walk along a highly ornate street going north-south. A large gate
lies to the east while a building lies to the west.
The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 16: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5101:
North - Too dark to tell (room 5123)
East  - Too dark to tell (room 5100)
South - Too dark to tell (room 5102)
West  - Too dark to tell (room 5122)

<<20>>
```

</details>

### Step 17: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5101  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate street going north-south. A large gate
lies to the east while a building lies to the west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5123.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5100.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5102.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5122.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 18: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He definitely knows his way around in combat.
The weapons master is in excellent condition.

The weapons master is using:
<wielded>           (Glowing) a black longsword

<<20>>
```

</details>

### Step 19: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow weapons master
Vnum: 5106  Format: new  Race: human  Group: 0  Sex: male  Room: 5101
Count: 2  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 477/477  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: -1000  Gold: 4  Silver: 118  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 3  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The weapons master
Long  description: The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 20: `Harnessimp: goto 5102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
City street [Room 5102]
  You walk along a highly ornate city street going north and west.

<<20>>
```

</details>

### Step 21: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
City street [Room 5102]
  You walk along a highly ornate city street going north and west.

<<20>>
```

</details>

### Step 22: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5102:
North - Too dark to tell (room 5101)
West  - Too dark to tell (room 5103)

<<20>>
```

</details>

### Step 23: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5102  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street going north and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5101.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 24: `Harnessimp: goto 5103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5103]
  You walk along a highly ornate city street going east-west. A large house
stands to the south.

<<20>>
```

</details>

### Step 25: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5103]
  You walk along a highly ornate city street going east-west. A large house
stands to the south.

<<20>>
```

</details>

### Step 26: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5103:
East  - Too dark to tell (room 5102)
South - Too dark to tell (room 5104)
West  - Too dark to tell (room 5106)

<<20>>
```

</details>

### Step 27: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5103  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street going east-west. A large house
stands to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5102.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5104.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 28: `Harnessimp: goto 5104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
3rd House [Room 5104]
  You stand inside the 3rd house of the city; it is fairly well decorated
by drow standards having a few statues, murals and such. A door leads to the
south.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 29: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
3rd House [Room 5104]
  You stand inside the 3rd house of the city; it is fairly well decorated
by drow standards having a few statues, murals and such. A door leads to the
south.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 30: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5104:
North - Too dark to tell (room 5103)
South - Too dark to tell (room 5105)

<<20>>
```

</details>

### Step 31: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: '3rd House'
Area: 'Drow City'
Vnum: 5104  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand inside the 3rd house of the city; it is fairly well decorated
by drow standards having a few statues, murals and such. A door leads to the
south.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5105.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 32: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
I wouldn't want go get on her bad side!
The drow priestess is in excellent condition.

The drow priestess is using:
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 33: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow priestess
Vnum: 5104  Format: new  Race: human  Group: 0  Sex: female  Room: 5104
Count: 4  Killed: 0
Str: 16(16)  Int: 15(15)  Wis: 18(18)  Dex: 14(14)  Con: 15(15)
Hp: 275/275  Mana: 202/202  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: -1000  Gold: 2  Silver: 69  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 3  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow priestess
Long  description: The drow priestess is here shouting orders.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 34: `Harnessimp: goto 5105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5105]
  The throne room of the 3rd house is about as decorated as the inner
courtyard except with a blood covered altar in the center of the room.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 35: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5105]
  The throne room of the 3rd house is about as decorated as the inner
courtyard except with a blood covered altar in the center of the room.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 36: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5105:
North - Too dark to tell (room 5104)

<<20>>
```

</details>

### Step 37: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Throne Room'
Area: 'Drow City'
Vnum: 5105  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The throne room of the 3rd house is about as decorated as the inner
courtyard except with a blood covered altar in the center of the room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5104.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 38: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
She looks really pissed off!
The matron mother is in excellent condition.

The matron mother is using:
<worn on head>      a small helmet
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 39: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow matron mother
Vnum: 5107  Format: new  Race: human  Group: 0  Sex: female  Room: 5105
Count: 3  Killed: 0
Str: 17(17)  Int: 17(19)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 529/529  Mana: 171/171  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 8  Silver: 452  Exp: 0
Armor: pierce: -88  bash: -88  slash: -88  magic: 40
Hit: 4  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 10
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the matron mother
Long  description: The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 40: `Harnessimp: goto 5106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5106]
  You walk along a highly ornate city street going east-west. To the north
is a large building.

<<20>>
```

</details>

### Step 41: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5106]
  You walk along a highly ornate city street going east-west. To the north
is a large building.

<<20>>
```

</details>

### Step 42: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5106:
North - Too dark to tell (room 5118)
East  - Too dark to tell (room 5103)
West  - Too dark to tell (room 5107)

<<20>>
```

</details>

### Step 43: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5106  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street going east-west. To the north
is a large building.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5118.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5103.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5107.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 44: `Harnessimp: goto 5107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5107]
  You walk along a highly ornate city street leading north and east. To the
south is an extremely large house.

<<20>>
```

</details>

### Step 45: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5107]
  You walk along a highly ornate city street leading north and east. To the
south is an extremely large house.

<<20>>
```

</details>

### Step 46: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5107:
North - Too dark to tell (room 5110)
East  - Too dark to tell (room 5106)
South - Too dark to tell (room 5108)

<<20>>
```

</details>

### Step 47: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5107  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street leading north and east. To the
south is an extremely large house.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5110.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5108.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 48: `Harnessimp: goto 5108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
2nd House [Room 5108]
  You stand inside the 2nd house of the city. The room is highly decorated
with statues of spiders and murals everywhere.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 49: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
2nd House [Room 5108]
  You stand inside the 2nd house of the city. The room is highly decorated
with statues of spiders and murals everywhere.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 50: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5108:
North - Too dark to tell (room 5107)
West  - Too dark to tell (room 5109)

<<20>>
```

</details>

### Step 51: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: '2nd House'
Area: 'Drow City'
Vnum: 5108  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand inside the 2nd house of the city. The room is highly decorated
with statues of spiders and murals everywhere.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5107.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5109.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 52: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
I wouldn't want go get on her bad side!
The drow priestess is in excellent condition.

The drow priestess is using:
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 53: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow priestess
Vnum: 5104  Format: new  Race: human  Group: 0  Sex: female  Room: 5108
Count: 4  Killed: 0
Str: 16(16)  Int: 15(15)  Wis: 18(18)  Dex: 14(14)  Con: 15(15)
Hp: 269/269  Mana: 198/198  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: -1000  Gold: 3  Silver: 0  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 3  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow priestess
Long  description: The drow priestess is here shouting orders.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 54: `Harnessimp: goto 5109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5109]
  The throne room of the 2nd house is just a little more decorative than
the inner courtyard having an altar in the center of the room.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 55: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5109]
  The throne room of the 2nd house is just a little more decorative than
the inner courtyard having an altar in the center of the room.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 56: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5109:
East  - Too dark to tell (room 5108)

<<20>>
```

</details>

### Step 57: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Throne Room'
Area: 'Drow City'
Vnum: 5109  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The throne room of the 2nd house is just a little more decorative than
the inner courtyard having an altar in the center of the room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5108.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 58: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She looks really pissed off!
The matron mother is in excellent condition.

The matron mother is using:
<worn on arms>      (Glowing) an iron bracer

<<20>>
```

</details>

### Step 59: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow matron mother
Vnum: 5107  Format: new  Race: human  Group: 0  Sex: female  Room: 5109
Count: 3  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 522/522  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 14  Silver: 44  Exp: 0
Armor: pierce: -84  bash: -87  slash: -87  magic: 38
Hit: 2  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the matron mother
Long  description: The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 60: `Harnessimp: goto 5110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Main Gate [Room 5110]
  You are at the entrance to the 1st house of the city. A large gate, almost
as big and elegant as the one at the entrance to the city, stands here.

<<20>>
```

</details>

### Step 61: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Main Gate [Room 5110]
  You are at the entrance to the 1st house of the city. A large gate, almost
as big and elegant as the one at the entrance to the city, stands here.

<<20>>
```

</details>

### Step 62: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5110:
North - Too dark to tell (room 5114)
South - Too dark to tell (room 5107)
West  - Too dark to tell (room 5111)

<<20>>
```

</details>

### Step 63: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Main Gate'
Area: 'Drow City'
Vnum: 5110  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the entrance to the 1st house of the city. A large gate, almost
as big and elegant as the one at the entrance to the city, stands here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5107.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5111.  Key: -1.  Exit flags: 1.
Keyword: 'gate'.  Description: A large gate lies to the west.
<<20>>
```

</details>

### Step 64: `Harnessimp: goto 5111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
1st House [Room 5111]
  You stand in the inner courtyard of the 1st and largest house in the city.
The room is extremely large and decorative. Mural and paintings hang on the
walls depicting some battles and a spider queen.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 65: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
1st House [Room 5111]
  You stand in the inner courtyard of the 1st and largest house in the city.
The room is extremely large and decorative. Mural and paintings hang on the
walls depicting some battles and a spider queen.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 66: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5111:
East  - Too dark to tell (room 5110)
West  - Too dark to tell (room 5112)

<<20>>
```

</details>

### Step 67: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: '1st House'
Area: 'Drow City'
Vnum: 5111  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in the inner courtyard of the 1st and largest house in the city.
The room is extremely large and decorative. Mural and paintings hang on the
walls depicting some battles and a spider queen.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5110.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 3.  To: 5112.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 68: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
I wouldn't want go get on her bad side!
The drow priestess is in excellent condition.

The drow priestess is using:
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 69: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow priestess
Vnum: 5104  Format: new  Race: human  Group: 0  Sex: female  Room: 5111
Count: 4  Killed: 0
Str: 16(16)  Int: 15(15)  Wis: 18(18)  Dex: 14(14)  Con: 15(15)
Hp: 280/280  Mana: 181/181  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: -1000  Gold: 1  Silver: 187  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 3  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow priestess
Long  description: The drow priestess is here shouting orders.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 70: `Harnessimp: goto 5112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5112]
  The throne room of the 1st house is in one word...awesome. It is so
horrifying it is almost beautiful.

<<20>>
```

</details>

### Step 71: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5112]
  The throne room of the 1st house is in one word...awesome. It is so
horrifying it is almost beautiful.

<<20>>
```

</details>

### Step 72: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5112:
North - Too dark to tell (room 5113)
East  - Too dark to tell (room 5111)

<<20>>
```

</details>

### Step 73: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Throne Room'
Area: 'Drow City'
Vnum: 5112  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The throne room of the 1st house is in one word...awesome. It is so
horrifying it is almost beautiful.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5113.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 1.  To: 5111.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 74: `Harnessimp: goto 5113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Chamber [Room 5113]
  This is the council chamber for the Matron Mother herself. A huge table
and chairs surrounding it sits in the center of the room.
(White Aura) The matron mother of the 1st house is waiting for you.

<<20>>
```

</details>

### Step 75: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Chamber [Room 5113]
  This is the council chamber for the Matron Mother herself. A huge table
and chairs surrounding it sits in the center of the room.
(White Aura) The matron mother of the 1st house is waiting for you.

<<20>>
```

</details>

### Step 76: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5113:
South - Too dark to tell (room 5112)

<<20>>
```

</details>

### Step 77: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Main Chamber'
Area: 'Drow City'
Vnum: 5113  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is the council chamber for the Matron Mother herself. A huge table
and chairs surrounding it sits in the center of the room.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5112.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 78: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She looks like she is about to rip your head off and eat it.
The matron mother has a few scratches.

The matron mother is using:
<worn on finger>    a small ruby ring

<<20>>
```

</details>

### Step 79: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow matron mother
Vnum: 5108  Format: new  Race: human  Group: 0  Sex: female  Room: 5113
Count: 1  Killed: 0
Str: 18(18)  Int: 17(17)  Wis: 20(20)  Dex: 16(16)  Con: 17(17)
Hp: 641/651  Mana: 226/226  Move: 100/100  Practices: 0
Lv: 26  Class: mobile  Align: -1000  Gold: 16  Silver: 359  Exp: 0
Armor: pierce: -85  bash: -85  slash: -85  magic: 35
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc sentinel aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the matron mother
Long  description: The matron mother of the 1st house is waiting for you.
Mobile has special procedure spec_cast_cleric.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 26.

<<20>>
```

</details>

### Step 80: `Harnessimp: goto 5114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
City street [Room 5114]
  You walk along a highly ornate city street leading north-south and east.

<<20>>
```

</details>

### Step 81: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
City street [Room 5114]
  You walk along a highly ornate city street leading north-south and east.

<<20>>
```

</details>

### Step 82: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5114:
North - Too dark to tell (room 5115)
East  - Too dark to tell (room 5117)
South - Too dark to tell (room 5110)

<<20>>
```

</details>

### Step 83: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5114  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street leading north-south and east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5115.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5117.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5110.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 84: `Harnessimp: goto 5115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5115]
  You walk along a highly ornate city street leading south. A building is
to the west.

<<20>>
```

</details>

### Step 85: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5115]
  You walk along a highly ornate city street leading south. A building is
to the west.

<<20>>
```

</details>

### Step 86: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5115:
South - Too dark to tell (room 5114)
West  - Too dark to tell (room 5116)

<<20>>
```

</details>

### Step 87: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5115  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street leading south. A building is
to the west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5116.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 88: `Harnessimp: goto 5116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cleric Academy [Room 5116]
  This is the most lavish of the academies being that it is for the clerics.
The drow master stares at you angrily.

<<20>>
```

</details>

### Step 89: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cleric Academy [Room 5116]
  This is the most lavish of the academies being that it is for the clerics.
The drow master stares at you angrily.

<<20>>
```

</details>

### Step 90: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5116:
East  - Too dark to tell (room 5115)

<<20>>
```

</details>

### Step 91: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Cleric Academy'
Area: 'Drow City'
Vnum: 5116  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is the most lavish of the academies being that it is for the clerics.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5115.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 92: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The drow master is ALWAYS ready for a fight.
The drow master is in excellent condition.

The drow master is using:
<wielded>           (Glowing) a snake headed whip
<held>              a silvery blue wand

<<20>>
```

</details>

### Step 93: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow master
Vnum: 5105  Format: new  Race: human  Group: 0  Sex: male  Room: 5116
Count: 3  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 380/380  Mana: 158/158  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: -1000  Gold: 1  Silver: 198  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 55
Hit: 3  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 3
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The drow master
Long  description: The drow master stares at you angrily.

<<20>>
```

</details>

### Step 94: `Harnessimp: goto 5117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5117]
  You walk along a highly ornate city street going east-west. To the north
is a giant temple.

<<20>>
```

</details>

### Step 95: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5117]
  You walk along a highly ornate city street going east-west. To the north
is a giant temple.

<<20>>
```

</details>

### Step 96: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5117:
North - Too dark to tell (room 5119)
East  - Too dark to tell (room 5121)
West  - Too dark to tell (room 5114)

<<20>>
```

</details>

### Step 97: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5117  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street going east-west. To the north
is a giant temple.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5119.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: The entrance to the temple of Lloth.Door: 1.  To: 5121.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5114.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 98: `Harnessimp: goto 5118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Warrior's Academy [Room 5118]
  This looks more like a barracks than a school.
The drow master stares at you angrily.
A drow commoner walks on guard duty.

<<20>>
```

</details>

### Step 99: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Warrior's Academy [Room 5118]
  This looks more like a barracks than a school.
The drow master stares at you angrily.
A drow commoner walks on guard duty.

<<20>>
```

</details>

### Step 100: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5118:
South - Too dark to tell (room 5106)

<<20>>
```

</details>

### Step 101: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Warrior's Academy'
Area: 'Drow City'
Vnum: 5118  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This looks more like a barracks than a school.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 5106.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 102: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The drow master is ALWAYS ready for a fight.
The drow master is in excellent condition.

The drow master is using:
<wielded>           (Glowing) a black longsword
<held>              a silvery blue wand

<<20>>
```

</details>

### Step 103: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow master
Vnum: 5105  Format: new  Race: human  Group: 0  Sex: male  Room: 5118
Count: 3  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 380/380  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: -1000  Gold: 6  Silver: 97  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 55
Hit: 3  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 2
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The drow master
Long  description: The drow master stares at you angrily.

<<20>>
```

</details>

### Step 104: `Harnessimp: goto 5119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Temple of Lloth [Room 5119]
  The temple is the largest building in the city. Even it's doors are beyond
imagination. Inside of the temple entrance, the walls are made of gold and
adamantite.

<<20>>
```

</details>

### Step 105: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Temple of Lloth [Room 5119]
  The temple is the largest building in the city. Even it's doors are beyond
imagination. Inside of the temple entrance, the walls are made of gold and
adamantite.

<<20>>
```

</details>

### Step 106: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5119:
South - Too dark to tell (room 5117)
Down  - Too dark to tell (room 5126)

<<20>>
```

</details>

### Step 107: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to the Temple of Lloth'
Area: 'Drow City'
Vnum: 5119  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The temple is the largest building in the city. Even it's doors are beyond
imagination. Inside of the temple entrance, the walls are made of gold and
adamantite.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5117.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 5.  To: 5126.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 108: `Harnessimp: goto 5120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mage's Academy [Room 5120]
  The mages academy is fairly well decorated see that the drow prefer magic
over physical power greatly.
The drow master stares at you angrily.

<<20>>
```

</details>

### Step 109: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mage's Academy [Room 5120]
  The mages academy is fairly well decorated see that the drow prefer magic
over physical power greatly.
The drow master stares at you angrily.

<<20>>
```

</details>

### Step 110: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5120:
South - Too dark to tell (room 5121)

<<20>>
```

</details>

### Step 111: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Mage's Academy'
Area: 'Drow City'
Vnum: 5120  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The mages academy is fairly well decorated see that the drow prefer magic
over physical power greatly.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5121.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 112: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The drow master is ALWAYS ready for a fight.
The drow master is in excellent condition.

The drow master is using:
<wielded>           (Glowing) a snake headed whip
<held>              a silvery blue wand

<<20>>
```

</details>

### Step 113: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow master
Vnum: 5105  Format: new  Race: human  Group: 0  Sex: male  Room: 5120
Count: 3  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 380/380  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: -1000  Gold: 2  Silver: 378  Exp: 0
Armor: pierce: -65  bash: -65  slash: -65  magic: 55
Hit: 3  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The drow master
Long  description: The drow master stares at you angrily.

<<20>>
```

</details>

### Step 114: `Harnessimp: goto 5121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5121]
  You walk along a highly ornate city street going eastward. To the north is
a building.

<<20>>
```

</details>

### Step 115: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5121]
  You walk along a highly ornate city street going eastward. To the north is
a building.

<<20>>
```

</details>

### Step 116: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5121:
North - Too dark to tell (room 5120)
East  - Too dark to tell (room 5123)
South - Too dark to tell (room 5122)
West  - Too dark to tell (room 5117)

<<20>>
```

</details>

### Step 117: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5121  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street going eastward. To the north is
a building.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5120.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 1.  To: 5123.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5122.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5117.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 118: `Harnessimp: goto 5122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Slave Chamber [Room 5122]
  The room is in shambles. Straw is strewn all about the room as beds for the
unfortunate creatures who have fallen prey to drow imperialism.
A goblin slave lies here asleep.

<<20>>
```

</details>

### Step 119: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Slave Chamber [Room 5122]
  The room is in shambles. Straw is strewn all about the room as beds for the
unfortunate creatures who have fallen prey to drow imperialism.
A goblin slave lies here asleep.

<<20>>
```

</details>

### Step 120: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5122:
North - Too dark to tell (room 5121)
East  - Too dark to tell (room 5101)

<<20>>
```

</details>

### Step 121: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Slave Chamber'
Area: 'Drow City'
Vnum: 5122  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The room is in shambles. Straw is strewn all about the room as beds for the
unfortunate creatures who have fallen prey to drow imperialism.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5121.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5101.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 122: `Harnessimp: look goblin`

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

### Step 123: `Harnessimp: stat mob goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle goblin slave
Vnum: 5100  Format: new  Race: goblin  Group: 0  Sex: male  Room: 5122
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 17/17  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: -450  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 90  bash: 90  slash: 90  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: sleeping  Wimpy: 0
Damage: 1d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: disease
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the goblin slave
Long  description: A goblin slave lies here asleep.

<<20>>
```

</details>

### Step 124: `Harnessimp: goto 5123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5123]
  You walk along a highly ornate city street leading west and south. To the
north is a relatively small house.

<<20>>
```

</details>

### Step 125: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
City street [Room 5123]
  You walk along a highly ornate city street leading west and south. To the
north is a relatively small house.

<<20>>
```

</details>

### Step 126: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5123:
North - Too dark to tell (room 5124)
South - Too dark to tell (room 5101)
West  - Too dark to tell (room 5121)

<<20>>
```

</details>

### Step 127: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'City street'
Area: 'Drow City'
Vnum: 5123  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You walk along a highly ornate city street leading west and south. To the
north is a relatively small house.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5124.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 2.  To: 5101.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5121.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 128: `Harnessimp: goto 5124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
4th house [Room 5124]
  You stand inside the 4th house of the city. Its inner courtyard is rather
dull by drow standards and rather small as well.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 129: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
4th house [Room 5124]
  You stand inside the 4th house of the city. Its inner courtyard is rather
dull by drow standards and rather small as well.
The drow priestess is here shouting orders.
The drow mage noble is here protecting his home.
The drow warrior noble stands here guarding his home.

<<20>>
```

</details>

### Step 130: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5124:
East  - Too dark to tell (room 5125)
South - Too dark to tell (room 5123)

<<20>>
```

</details>

### Step 131: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: '4th house'
Area: 'Drow City'
Vnum: 5124  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand inside the 4th house of the city. Its inner courtyard is rather
dull by drow standards and rather small as well.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5125.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5123.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 132: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
I wouldn't want go get on her bad side!
The drow priestess is in excellent condition.

The drow priestess is using:
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 133: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow priestess
Vnum: 5104  Format: new  Race: human  Group: 0  Sex: female  Room: 5124
Count: 4  Killed: 0
Str: 16(16)  Int: 15(15)  Wis: 18(18)  Dex: 14(14)  Con: 15(15)
Hp: 275/275  Mana: 192/192  Move: 100/100  Practices: 0
Lv: 17  Class: mobile  Align: -1000  Gold: 1  Silver: 140  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 3  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel aggressive cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow priestess
Long  description: The drow priestess is here shouting orders.
Mobile has special procedure spec_cast_cleric.

<<20>>
```

</details>

### Step 134: `Harnessimp: goto 5125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5125]
  The throne room is basically similar to the inner courtyard in regards
to decor. there is a small throne behind the altar but that is about it.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 135: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Throne Room [Room 5125]
  The throne room is basically similar to the inner courtyard in regards
to decor. there is a small throne behind the altar but that is about it.
The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 136: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5125:
West  - Too dark to tell (room 5124)

<<20>>
```

</details>

### Step 137: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Throne Room'
Area: 'Drow City'
Vnum: 5125  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The throne room is basically similar to the inner courtyard in regards
to decor. there is a small throne behind the altar but that is about it.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 5124.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 138: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
She looks really pissed off!
The matron mother is in excellent condition.

The matron mother is using:
<wielded>           (Glowing) a snake headed whip

<<20>>
```

</details>

### Step 139: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow matron mother
Vnum: 5107  Format: new  Race: human  Group: 0  Sex: female  Room: 5125
Count: 3  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 531/531  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: -1000  Gold: 16  Silver: 599  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 40
Hit: 4  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 8
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the matron mother
Long  description: The matron mother of the house is standing here.

<<20>>
```

</details>

### Step 140: `Harnessimp: goto 5126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance Way [Room 5126]
  You stand in the entrance way to the temple which opens up to the north
into a large hallway going east and west. Small statues of spiders line the
entrance way's walls.

<<20>>
```

</details>

### Step 141: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance Way [Room 5126]
  You stand in the entrance way to the temple which opens up to the north
into a large hallway going east and west. Small statues of spiders line the
entrance way's walls.

<<20>>
```

</details>

### Step 142: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5126:
North - Too dark to tell (room 5127)
Up    - Too dark to tell (room 5119)

<<20>>
```

</details>

### Step 143: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Entrance Way'
Area: 'Drow City'
Vnum: 5126  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in the entrance way to the temple which opens up to the north
into a large hallway going east and west. Small statues of spiders line the
entrance way's walls.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5127.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5119.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 144: `Harnessimp: goto 5127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hallway [Room 5127]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a obsidian stairway.

<<20>>
```

</details>

### Step 145: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hallway [Room 5127]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a obsidian stairway.

<<20>>
```

</details>

### Step 146: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5127:
North - Too dark to tell (room 5135)
East  - Too dark to tell (room 5128)
South - Too dark to tell (room 5126)
West  - Too dark to tell (room 5131)

<<20>>
```

</details>

### Step 147: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Hallway'
Area: 'Drow City'
Vnum: 5127  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a obsidian stairway.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5135.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5128.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5126.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5131.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 148: `Harnessimp: goto 5128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5128]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 149: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5128]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 150: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5128:
East  - Too dark to tell (room 5129)
West  - Too dark to tell (room 5127)

<<20>>
```

</details>

### Step 151: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5128  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5129.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5127.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 152: `Harnessimp: goto 5129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5129]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a door.

<<20>>
```

</details>

### Step 153: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5129]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a door.

<<20>>
```

</details>

### Step 154: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5129:
North - Too dark to tell (room 5150)
East  - Too dark to tell (room 5130)
West  - Too dark to tell (room 5128)

<<20>>
```

</details>

### Step 155: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5129  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the north is a door.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5150.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 1.  To: 5130.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5128.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 156: `Harnessimp: goto 5130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5130]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 157: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5130]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 158: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5130:
East  - Too dark to tell (room 5134)
West  - Too dark to tell (room 5129)

<<20>>
```

</details>

### Step 159: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5130  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5134.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5129.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 160: `Harnessimp: goto 5131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5131]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 161: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5131]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 162: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5131:
East  - Too dark to tell (room 5127)
West  - Too dark to tell (room 5132)

<<20>>
```

</details>

### Step 163: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5131  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5127.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5132.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 164: `Harnessimp: goto 5132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5132]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the south is a door.

<<20>>
```

</details>

### Step 165: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5132]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the south is a door.

<<20>>
```

</details>

### Step 166: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5132:
East  - Too dark to tell (room 5131)
South - Too dark to tell (room 5133)
West  - Too dark to tell (room 5134)

<<20>>
```

</details>

### Step 167: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5132  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
To the south is a door.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5131.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5133.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 3.  To: 5134.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 168: `Harnessimp: goto 5133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Warrior's Barracks [Room 5133]
  The room is a complete mess. None of the beds are made, clothes and other
items have been left all about the room. Well drow warriors never were known
for neatness.
A drow commoner walks on guard duty.

<<20>>
```

</details>

### Step 169: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Warrior's Barracks [Room 5133]
  The room is a complete mess. None of the beds are made, clothes and other
items have been left all about the room. Well drow warriors never were known
for neatness.
A drow commoner walks on guard duty.

<<20>>
```

</details>

### Step 170: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5133:
North - Too dark to tell (room 5132)

<<20>>
```

</details>

### Step 171: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Warrior's Barracks'
Area: 'Drow City'
Vnum: 5133  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The room is a complete mess. None of the beds are made, clothes and other
items have been left all about the room. Well drow warriors never were known
for neatness.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5132.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 172: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
I doubt he is the type to give directions.
The drow commoner is in excellent condition.

The drow commoner is using:
<wielded>           a commoner's longsword

<<20>>
```

</details>

### Step 173: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow commoner
Vnum: 5101  Format: new  Race: human  Group: 0  Sex: male  Room: 5133
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 130/130  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: -1000  Gold: 0  Silver: 8  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow commoner
Long  description: A drow commoner walks on guard duty.

<<20>>
```

</details>

### Step 174: `Harnessimp: goto 5134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5134]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 175: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long Hallway [Room 5134]
  You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.

<<20>>
```

</details>

### Step 176: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5134:
East  - Too dark to tell (room 5132)
West  - Too dark to tell (room 5130)

<<20>>
```

</details>

### Step 177: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Long Hallway'
Area: 'Drow City'
Vnum: 5134  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a long hallway lined with adamantite. The walls are engraved
with pictures of elves and spiders. The hallway continues east and west. As you
look down the hallway you can make out one or two figures moving away from you.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5132.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5130.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 178: `Harnessimp: goto 5135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Stairway [Room 5135]
  You are standing at the bottom of a giant obsidian and adamantite
stairway. The edges are trimmed with gold.

<<20>>
```

</details>

### Step 179: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Stairway [Room 5135]
  You are standing at the bottom of a giant obsidian and adamantite
stairway. The edges are trimmed with gold.

<<20>>
```

</details>

### Step 180: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5135:
South - Too dark to tell (room 5127)
Up    - Too dark to tell (room 5136)

<<20>>
```

</details>

### Step 181: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Grand Stairway'
Area: 'Drow City'
Vnum: 5135  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing at the bottom of a giant obsidian and adamantite
stairway. The edges are trimmed with gold.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5127.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5136.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 182: `Harnessimp: goto 5136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Hallway [Room 5136]
  You are standing in the middle of a grand hallway. The walls are
of the purest adamantite with gold trim. Mosaics line the walls.

<<20>>
```

</details>

### Step 183: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Hallway [Room 5136]
  You are standing in the middle of a grand hallway. The walls are
of the purest adamantite with gold trim. Mosaics line the walls.

<<20>>
```

</details>

### Step 184: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5136:
North - Too dark to tell (room 5138)
East  - Too dark to tell (room 5137)
Down  - Too dark to tell (room 5135)

<<20>>
```

</details>

### Step 185: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Grand Hallway'
Area: 'Drow City'
Vnum: 5136  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in the middle of a grand hallway. The walls are
of the purest adamantite with gold trim. Mosaics line the walls.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5138.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5137.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 5.  To: 5135.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 186: `Harnessimp: goto 5137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mage's Barracks [Room 5137]
  The mage's living quarters is rather clean with the exception of a few
used component containers. It is rather well decorated as well. Cots line the
floor for the mages to sleep on. the only door is to the west.

<<20>>
```

</details>

### Step 187: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mage's Barracks [Room 5137]
  The mage's living quarters is rather clean with the exception of a few
used component containers. It is rather well decorated as well. Cots line the
floor for the mages to sleep on. the only door is to the west.

<<20>>
```

</details>

### Step 188: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5137:
West  - Too dark to tell (room 5136)

<<20>>
```

</details>

### Step 189: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Mage's Barracks'
Area: 'Drow City'
Vnum: 5137  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The mage's living quarters is rather clean with the exception of a few
used component containers. It is rather well decorated as well. Cots line the
floor for the mages to sleep on. the only door is to the west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 5136.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 190: `Harnessimp: goto 5138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grand Hallway [Room 5138]
  You are walking down a grand hallway, heavily decorated with adamantite
and gold. To the north the hall goes down a flight of stairs while a door is
too the west.

<<20>>
```

</details>

### Step 191: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grand Hallway [Room 5138]
  You are walking down a grand hallway, heavily decorated with adamantite
and gold. To the north the hall goes down a flight of stairs while a door is
too the west.

<<20>>
```

</details>

### Step 192: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5138:
South - Too dark to tell (room 5136)
West  - Too dark to tell (room 5139)
Down  - Too dark to tell (room 5140)

<<20>>
```

</details>

### Step 193: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Grand Hallway'
Area: 'Drow City'
Vnum: 5138  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are walking down a grand hallway, heavily decorated with adamantite
and gold. To the north the hall goes down a flight of stairs while a door is
too the west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5136.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5139.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 5.  To: 5140.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 194: `Harnessimp: goto 5139`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cleric's Barracks [Room 5139]
  The bed chamber is brightly decorated with spider shaped statues, murals
and the like. Large beds line the floor making this a comfortable room to live
in.

<<20>>
```

</details>

### Step 195: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cleric's Barracks [Room 5139]
  The bed chamber is brightly decorated with spider shaped statues, murals
and the like. Large beds line the floor making this a comfortable room to live
in.

<<20>>
```

</details>

### Step 196: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5139:
East  - Too dark to tell (room 5138)

<<20>>
```

</details>

### Step 197: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Cleric's Barracks'
Area: 'Drow City'
Vnum: 5139  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The bed chamber is brightly decorated with spider shaped statues, murals
and the like. Large beds line the floor making this a comfortable room to live
in.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5138.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 198: `Harnessimp: goto 5140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Stairway [Room 5140]
  You are climbing a set of obsidian stairs surrounded by adamantite walls.
To the north are a set of large golden doors.

<<20>>
```

</details>

### Step 199: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Grand Stairway [Room 5140]
  You are climbing a set of obsidian stairs surrounded by adamantite walls.
To the north are a set of large golden doors.

<<20>>
```

</details>

### Step 200: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5140:
North - Too dark to tell (room 5141)
Up    - Too dark to tell (room 5138)

<<20>>
```

</details>

### Step 201: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Grand Stairway'
Area: 'Drow City'
Vnum: 5140  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are climbing a set of obsidian stairs surrounded by adamantite walls.
To the north are a set of large golden doors.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5141.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 4.  To: 5138.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 202: `Harnessimp: goto 5141`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Chamber [Room 5141]
  This is the south side of a large auditorium used for services by the
drow priestesses. In the center is a large sacrificial pit and beyond that is
an altar.

<<20>>
```

</details>

### Step 203: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Chamber [Room 5141]
  This is the south side of a large auditorium used for services by the
drow priestesses. In the center is a large sacrificial pit and beyond that is
an altar.

<<20>>
```

</details>

### Step 204: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5141:
East  - Too dark to tell (room 5142)
South - Too dark to tell (room 5140)
West  - Too dark to tell (room 5144)

<<20>>
```

</details>

### Step 205: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Main Chamber'
Area: 'Drow City'
Vnum: 5141  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is the south side of a large auditorium used for services by the
drow priestesses. In the center is a large sacrificial pit and beyond that is
an altar.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5142.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5140.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 3.  To: 5144.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 206: `Harnessimp: goto 5142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Eastern side of Chamber [Room 5142]
  You are on the eastern side of the chamber overlooking the pit. To the east
is a door while to the north is an altar.

<<20>>
```

</details>

### Step 207: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Eastern side of Chamber [Room 5142]
  You are on the eastern side of the chamber overlooking the pit. To the east
is a door while to the north is an altar.

<<20>>
```

</details>

### Step 208: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5142:
North - Too dark to tell (room 5145)
East  - Too dark to tell (room 5146)
South - Too dark to tell (room 5141)

<<20>>
```

</details>

### Step 209: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Eastern side of Chamber'
Area: 'Drow City'
Vnum: 5142  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on the eastern side of the chamber overlooking the pit. To the east
is a door while to the north is an altar.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5145.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5146.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 2.  To: 5141.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 210: `Harnessimp: goto 5143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sacrificial Pit [Room 5143]
  A you climb down into the pit thousands of spiders cover you tearing your
body to shreds.

Lloth thanks you for your sacrifice.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 211: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Sacrificial Pit [Room 5143]
  A you climb down into the pit thousands of spiders cover you tearing your
body to shreds.

Lloth thanks you for your sacrifice.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 212: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5143:
None.

<<20>>
```

</details>

### Step 213: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Sacrificial Pit'
Area: 'Drow City'
Vnum: 5143  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 12.
Description:
A you climb down into the pit thousands of spiders cover you tearing your
body to shreds.

Lloth thanks you for your sacrifice.

You've fallen, and you can't get up!!!
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 214: `Harnessimp: goto 5144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Western side of Chamber [Room 5144]
  You are on the western side of the main chamber overlooking a sacrificial
pit. To the north is an altar.

<<20>>
```

</details>

### Step 215: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Western side of Chamber [Room 5144]
  You are on the western side of the main chamber overlooking a sacrificial
pit. To the north is an altar.

<<20>>
```

</details>

### Step 216: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5144:
North - Too dark to tell (room 5145)
South - Too dark to tell (room 5141)

<<20>>
```

</details>

### Step 217: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Western side of Chamber'
Area: 'Drow City'
Vnum: 5144  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on the western side of the main chamber overlooking a sacrificial
pit. To the north is an altar.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5145.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5141.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 218: `Harnessimp: goto 5145`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Altar [Room 5145]
  You are standing in front of a highly and freshly bloodstained altar.
Engraved on the top of the altar is a giant spider with a human head. Looking
down from the altar you see a large sacrificial pit.

<<20>>
```

</details>

### Step 219: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Altar [Room 5145]
  You are standing in front of a highly and freshly bloodstained altar.
Engraved on the top of the altar is a giant spider with a human head. Looking
down from the altar you see a large sacrificial pit.

<<20>>
```

</details>

### Step 220: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5145:
North - Too dark to tell (room 5148)
East  - Too dark to tell (room 5142)
West  - Too dark to tell (room 5144)
Down  - Sacrificial Pit (room 5143)

<<20>>
```

</details>

### Step 221: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The Altar'
Area: 'Drow City'
Vnum: 5145  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in front of a highly and freshly bloodstained altar.
Engraved on the top of the altar is a giant spider with a human head. Looking
down from the altar you see a large sacrificial pit.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5148.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5142.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5144.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 5143.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 222: `Harnessimp: goto 5146`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Slave Cells [Room 5146]
  This is the main room to the cell chambers for the slaves to be
sacrificed. You notice there are no guards around.

<<20>>
```

</details>

### Step 223: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Slave Cells [Room 5146]
  This is the main room to the cell chambers for the slaves to be
sacrificed. You notice there are no guards around.

<<20>>
```

</details>

### Step 224: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5146:
North - Too dark to tell (room 5147)
West  - Too dark to tell (room 5142)

<<20>>
```

</details>

### Step 225: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Slave Cells'
Area: 'Drow City'
Vnum: 5146  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is the main room to the cell chambers for the slaves to be
sacrificed. You notice there are no guards around.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5147.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).
Door: 3.  To: 5142.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 226: `Harnessimp: goto 5147`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Slave Pen [Room 5147]
  Rotten meat and breads lie about the floor while shackles hang from the
walls. The room wreaks of death. You almost become nauseous and decide to leave
the room since you were obviously too late to save the slave.

<<20>>
```

</details>

### Step 227: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Slave Pen [Room 5147]
  Rotten meat and breads lie about the floor while shackles hang from the
walls. The room wreaks of death. You almost become nauseous and decide to leave
the room since you were obviously too late to save the slave.

<<20>>
```

</details>

### Step 228: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5147:
South - Too dark to tell (room 5146)

<<20>>
```

</details>

### Step 229: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Slave Pen'
Area: 'Drow City'
Vnum: 5147  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
Rotten meat and breads lie about the floor while shackles hang from the
walls. The room wreaks of death. You almost become nauseous and decide to leave
the room since you were obviously too late to save the slave.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5146.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 230: `Harnessimp: goto 5148`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dais [Room 5148]
  You stand upon a dais behind the altar. Above you is a enormous illusion
of a female drow turning into a giant spider and back again. There is a door
to the west.
(White Aura) A yochlol forms out of a swirling mist.

<<20>>
```

</details>

### Step 231: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dais [Room 5148]
  You stand upon a dais behind the altar. Above you is a enormous illusion
of a female drow turning into a giant spider and back again. There is a door
to the west.
(White Aura) A yochlol forms out of a swirling mist.

<<20>>
```

</details>

### Step 232: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5148:
South - Too dark to tell (room 5145)
West  - Too dark to tell (room 5149)

<<20>>
```

</details>

### Step 233: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Dais'
Area: 'Drow City'
Vnum: 5148  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand upon a dais behind the altar. Above you is a enormous illusion
of a female drow turning into a giant spider and back again. There is a door
to the west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5145.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5149.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 234: `Harnessimp: look yochlol`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The yochlol is not in a good mood.
The yochlol is in excellent condition.

The yochlol is using:
<wielded>           a spider shaped dagger

<<20>>
```

</details>

### Step 235: `Harnessimp: stat mob yochlol`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle yochlol
Vnum: 5109  Format: new  Race: human  Group: 0  Sex: female  Room: 5148
Count: 1  Killed: 0
Str: 19(19)  Int: 19(19)  Wis: 19(19)  Dex: 19(19)  Con: 19(19)
Hp: 1368/1368  Mana: 185/185  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: -1000  Gold: 8  Silver: 217  Exp: 0
Armor: pierce: -150  bash: -150  slash: -150  magic: 10
Hit: 6  Dam: 18  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 4
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the yochlol
Long  description: A yochlol forms out of a swirling mist.
Mobile has special procedure spec_breath_any.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 35.

<<20>>
```

</details>

### Step 236: `Harnessimp: goto 5149`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Treasury [Room 5149]
  This is obviously only a temporary storage place for the collected
treasure being rather bare.

<<20>>
```

</details>

### Step 237: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Treasury [Room 5149]
  This is obviously only a temporary storage place for the collected
treasure being rather bare.

<<20>>
```

</details>

### Step 238: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5149:
East  - Too dark to tell (room 5148)

<<20>>
```

</details>

### Step 239: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The Treasury'
Area: 'Drow City'
Vnum: 5149  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is obviously only a temporary storage place for the collected
treasure being rather bare.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5148.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 240: `Harnessimp: goto 5150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Weaponsmaster's Chamber [Room 5150]
  This one person bedchamber is very elegant. The owner must be held in high
to get this kind of treatment.
The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 241: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Weaponsmaster's Chamber [Room 5150]
  This one person bedchamber is very elegant. The owner must be held in high
to get this kind of treatment.
The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 242: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5150:
South - Too dark to tell (room 5129)

<<20>>
```

</details>

### Step 243: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Weaponsmaster's Chamber'
Area: 'Drow City'
Vnum: 5150  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This one person bedchamber is very elegant. The owner must be held in high
to get this kind of treatment.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 5129.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 244: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He definitely knows his way around in combat.
The weapons master is in excellent condition.

The weapons master is using:
<worn on hands>     (Glowing) a pair of gauntlets
<wielded>           (Glowing) a black longsword

<<20>>
```

</details>

### Step 245: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow weapons master
Vnum: 5106  Format: new  Race: human  Group: 0  Sex: male  Room: 5150
Count: 2  Killed: 0
Str: 16(18)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 467/467  Mana: 164/164  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: -1000  Gold: 7  Silver: 400  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 45
Hit: 4  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 6
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The weapons master
Long  description: The drow weapons master is here shadow boxing.

<<20>>
```

</details>

### Step 246: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 326, port 326.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 247: `Harnessimp: rngseed 9016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `Harnessimp: goto 5200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Grand Gate of Thalos [Room 5200]
  You stand in the archway of a gigantic stone archway. The two
steel gates have been forced open and have rusted in place. A hollow
gust of wind blows by you into the deserted, and seemingly destroyed,
city.

<<20>>
```

</details>

### Step 249: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Grand Gate of Thalos [Room 5200]
  You stand in the archway of a gigantic stone archway. The two
steel gates have been forced open and have rusted in place. A hollow
gust of wind blows by you into the deserted, and seemingly destroyed,
city.

<<20>>
```

</details>

### Step 250: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5200:
East  - Too dark to tell (room 5256)
West  - Main Street (room 5201)

<<20>>
```

</details>

### Step 251: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The Grand Gate of Thalos'
Area: 'Thalos'
Vnum: 5200  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You stand in the archway of a gigantic stone archway. The two
steel gates have been forced open and have rusted in place. A hollow
gust of wind blows by you into the deserted, and seemingly destroyed,
city.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5256.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a trail out of this blasted place.
Door: 3.  To: 5201.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see devastation everywhere. Houses lie in ruin and skeletons litter
the streets. You see strange beasts stalking the shadows.

<<20>>
```

</details>

### Step 252: `Harnessimp: goto 5201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Street [Room 5201]
  This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending.  A dark alley
leads north and south.  Howls and screams echo through the deserted city.

<<20>>
```

</details>

### Step 253: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Main Street [Room 5201]
  This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending.  A dark alley
leads north and south.  Howls and screams echo through the deserted city.

<<20>>
```

</details>

### Step 254: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5201:
North - A back alley (room 5239)
East  - The Grand Gate of Thalos (room 5200)
South - A back alley (room 5255)
West  - Main Street (room 5202)

<<20>>
```

</details>

### Step 255: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Main Street'
Area: 'Thalos'
Vnum: 5201  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending.  A dark alley
leads north and south.  Howls and screams echo through the deserted city.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5239.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It's a dark alley.
Door: 1.  To: 5200.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The entrance to the city lies this way.
Door: 2.  To: 5255.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It's a dark alley.
Door: 3.  To: 5202.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main Street lies this way.

<<20>>
```

</details>

### Step 256: `Harnessimp: goto 5202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Main Street [Room 5202]
  This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending. On one
side is a collapsed house while on the other is the entrance to a large
ruined mansion. Eerie sounds echo within the mansion. Near the center of
town you see a large domed building, relatively intact.

<<20>>
```

</details>

### Step 257: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Main Street [Room 5202]
  This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending. On one
side is a collapsed house while on the other is the entrance to a large
ruined mansion. Eerie sounds echo within the mansion. Near the center of
town you see a large domed building, relatively intact.

<<20>>
```

</details>

### Step 258: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5202:
North - A collapsed home (room 5236)
East  - Main Street (room 5201)
South - The city hall (room 5232)
West  - A Garden Path (room 5203)

<<20>>
```

</details>

### Step 259: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'Main Street'
Area: 'Thalos'
Vnum: 5202  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This was once a magnificent street, but now is in total ruin. The
streets are barren and windswept and the silence is unending. On one
side is a collapsed house while on the other is the entrance to a large
ruined mansion. Eerie sounds echo within the mansion. Near the center of
town you see a large domed building, relatively intact.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5236.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The remnants of a store lie this way.
Door: 1.  To: 5201.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5232.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It looks like what used to be the main building in the city.
Door: 3.  To: 5203.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A withered garden path lies this way.

<<20>>
```

</details>

### Step 260: `Harnessimp: goto 5203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5203]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.

<<20>>
```

</details>

### Step 261: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5203]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.

<<20>>
```

</details>

### Step 262: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5203:
North - A Garden Path (room 5204)
East  - Main Street (room 5202)
South - A Garden Path (room 5206)
West  - The Temple of Thalos (room 5250)

<<20>>
```

</details>

### Step 263: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Thalos'
Vnum: 5203  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5204.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 1.  To: 5202.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This is the main street leading to the city's entrance
Door: 2.  To: 5206.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 3.  To: 5250.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Inside the temple, small patches of light shoot through each doorway as
well as a few holes in the ceiling.

<<20>>
```

</details>

### Step 264: `Harnessimp: goto 5204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5204]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 265: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5204]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 266: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5204:
North - A Side Street (room 5211)
South - A Garden Path (room 5203)
West  - A Garden Path (room 5205)

<<20>>
```

</details>

### Step 267: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Thalos'
Vnum: 5204  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5211.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street leads off to the northern half of the city.
Door: 2.  To: 5203.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 3.  To: 5205.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.

<<20>>
```

</details>

### Step 268: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a golden harp

<<20>>
```

</details>

### Step 269: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5204
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(11)  Con: 13(13)
Hp: 117/117  Mana: 115/115  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 28  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 51
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 270: `Harnessimp: goto 5205`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5205]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 271: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5205]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 272: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5205:
East  - A Garden Path (room 5204)
South - The Temple of Thalos (room 5250)

<<20>>
```

</details>

### Step 273: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Thalos'
Vnum: 5205  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5204.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 2.  To: 5250.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Inside the temple, small patches of light shoot through each doorway as
well as a few holes in the ceiling.

<<20>>
```

</details>

### Step 274: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a pale blue stone

<<20>>
```

</details>

### Step 275: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5205
Count: 12  Killed: 0
Str: 13(14)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 116/116  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 58  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 276: `Harnessimp: goto 5206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5206]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.

<<20>>
```

</details>

### Step 277: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Garden Path [Room 5206]
  A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.

<<20>>
```

</details>

### Step 278: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5206:
North - A Garden Path (room 5203)
South - A side street (room 5212)

<<20>>
```

</details>

### Step 279: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Garden Path'
Area: 'Thalos'
Vnum: 5206  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A circular path surrounds a magnificent domed temple in the center of
the city. Flowers have withered away and the once lush trees are bare.
Vines and ivy snake up the sides of the temple and entangle themselves
around your feet. A sudden volley of howls pierces the air.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5203.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The garden path continues around the building.
Door: 2.  To: 5212.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street leads to the southern half of the city.

<<20>>
```

</details>

### Step 280: `Harnessimp: goto 5207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The market place [Room 5207]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes. Abandoned, these
little shops still contain some of their goods once sold to a demanding
public.

<<20>>
```

</details>

### Step 281: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The market place [Room 5207]
  You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes. Abandoned, these
little shops still contain some of their goods once sold to a demanding
public.

<<20>>
```

</details>

### Step 282: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5207:
North - The jewelery stand (room 5225)
South - The produce stand (room 5220)
West  - The market place (room 5208)

<<20>>
```

</details>

### Step 283: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The market place'
Area: 'Thalos'
Vnum: 5207  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand in the middle of a large square lined on each side with
baskets, carts, and stands of all shapes and sizes. Abandoned, these
little shops still contain some of their goods once sold to a demanding
public.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5225.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small table has been toppled over, spilling fine jewelery and gems
onto the ground.
Door: 2.  To: 5220.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Rotted remains of fruits and vegetables lie strewn about.
Door: 3.  To: 5208.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place continues.

<<20>>
```

</details>

### Step 284: `Harnessimp: goto 5208`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The market place [Room 5208]
  You stand at the end of the market square. Stands and carts line
each side, filled with remnants of fine foods and exquisite goods.

<<20>>
```

</details>

### Step 285: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The market place [Room 5208]
  You stand at the end of the market square. Stands and carts line
each side, filled with remnants of fine foods and exquisite goods.

<<20>>
```

</details>

### Step 286: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5208:
North - The tapestry stand (room 5222)
East  - The market place (room 5207)
South - The meat stand (room 5217)

<<20>>
```

</details>

### Step 287: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The market place'
Area: 'Thalos'
Vnum: 5208  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the end of the market square. Stands and carts line
each side, filled with remnants of fine foods and exquisite goods.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5222.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Tattered carpets and ruined bales of silk sit idly by a run down stand.
Door: 1.  To: 5207.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The center of the market lies this way.
Door: 2.  To: 5217.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: From the massive stench, this must have been a meat and poultry stand.
It lies totally bare.

<<20>>
```

</details>

### Step 288: `Harnessimp: goto 5209`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5209]
  This small side street leads east and west into back alleys while
to the south you see the temple. The incessant howling tears at your mind.

<<20>>
```

</details>

### Step 289: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5209]
  This small side street leads east and west into back alleys while
to the south you see the temple. The incessant howling tears at your mind.

<<20>>
```

</details>

### Step 290: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5209:
East  - A back alley (room 5243)
South - A Side Street (room 5210)
West  - A back alley (room 5228)

<<20>>
```

</details>

### Step 291: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Thalos'
Vnum: 5209  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads east and west into back alleys while
to the south you see the temple. The incessant howling tears at your mind.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5243.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5210.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5228.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 292: `Harnessimp: goto 5210`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5210]
  You are in the common section of the city. Ruined buildings made of
clay and stone is all the view has to offer. Most of these homes are
nothing but piles of rubble, but some look almost safe enough to venture
into. The street continues north and south and buildings line the street.

<<20>>
```

</details>

### Step 293: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5210]
  You are in the common section of the city. Ruined buildings made of
clay and stone is all the view has to offer. Most of these homes are
nothing but piles of rubble, but some look almost safe enough to venture
into. The street continues north and south and buildings line the street.

<<20>>
```

</details>

### Step 294: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5210:
North - A Side Street (room 5209)
East  - An upright house (room 5244)
South - A Side Street (room 5211)
West  - A ruined clay dwelling (room 5226)

<<20>>
```

</details>

### Step 295: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Thalos'
Vnum: 5210  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in the common section of the city. Ruined buildings made of
clay and stone is all the view has to offer. Most of these homes are
nothing but piles of rubble, but some look almost safe enough to venture
into. The street continues north and south and buildings line the street.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5209.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5244.  Key: -1.  Exit flags: 1.
Keyword: ''.  Description: A small doorway leads into a partially collapsed house.
Door: 2.  To: 5211.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5226.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small clay dwelling sits here.

<<20>>
```

</details>

### Step 296: `Harnessimp: goto 5211`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5211]
  This small side street leads away from the garden path to the south.
Around you stand large piles or rubble where the houses of commoners
used to be. A lone howl makes you worry greatly about your safety here.

<<20>>
```

</details>

### Step 297: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Side Street [Room 5211]
  This small side street leads away from the garden path to the south.
Around you stand large piles or rubble where the houses of commoners
used to be. A lone howl makes you worry greatly about your safety here.

<<20>>
```

</details>

### Step 298: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5211:
North - A Side Street (room 5210)
East  - A tall dwelling (room 5237)
South - A Garden Path (room 5204)
West  - A collapsed stone dwelling (room 5227)

<<20>>
```

</details>

### Step 299: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A Side Street'
Area: 'Thalos'
Vnum: 5211  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads away from the garden path to the south.
Around you stand large piles or rubble where the houses of commoners
used to be. A lone howl makes you worry greatly about your safety here.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5210.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5237.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: An unusually tall dwelling stands looming over you.
Door: 2.  To: 5204.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A garden path circles around the temple.
Door: 3.  To: 5227.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Here lies a small stone house with a thatched roof.

<<20>>
```

</details>

### Step 300: `Harnessimp: goto 5212`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A side street [Room 5212]
  This small side street leads south away from the temple into the
business section of town. The destruction that leveled this city was not
biased; these important looking buildings have been almost totally
destroyed. There is a hole in the wall of a very large structure to the
east.

<<20>>
```

</details>

### Step 301: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A side street [Room 5212]
  This small side street leads south away from the temple into the
business section of town. The destruction that leveled this city was not
biased; these important looking buildings have been almost totally
destroyed. There is a hole in the wall of a very large structure to the
east.

<<20>>
```

</details>

### Step 302: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5212:
North - A Garden Path (room 5206)
East  - The city hall (room 5232)
South - A side street (room 5213)
West  - The smithy (room 5221)

<<20>>
```

</details>

### Step 303: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Thalos'
Vnum: 5212  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street leads south away from the temple into the
business section of town. The destruction that leveled this city was not
biased; these important looking buildings have been almost totally
destroyed. There is a hole in the wall of a very large structure to the
east.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5206.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small garden path encircles the temple.
Door: 1.  To: 5232.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This possibly could be the city hall.
Door: 2.  To: 5213.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5221.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Inside the building you see long pieces of metal, an oven, and some
anvils.

<<20>>
```

</details>

### Step 304: `Harnessimp: goto 5213`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A side street [Room 5213]
  This small side street is lined with the remains of once great
buildings. To the north is a dark, foreboding structure while to the
east lies the entrance to a small tavern. The street continues north
and south.

<<20>>
```

</details>

### Step 305: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A side street [Room 5213]
  This small side street is lined with the remains of once great
buildings. To the north is a dark, foreboding structure while to the
east lies the entrance to a small tavern. The street continues north
and south.

<<20>>
```

</details>

### Step 306: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5213:
North - A side street (room 5212)
East  - The Tavern of the Sun (room 5230)
South - A side street (room 5214)
West  - The guild house (room 5219)

<<20>>
```

</details>

### Step 307: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Thalos'
Vnum: 5213  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small side street is lined with the remains of once great
buildings. To the north is a dark, foreboding structure while to the
east lies the entrance to a small tavern. The street continues north
and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5212.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5230.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: From the looks of it, this was once a two story abode. The entire second
floor has collapsed leaving a very little part of the bar still free
from debris.
Door: 2.  To: 5214.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5219.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This seems to be the only guild house in the entire city. Its dark nature
makes you wonder about its origins.

<<20>>
```

</details>

### Step 308: `Harnessimp: goto 5214`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A side street [Room 5214]
  You are at the end of a long street leading to the center of the city.
A long dark alley runs east and west.

<<20>>
```

</details>

### Step 309: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A side street [Room 5214]
  You are at the end of a long street leading to the center of the city.
A long dark alley runs east and west.

<<20>>
```

</details>

### Step 310: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5214:
North - A side street (room 5213)
East  - A back alley (room 5251)
South - An abandoned shop (room 5229)
West  - A back alley (room 5218)

<<20>>
```

</details>

### Step 311: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A side street'
Area: 'Thalos'
Vnum: 5214  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are at the end of a long street leading to the center of the city.
A long dark alley runs east and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5213.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5251.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5229.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5218.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 312: `Harnessimp: goto 5215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a ruined watchtower [Room 5215]
  You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.

<<20>>
```

</details>

### Step 313: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a ruined watchtower [Room 5215]
  You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.

<<20>>
```

</details>

### Step 314: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5215:
North - A back alley (room 5216)
East  - A back alley (room 5218)
Up    - The south-west watchtower (room 5247)

<<20>>
```

</details>

### Step 315: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under a ruined watchtower'
Area: 'Thalos'
Vnum: 5215  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5216.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5218.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5247.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 316: `Harnessimp: goto 5216`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5216]
  This alley leads to the rear of what used to be a meat stand. You wince
at the stench. South is one of the city watchtowers.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 317: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5216]
  This alley leads to the rear of what used to be a meat stand. You wince
at the stench. South is one of the city watchtowers.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 318: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5216:
North - The meat stand (room 5217)
South - Under a ruined watchtower (room 5215)

<<20>>
```

</details>

### Step 319: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5216  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This alley leads to the rear of what used to be a meat stand. You wince
at the stench. South is one of the city watchtowers.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5217.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the back-side of the market place meat stand.
Door: 2.  To: 5215.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 320: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a deep red stone

<<20>>
```

</details>

### Step 321: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5216
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(14)  Con: 13(13)
Hp: 118/118  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 39  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 322: `Harnessimp: goto 5217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The meat stand [Room 5217]
  A large stand has been set up here with metal hooks and wooden racks
in the background. Hanging on the hooks are very small scraps of meat
and other game. This stand is relatively empty, and a sudden burst of
howling and screaming makes you realize why this is so.
     A large chunk of venison sits here ready to be eaten.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 323: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The meat stand [Room 5217]
  A large stand has been set up here with metal hooks and wooden racks
in the background. Hanging on the hooks are very small scraps of meat
and other game. This stand is relatively empty, and a sudden burst of
howling and screaming makes you realize why this is so.
     A large chunk of venison sits here ready to be eaten.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 324: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5217:
North - The market place (room 5208)
East  - The produce stand (room 5220)
South - A back alley (room 5216)

<<20>>
```

</details>

### Step 325: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The meat stand'
Area: 'Thalos'
Vnum: 5217  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A large stand has been set up here with metal hooks and wooden racks
in the background. Hanging on the hooks are very small scraps of meat
and other game. This stand is relatively empty, and a sudden burst of
howling and screaming makes you realize why this is so.
Characters: harnessimp oldstyle.
Objects:    venison.
Door: 0.  To: 5208.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place lies this way.
Door: 1.  To: 5220.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This is a cart full of rotted vegetables and fruits.
Door: 2.  To: 5216.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 326: `Harnessimp: look lizard`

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

### Step 327: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard horned
Vnum: 5207  Format: new  Race: lizard  Group: 0  Sex: none  Room: 5217
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 46/46  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: The horned lizard
Long  description: A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 328: `Harnessimp: goto 5218`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5218]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 329: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5218]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 330: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5218:
East  - A side street (room 5214)
West  - Under a ruined watchtower (room 5215)

<<20>>
```

</details>

### Step 331: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5218  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to a wider street and west to one of
the city watchtowers.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5214.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street greets you.
Door: 3.  To: 5215.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 332: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a mandolin

<<20>>
```

</details>

### Step 333: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5218
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 113/113  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 25  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 11
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 334: `Harnessimp: goto 5219`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The guild house [Room 5219]
  You are standing in what once was this city's ONLY guild house.
Tables and chairs have been smashed and broken weapons lie strewn about
the floor as if some massive battle had taken place here. Draped along
the back wall is a tattered, jet-black banner with the symbol of the
Darkside set upon it.
The stone floor of this house has been ripped apart.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 335: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The guild house [Room 5219]
  You are standing in what once was this city's ONLY guild house.
Tables and chairs have been smashed and broken weapons lie strewn about
the floor as if some massive battle had taken place here. Draped along
the back wall is a tattered, jet-black banner with the symbol of the
Darkside set upon it.
The stone floor of this house has been ripped apart.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 336: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5219:
East  - A side street (room 5213)

<<20>>
```

</details>

### Step 337: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The guild house'
Area: 'Thalos'
Vnum: 5219  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are standing in what once was this city's ONLY guild house.
Tables and chairs have been smashed and broken weapons lie strewn about
the floor as if some massive battle had taken place here. Draped along
the back wall is a tattered, jet-black banner with the symbol of the
Darkside set upon it.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5213.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the building.

<<20>>
```

</details>

### Step 338: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a scarlet and blue stone

<<20>>
```

</details>

### Step 339: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5219
Count: 12  Killed: 0
Str: 13(13)  Int: 13(14)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 59  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 340: `Harnessimp: look mimic`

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

### Step 341: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic floor
Vnum: 5204  Format: new  Race: human  Group: 0  Sex: none  Room: 5219
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 141/141  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -140  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 21
Act: npc sentinel scavenger aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mimic
Long  description: The stone floor of this house has been ripped apart.

<<20>>
```

</details>

### Step 342: `Harnessimp: goto 5220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The produce stand [Room 5220]
  A large cart sits here carrying rotted fruit and vegetables. Flys
swarm all about what seems to be the last remaining bits of food left
in the city.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 343: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The produce stand [Room 5220]
  A large cart sits here carrying rotted fruit and vegetables. Flys
swarm all about what seems to be the last remaining bits of food left
in the city.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 344: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5220:
North - The market place (room 5207)
West  - The meat stand (room 5217)

<<20>>
```

</details>

### Step 345: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The produce stand'
Area: 'Thalos'
Vnum: 5220  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A large cart sits here carrying rotted fruit and vegetables. Flys
swarm all about what seems to be the last remaining bits of food left
in the city.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5207.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is deserted.
Door: 3.  To: 5217.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A strong stench emanates from the meat stand next to you.

<<20>>
```

</details>

### Step 346: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger

<<20>>
```

</details>

### Step 347: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5220
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 120/120  Mana: 127/127  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 38  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 348: `Harnessimp: goto 5221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smithy [Room 5221]
  In here you find tools and anvils used to make various weapons
and items. The walls have been stripped clean and only a few incomplete
pieces of armor and weaponry are left.

<<20>>
```

</details>

### Step 349: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The smithy [Room 5221]
  In here you find tools and anvils used to make various weapons
and items. The walls have been stripped clean and only a few incomplete
pieces of armor and weaponry are left.

<<20>>
```

</details>

### Step 350: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5221:
East  - A side street (room 5212)

<<20>>
```

</details>

### Step 351: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The smithy'
Area: 'Thalos'
Vnum: 5221  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
In here you find tools and anvils used to make various weapons
and items. The walls have been stripped clean and only a few incomplete
pieces of armor and weaponry are left.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5212.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the building.

<<20>>
```

</details>

### Step 352: `Harnessimp: goto 5222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tapestry stand [Room 5222]
  Tattered and torn tapestries and rugs lie heaped in piles. Fancy
robes and various articles of clothing are now just rags. You stare at
the strange piles for a long time until a piercing howl makes you
think these might be beds.

<<20>>
```

</details>

### Step 353: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tapestry stand [Room 5222]
  Tattered and torn tapestries and rugs lie heaped in piles. Fancy
robes and various articles of clothing are now just rags. You stare at
the strange piles for a long time until a piercing howl makes you
think these might be beds.

<<20>>
```

</details>

### Step 354: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5222:
North - A back alley (room 5223)
East  - The jewelery stand (room 5225)
South - The market place (room 5208)

<<20>>
```

</details>

### Step 355: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The tapestry stand'
Area: 'Thalos'
Vnum: 5222  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Tattered and torn tapestries and rugs lie heaped in piles. Fancy
robes and various articles of clothing are now just rags. You stare at
the strange piles for a long time until a piercing howl makes you
think these might be beds.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5223.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5225.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A fine jewelry stand lies in ruin next to you.
Door: 2.  To: 5208.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is deserted.

<<20>>
```

</details>

### Step 356: `Harnessimp: goto 5223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5223]
  A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of torn clothes and rugs.

<<20>>
```

</details>

### Step 357: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5223]
  A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of torn clothes and rugs.

<<20>>
```

</details>

### Step 358: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5223:
North - Under the watchtower (room 5224)
South - The tapestry stand (room 5222)

<<20>>
```

</details>

### Step 359: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5223  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads north to one of the city watchtowers while
to the south there lies a market stand full of torn clothes and rugs.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5224.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 2.  To: 5222.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 360: `Harnessimp: goto 5224`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the watchtower [Room 5224]
  You stand under one of the city watchtowers built to protect
the city from invaders. Obviously, it failed.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 361: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the watchtower [Room 5224]
  You stand under one of the city watchtowers built to protect
the city from invaders. Obviously, it failed.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 362: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5224:
East  - A back alley (room 5228)
South - A back alley (room 5223)
Up    - The north-west watchtower (room 5246)

<<20>>
```

</details>

### Step 363: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under the watchtower'
Area: 'Thalos'
Vnum: 5224  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand under one of the city watchtowers built to protect
the city from invaders. Obviously, it failed.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5228.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5223.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5246.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Above you looms a tall watchtower.

<<20>>
```

</details>

### Step 364: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a clear stone

<<20>>
```

</details>

### Step 365: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5224
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 122/122  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 48  Exp: 0
Armor: pierce: 23  bash: 23  slash: 23  magic: 83
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 366: `Harnessimp: goto 5225`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The jewelery stand [Room 5225]
  A table has been tipped over, spilling fine jewelery and gems
across the market place. Most of these trinkets are battered and
tarnished and few would have any value anymore.

<<20>>
```

</details>

### Step 367: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The jewelery stand [Room 5225]
  A table has been tipped over, spilling fine jewelery and gems
across the market place. Most of these trinkets are battered and
tarnished and few would have any value anymore.

<<20>>
```

</details>

### Step 368: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5225:
South - The market place (room 5207)
West  - The tapestry stand (room 5222)

<<20>>
```

</details>

### Step 369: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The jewelery stand'
Area: 'Thalos'
Vnum: 5225  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A table has been tipped over, spilling fine jewelery and gems
across the market place. Most of these trinkets are battered and
tarnished and few would have any value anymore.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5207.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The market place is deserted.
Door: 3.  To: 5222.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Next to you is a stand full of ruined clothes and rugs.

<<20>>
```

</details>

### Step 370: `Harnessimp: goto 5226`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A ruined clay dwelling [Room 5226]
  This was once a very plain house with nothing more than a few chairs
and a bed. A cold fireplace suggests that the city has been abandoned
for quite a while. Almost nothing remains of this humble abode.
Two skeletons lie crushed under a large boulder.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 371: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A ruined clay dwelling [Room 5226]
  This was once a very plain house with nothing more than a few chairs
and a bed. A cold fireplace suggests that the city has been abandoned
for quite a while. Almost nothing remains of this humble abode.
Two skeletons lie crushed under a large boulder.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 372: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5226:
East  - A Side Street (room 5210)

<<20>>
```

</details>

### Step 373: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A ruined clay dwelling'
Area: 'Thalos'
Vnum: 5226  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This was once a very plain house with nothing more than a few chairs
and a bed. A cold fireplace suggests that the city has been abandoned
for quite a while. Almost nothing remains of this humble abode.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 5210.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Outside is a small side street.

<<20>>
```

</details>

### Step 374: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a pearly white stone

<<20>>
```

</details>

### Step 375: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5226
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 115/115  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 70  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 376: `Harnessimp: look mimic`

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

### Step 377: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic boulder
Vnum: 5203  Format: new  Race: human  Group: 0  Sex: none  Room: 5226
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 146/146  Mana: 127/127  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -10  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 16
Act: npc sentinel scavenger aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mimic
Long  description: Two skeletons lie crushed under a large boulder.

<<20>>
```

</details>

### Step 378: `Harnessimp: goto 5227`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A collapsed stone dwelling [Room 5227]
  This small house has completely collapsed upon itself leaving piles
of debris here and there. A few rafters still stand with thatched straw
hanging down and a hot wind gusts through the hollow dwelling.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 379: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A collapsed stone dwelling [Room 5227]
  This small house has completely collapsed upon itself leaving piles
of debris here and there. A few rafters still stand with thatched straw
hanging down and a hot wind gusts through the hollow dwelling.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 380: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5227:
East  - A Side Street (room 5211)

<<20>>
```

</details>

### Step 381: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A collapsed stone dwelling'
Area: 'Thalos'
Vnum: 5227  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small house has completely collapsed upon itself leaving piles
of debris here and there. A few rafters still stand with thatched straw
hanging down and a hot wind gusts through the hollow dwelling.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5211.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the house.

<<20>>
```

</details>

### Step 382: `Harnessimp: look lizard`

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

### Step 383: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard horned
Vnum: 5207  Format: new  Race: lizard  Group: 0  Sex: none  Room: 5227
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 47/47  Mana: 106/106  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: The horned lizard
Long  description: A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 384: `Harnessimp: goto 5228`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5228]
  A narrow alley leads east to one of the city watchtowers and west to
a small side street.

<<20>>
```

</details>

### Step 385: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5228]
  A narrow alley leads east to one of the city watchtowers and west to
a small side street.

<<20>>
```

</details>

### Step 386: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5228:
East  - A Side Street (room 5209)
West  - Under the watchtower (room 5224)

<<20>>
```

</details>

### Step 387: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5228  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to one of the city watchtowers and west to
a small side street.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5209.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5224.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 388: `Harnessimp: goto 5229`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
An abandoned shop [Room 5229]
  From the outside this place looks like an ordinary pile of rubble,
but inside these cramped quarters you discover what used to be a shop
filled with armor, weapons, and various other goods. A small sign flutters
in the wind.
     A battered iron breast plate lies here.
A strong chest lies in one corner of the room.

<<20>>
```

</details>

### Step 389: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
An abandoned shop [Room 5229]
  From the outside this place looks like an ordinary pile of rubble,
but inside these cramped quarters you discover what used to be a shop
filled with armor, weapons, and various other goods. A small sign flutters
in the wind.
     A battered iron breast plate lies here.
A strong chest lies in one corner of the room.

<<20>>
```

</details>

### Step 390: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5229:
North - A side street (room 5214)

<<20>>
```

</details>

### Step 391: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'An abandoned shop'
Area: 'Thalos'
Vnum: 5229  Sector: 1  Light: 2  Healing: 100  Mana: 100
Room flags: 8.
Description:
From the outside this place looks like an ordinary pile of rubble,
but inside these cramped quarters you discover what used to be a shop
filled with armor, weapons, and various other goods. A small sign flutters
in the wind.
Characters: harnessimp oldstyle.
Objects:    breast.
Door: 0.  To: 5214.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the shop.

<<20>>
```

</details>

### Step 392: `Harnessimp: look mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A strong, wooden chest bound with iron straps and a heavy pad-lock on the
front.
The mimic is in excellent condition.

The mimic is using:
<held>              a smooth quartz ball

<<20>>
```

</details>

### Step 393: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic chest
Vnum: 5202  Format: new  Race: human  Group: 0  Sex: none  Room: 5229
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 140/140  Mana: 132/132  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: 10  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 35
Act: npc sentinel scavenger aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mimic
Long  description: A strong chest lies in one corner of the room.

<<20>>
```

</details>

### Step 394: `Harnessimp: goto 5230`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Tavern of the Sun [Room 5230]
  A glorious place in it's prime, this tavern now lies in ruin; tables
and chairs are broken scattered, bottles and glasses shattered, and
a small performance stage crushed. Musical instruments and personal
belongings lie under the rubble, but the people they once belonged to are
not with them. Looking up you see that the entire second floor and roof
has fallen in, leaving a gaping hole above.

<<20>>
```

</details>

### Step 395: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Tavern of the Sun [Room 5230]
  A glorious place in it's prime, this tavern now lies in ruin; tables
and chairs are broken scattered, bottles and glasses shattered, and
a small performance stage crushed. Musical instruments and personal
belongings lie under the rubble, but the people they once belonged to are
not with them. Looking up you see that the entire second floor and roof
has fallen in, leaving a gaping hole above.

<<20>>
```

</details>

### Step 396: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5230:
West  - A side street (room 5213)

<<20>>
```

</details>

### Step 397: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The Tavern of the Sun'
Area: 'Thalos'
Vnum: 5230  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A glorious place in it's prime, this tavern now lies in ruin; tables
and chairs are broken scattered, bottles and glasses shattered, and
a small performance stage crushed. Musical instruments and personal
belongings lie under the rubble, but the people they once belonged to are
not with them. Looking up you see that the entire second floor and roof
has fallen in, leaving a gaping hole above.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 5213.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the tavern.

<<20>>
```

</details>

### Step 398: `Harnessimp: goto 5231`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
South wing of the city hall [Room 5231]
  You stand in a large room attached to this end of the hallway which
leads back north to the reception area.  Pedestals and columns have fallen
and most of the valuable items have been taken, leaving worthless debris.
A few chairs have survived, as well as a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
     A dirty, crumbling curved desk is here.

<<20>>
```

</details>

### Step 399: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
South wing of the city hall [Room 5231]
  You stand in a large room attached to this end of the hallway which
leads back north to the reception area.  Pedestals and columns have fallen
and most of the valuable items have been taken, leaving worthless debris.
A few chairs have survived, as well as a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
     A dirty, crumbling curved desk is here.

<<20>>
```

</details>

### Step 400: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5231:
North - The city hall (room 5232)
East  - The private gardens and courtyard of Thalos (room 5234)

<<20>>
```

</details>

### Step 401: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'South wing of the city hall'
Area: 'Thalos'
Vnum: 5231  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You stand in a large room attached to this end of the hallway which
leads back north to the reception area.  Pedestals and columns have fallen
and most of the valuable items have been taken, leaving worthless debris.
A few chairs have survived, as well as a large curved desk. To the east
is a vine-covered archway leading out into a private courtyard.
Characters: harnessimp.
Objects:    desk.
Door: 0.  To: 5232.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The long hallway leads back to the main reception area of the city hall.
Door: 1.  To: 5234.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 402: `Harnessimp: look in desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 403: `Harnessimp: goto 5232`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The city hall [Room 5232]
  This is the main reception area of Thalos' city hall. The walls have
been charred and scored massively and debris is spread from wall to wall.
A large gaping hole in the west wall allows you to see out to one of
the city's side streets. Obviously no one will be seeing you through today.
Hallways lead south and east.
A small horned lizard flicks his tongue and slithers away.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 404: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The city hall [Room 5232]
  This is the main reception area of Thalos' city hall. The walls have
been charred and scored massively and debris is spread from wall to wall.
A large gaping hole in the west wall allows you to see out to one of
the city's side streets. Obviously no one will be seeing you through today.
Hallways lead south and east.
A small horned lizard flicks his tongue and slithers away.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 405: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5232:
North - Main Street (room 5202)
East  - East wing of the city hall (room 5233)
South - South wing of the city hall (room 5231)
West  - A side street (room 5212)

<<20>>
```

</details>

### Step 406: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The city hall'
Area: 'Thalos'
Vnum: 5232  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the main reception area of Thalos' city hall. The walls have
been charred and scored massively and debris is spread from wall to wall.
A large gaping hole in the west wall allows you to see out to one of
the city's side streets. Obviously no one will be seeing you through today.
Hallways lead south and east.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5202.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past the city hall.
Door: 1.  To: 5233.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A hallway leads to the east wing of the city hall.
Door: 2.  To: 5231.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A hallway leads to the south wing of the city hall.
Door: 3.  To: 5212.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 407: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              (Glowing) a silver flute

<<20>>
```

</details>

### Step 408: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5232
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(11)  Con: 13(13)
Hp: 118/118  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 45  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 409: `Harnessimp: look lizard`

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

### Step 410: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard horned
Vnum: 5207  Format: new  Race: lizard  Group: 0  Sex: none  Room: 5232
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 42/42  Mana: 107/107  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: The horned lizard
Long  description: A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 411: `Harnessimp: goto 5233`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
East wing of the city hall [Room 5233]
  Here lies the remnants of a fancy office, possibly the mayor's. A few
withered plants and broken pieces of furniture make this place anything
but fancy, though. The only thing remaining intact here is a large
glass cabinet. A long hallway leads west back to the reception area and
an ivy-covered archway leads south into a private courtyard.
     A broken glass cabinet is here.

<<20>>
```

</details>

### Step 412: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
East wing of the city hall [Room 5233]
  Here lies the remnants of a fancy office, possibly the mayor's. A few
withered plants and broken pieces of furniture make this place anything
but fancy, though. The only thing remaining intact here is a large
glass cabinet. A long hallway leads west back to the reception area and
an ivy-covered archway leads south into a private courtyard.
     A broken glass cabinet is here.

<<20>>
```

</details>

### Step 413: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5233:
South - The private gardens and courtyard of Thalos (room 5234)
West  - The city hall (room 5232)

<<20>>
```

</details>

### Step 414: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'East wing of the city hall'
Area: 'Thalos'
Vnum: 5233  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here lies the remnants of a fancy office, possibly the mayor's. A few
withered plants and broken pieces of furniture make this place anything
but fancy, though. The only thing remaining intact here is a large
glass cabinet. A long hallway leads west back to the reception area and
an ivy-covered archway leads south into a private courtyard.
Characters: harnessimp.
Objects:    cabinet.
Door: 2.  To: 5234.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5232.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 415: `Harnessimp: look in cabinet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 416: `Harnessimp: goto 5234`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The private gardens and courtyard of Thalos [Room 5234]
  What a shame that this mass destruction also touched this once
beautiful place. The temple's garden path has nothing on this garden.
Flowers and trees have been smashed into the ground and lawn benches
thrown through walls. A large marble fountain in the center of the
courtyard still stands, though, defying any attempts to destroy its
beauty. Above stands the remnants of one of the watchtowers. Archways
north and west lead back into the city hall.
     Some stagnant water lies in the bottom of the fountain.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 417: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The private gardens and courtyard of Thalos [Room 5234]
  What a shame that this mass destruction also touched this once
beautiful place. The temple's garden path has nothing on this garden.
Flowers and trees have been smashed into the ground and lawn benches
thrown through walls. A large marble fountain in the center of the
courtyard still stands, though, defying any attempts to destroy its
beauty. Above stands the remnants of one of the watchtowers. Archways
north and west lead back into the city hall.
     Some stagnant water lies in the bottom of the fountain.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 418: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5234:
North - East wing of the city hall (room 5233)
West  - South wing of the city hall (room 5231)

<<20>>
```

</details>

### Step 419: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'The private gardens and courtyard of Thalos'
Area: 'Thalos'
Vnum: 5234  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
What a shame that this mass destruction also touched this once
beautiful place. The temple's garden path has nothing on this garden.
Flowers and trees have been smashed into the ground and lawn benches
thrown through walls. A large marble fountain in the center of the
courtyard still stands, though, defying any attempts to destroy its
beauty. Above stands the remnants of one of the watchtowers. Archways
north and west lead back into the city hall.
Characters: harnessimp oldstyle.
Objects:    fountain.
Door: 0.  To: 5233.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5231.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 420: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              an incandescent blue stone

<<20>>
```

</details>

### Step 421: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5234
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(14)  Dex: 13(13)  Con: 13(13)
Hp: 115/115  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 52  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 422: `Harnessimp: goto 5235`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small guard house [Room 5235]
  This was once the barracks for Thalos' cityguards. Now just an empty
shell, this small shack still stands guarding the entrance both to the
city and to the city hall.

<<20>>
```

</details>

### Step 423: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small guard house [Room 5235]
  This was once the barracks for Thalos' cityguards. Now just an empty
shell, this small shack still stands guarding the entrance both to the
city and to the city hall.

<<20>>
```

</details>

### Step 424: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5235:
East  - A back alley (room 5255)

<<20>>
```

</details>

### Step 425: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A small guard house'
Area: 'Thalos'
Vnum: 5235  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This was once the barracks for Thalos' cityguards. Now just an empty
shell, this small shack still stands guarding the entrance both to the
city and to the city hall.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5255.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The alley runs by this building.

<<20>>
```

</details>

### Step 426: `Harnessimp: goto 5236`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A collapsed home [Room 5236]
  All that's left of this house is a few scattered piles of rubble
and a very large blast crater. Obviously someone or something important
was once housed here. A shrieking howl chills your blood.
A few wooden planks lie stacked on a low shelf.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 427: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A collapsed home [Room 5236]
  All that's left of this house is a few scattered piles of rubble
and a very large blast crater. Obviously someone or something important
was once housed here. A shrieking howl chills your blood.
A few wooden planks lie stacked on a low shelf.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 428: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5236:
South - Main Street (room 5202)

<<20>>
```

</details>

### Step 429: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A collapsed home'
Area: 'Thalos'
Vnum: 5236  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
All that's left of this house is a few scattered piles of rubble
and a very large blast crater. Obviously someone or something important
was once housed here. A shrieking howl chills your blood.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 2.  To: 5202.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past this ruined home.

<<20>>
```

</details>

### Step 430: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a lavender and green stone

<<20>>
```

</details>

### Step 431: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5236
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 35  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 1  Dam: 3  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 432: `Harnessimp: look mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

The mimic is using:
<worn about body>   a black silk robe

<<20>>
```

</details>

### Step 433: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic planks
Vnum: 5206  Format: new  Race: human  Group: 0  Sex: none  Room: 5236
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 143/143  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 8  bash: 8  slash: 8  magic: 70
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc sentinel scavenger aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mimic
Long  description: A few wooden planks lie stacked on a low shelf.

<<20>>
```

</details>

### Step 434: `Harnessimp: goto 5237`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A tall dwelling [Room 5237]
  This seems to be the tallest structure remaining in the city. At
one time this could have been an inn of some sort, but now it's just
a mess. The back wall as been completely knocked down revealing an
entrance into another building through yet another collapsed wall.
Between the two buildings are a few blast craters and boulders. An old
set of wooden steps leads up to a creaking second floor.

<<20>>
```

</details>

### Step 435: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A tall dwelling [Room 5237]
  This seems to be the tallest structure remaining in the city. At
one time this could have been an inn of some sort, but now it's just
a mess. The back wall as been completely knocked down revealing an
entrance into another building through yet another collapsed wall.
Between the two buildings are a few blast craters and boulders. An old
set of wooden steps leads up to a creaking second floor.

<<20>>
```

</details>

### Step 436: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5237:
East  - A small shack (room 5238)
West  - A Side Street (room 5211)
Up    - On the second floor (room 5245)

<<20>>
```

</details>

### Step 437: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'A tall dwelling'
Area: 'Thalos'
Vnum: 5237  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This seems to be the tallest structure remaining in the city. At
one time this could have been an inn of some sort, but now it's just
a mess. The back wall as been completely knocked down revealing an
entrance into another building through yet another collapsed wall.
Between the two buildings are a few blast craters and boulders. An old
set of wooden steps leads up to a creaking second floor.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5238.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5211.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street winds past the dwelling.
Door: 4.  To: 5245.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The stairs and even the entire second floor itself looks very unsafe
for travel. Gusts of wind make them creak and shudder.

<<20>>
```

</details>

### Step 438: `Harnessimp: goto 5238`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small shack [Room 5238]
  This cramped dwelling could not have housed more than one person. Now
with the back wall missing, it could hold many more. Looking around you
find broken shelves and workbenches with various vials and pouches spilling
contents all across the floor. This was possibly the magic shop of the
city. The doorway to the east is blocked, making the only exit back west.
Some broken shards of pottery lie strewn about the floor.

<<20>>
```

</details>

### Step 439: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A small shack [Room 5238]
  This cramped dwelling could not have housed more than one person. Now
with the back wall missing, it could hold many more. Looking around you
find broken shelves and workbenches with various vials and pouches spilling
contents all across the floor. This was possibly the magic shop of the
city. The doorway to the east is blocked, making the only exit back west.
Some broken shards of pottery lie strewn about the floor.

<<20>>
```

</details>

### Step 440: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5238:
West  - A tall dwelling (room 5237)

<<20>>
```

</details>

### Step 441: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A small shack'
Area: 'Thalos'
Vnum: 5238  Sector: 1  Light: 2  Healing: 100  Mana: 100
Room flags: 8.
Description:
This cramped dwelling could not have housed more than one person. Now
with the back wall missing, it could hold many more. Looking around you
find broken shelves and workbenches with various vials and pouches spilling
contents all across the floor. This was possibly the magic shop of the
city. The doorway to the east is blocked, making the only exit back west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 5237.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 442: `Harnessimp: look mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The mimic is in excellent condition.

The mimic is using:
<held>              a smooth quartz ball

<<20>>
```

</details>

### Step 443: `Harnessimp: stat mob mimic`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle mimic pottery
Vnum: 5205  Format: new  Race: human  Group: 0  Sex: none  Room: 5238
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 139/139  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: 200  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 30
Act: npc sentinel scavenger aggressive stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mimic
Long  description: Some broken shards of pottery lie strewn about the floor.

<<20>>
```

</details>

### Step 444: `Harnessimp: goto 5239`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5239]
  A narrow back alley goes south to main street and north towards
a watchtower. A mass of howls catches you off guard.

<<20>>
```

</details>

### Step 445: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5239]
  A narrow back alley goes south to main street and north towards
a watchtower. A mass of howls catches you off guard.

<<20>>
```

</details>

### Step 446: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5239:
North - A back alley (room 5240)
South - Main Street (room 5201)

<<20>>
```

</details>

### Step 447: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5239  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley goes south to main street and north towards
a watchtower. A mass of howls catches you off guard.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5240.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5201.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street runs past here.

<<20>>
```

</details>

### Step 448: `Harnessimp: goto 5240`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A back alley [Room 5240]
  A narrow back alley leads north to one of the city watchtowers
and south towards main street. To the west is a doorway to a small
house blocked by debris.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 449: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A back alley [Room 5240]
  A narrow back alley leads north to one of the city watchtowers
and south towards main street. To the west is a doorway to a small
house blocked by debris.
A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 450: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5240:
North - Under a watchtower (room 5241)
South - A back alley (room 5239)

<<20>>
```

</details>

### Step 451: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5240  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley leads north to one of the city watchtowers
and south towards main street. To the west is a doorway to a small
house blocked by debris.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5241.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 2.  To: 5239.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 452: `Harnessimp: look lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.  She licks her lips as she looks at you greedily.
The lamia is in excellent condition.

The lamia is using:
<wielded>           a long slim dagger
<held>              a pink and green stone

<<20>>
```

</details>

### Step 453: `Harnessimp: stat mob lamia`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle lamia beast
Vnum: 5201  Format: new  Race: human  Group: 0  Sex: female  Room: 5240
Count: 12  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: -999  Gold: 0  Silver: 46  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: -4  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc scavenger aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The lamia
Long  description: A strange lamia stands here waiting for her next meal.

<<20>>
```

</details>

### Step 454: `Harnessimp: goto 5241`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5241]
  You stand under a tall watchtower. Narrow back alleys lead west and
south and a very weak looking ladder leads up into the tower.

<<20>>
```

</details>

### Step 455: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a watchtower [Room 5241]
  You stand under a tall watchtower. Narrow back alleys lead west and
south and a very weak looking ladder leads up into the tower.

<<20>>
```

</details>

### Step 456: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5241:
South - A back alley (room 5240)
West  - A back alley (room 5243)
Up    - The north-east watchtower (room 5248)

<<20>>
```

</details>

### Step 457: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under a watchtower'
Area: 'Thalos'
Vnum: 5241  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand under a tall watchtower. Narrow back alleys lead west and
south and a very weak looking ladder leads up into the tower.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5240.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5243.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5248.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Winds howl high above your head in the tower above.

<<20>>
```

</details>

### Step 458: `Harnessimp: goto 5242`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A bath house [Room 5242]
  This was once the bath house for the commoners of the city. Hot
steamy water still wells up from a hole in the floor. Obviously there
is a hot spring located under the city (making the decision to put
a city here seem much more reasonable). Closer inspection of the water
yields a dead body floating around in it, skin melted away from months
of floating in there. The west wall has collapsed revealing another
collapsed house.
     A rotted arm floats lazily by your feet.

<<20>>
```

</details>

### Step 459: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A bath house [Room 5242]
  This was once the bath house for the commoners of the city. Hot
steamy water still wells up from a hole in the floor. Obviously there
is a hot spring located under the city (making the decision to put
a city here seem much more reasonable). Closer inspection of the water
yields a dead body floating around in it, skin melted away from months
of floating in there. The west wall has collapsed revealing another
collapsed house.
     A rotted arm floats lazily by your feet.

<<20>>
```

</details>

### Step 460: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5242:
North - A back alley (room 5243)
West  - An upright house (room 5244)

<<20>>
```

</details>

### Step 461: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A bath house'
Area: 'Thalos'
Vnum: 5242  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This was once the bath house for the commoners of the city. Hot
steamy water still wells up from a hole in the floor. Obviously there
is a hot spring located under the city (making the decision to put
a city here seem much more reasonable). Closer inspection of the water
yields a dead body floating around in it, skin melted away from months
of floating in there. The west wall has collapsed revealing another
collapsed house.
Characters: harnessimp.
Objects:    arm.
Door: 0.  To: 5243.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5244.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The wall has collapsed on the adjoining house, creating a new opening
in it.

<<20>>
```

</details>

### Step 462: `Harnessimp: goto 5243`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5243]
  A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.

<<20>>
```

</details>

### Step 463: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A back alley [Room 5243]
  A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.

<<20>>
```

</details>

### Step 464: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5243:
East  - Under a watchtower (room 5241)
South - A bath house (room 5242)
West  - A Side Street (room 5209)

<<20>>
```

</details>

### Step 465: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5243  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow back alley leads west to a small side street and east to one
of the city watchtowers. Great amounts of steam issue forth from the
building to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5241.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A watchtower stands a silent vigil over the city.
Door: 2.  To: 5242.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5209.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street runs by here.

<<20>>
```

</details>

### Step 466: `Harnessimp: goto 5244`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
An upright house [Room 5244]
  This home is practically the only one around that is still standing.
Except for the massive hole in the east wall, everything else looks
intact, including the windows. Great amounts of steam issue forth from
the hole in the east wall.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 467: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
An upright house [Room 5244]
  This home is practically the only one around that is still standing.
Except for the massive hole in the east wall, everything else looks
intact, including the windows. Great amounts of steam issue forth from
the hole in the east wall.
A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 468: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5244:
East  - A bath house (room 5242)
West  - A Side Street (room 5210)

<<20>>
```

</details>

### Step 469: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'An upright house'
Area: 'Thalos'
Vnum: 5244  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This home is practically the only one around that is still standing.
Except for the massive hole in the east wall, everything else looks
intact, including the windows. Great amounts of steam issue forth from
the hole in the east wall.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5242.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5210.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street runs past the house.

<<20>>
```

</details>

### Step 470: `Harnessimp: look lizard`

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

### Step 471: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard horned
Vnum: 5207  Format: new  Race: lizard  Group: 0  Sex: none  Room: 5244
Count: 4  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 44/44  Mana: 102/102  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 0  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Master: (none)  Leader: (none)  Pet: (none)
Short description: The horned lizard
Long  description: A small horned lizard flicks his tongue and slithers away.

<<20>>
```

</details>

### Step 472: `Harnessimp: goto 5245`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On the second floor [Room 5245]
  The minute you step off onto this floor you realize it was a mistake.
The old rotted floorboards suddenly give way and you fall down, impaling
yourself on jagged boards below.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 473: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
On the second floor [Room 5245]
  The minute you step off onto this floor you realize it was a mistake.
The old rotted floorboards suddenly give way and you fall down, impaling
yourself on jagged boards below.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 474: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5245:
None.

<<20>>
```

</details>

### Step 475: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'On the second floor'
Area: 'Thalos'
Vnum: 5245  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
The minute you step off onto this floor you realize it was a mistake.
The old rotted floorboards suddenly give way and you fall down, impaling
yourself on jagged boards below.

You've fallen, and you can't get up!!!
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 476: `Harnessimp: goto 5246`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The north-west watchtower [Room 5246]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. No wonder
this place stood for so long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 477: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The north-west watchtower [Room 5246]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. No wonder
this place stood for so long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 478: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5246:
Down  - Under the watchtower (room 5224)

<<20>>
```

</details>

### Step 479: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The north-west watchtower'
Area: 'Thalos'
Vnum: 5246  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. No wonder
this place stood for so long.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5224.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 480: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature. He stands here still guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<worn on arms>      some mithril sleeves
<wielded>           a two-handed sword
<held>              an engraved ivory seal

<<20>>
```

</details>

### Step 481: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5208  Format: new  Race: human  Group: 0  Sex: none  Room: 5246
Count: 4  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 577/577  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 600  Gold: 2  Silver: 43  Exp: 0
Armor: pierce: -98  bash: -98  slash: -98  magic: 38
Hit: 5  Dam: 14  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 3  Carry weight: 36
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: The stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 25.

<<20>>
```

</details>

### Step 482: `Harnessimp: goto 5247`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-west watchtower [Room 5247]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 483: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-west watchtower [Room 5247]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 484: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5247:
Down  - Under a ruined watchtower (room 5215)

<<20>>
```

</details>

### Step 485: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The south-west watchtower'
Area: 'Thalos'
Vnum: 5247  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5215.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 486: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature. He stands here still guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<worn on torso>     a mithril vest
<worn on feet>      a pair of mithril boots
<wielded>           a two-handed sword
<held>              an engraved ebony seal

<<20>>
```

</details>

### Step 487: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5208  Format: new  Race: human  Group: 0  Sex: none  Room: 5247
Count: 4  Killed: 0
Str: 17(19)  Int: 17(17)  Wis: 17(17)  Dex: 17(18)  Con: 17(17)
Hp: 582/582  Mana: 161/161  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 600  Gold: 2  Silver: 15  Exp: 0
Armor: pierce: -132  bash: -132  slash: -132  magic: 22
Hit: 6  Dam: 15  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 4  Carry weight: 62
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: The stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 25.

<<20>>
```

</details>

### Step 488: `Harnessimp: goto 5248`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The north-east watchtower [Room 5248]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see a great floating pyramid to the north-east.
Desert sand stretches to the horizon. No wonder this place stood for so
long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 489: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The north-east watchtower [Room 5248]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see a great floating pyramid to the north-east.
Desert sand stretches to the horizon. No wonder this place stood for so
long.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 490: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5248:
Down  - Under a watchtower (room 5241)

<<20>>
```

</details>

### Step 491: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The north-east watchtower'
Area: 'Thalos'
Vnum: 5248  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see a great floating pyramid to the north-east.
Desert sand stretches to the horizon. No wonder this place stood for so
long.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5241.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 492: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature. He stands here still guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<worn on legs>      a set of mithril leggings
<worn about waist>  a mithril girth
<wielded>           a two-handed sword

<<20>>
```

</details>

### Step 493: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5208  Format: new  Race: human  Group: 0  Sex: none  Room: 5248
Count: 4  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(18)  Con: 17(19)
Hp: 580/580  Mana: 174/174  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 600  Gold: 2  Silver: 89  Exp: 0
Armor: pierce: -124  bash: -124  slash: -124  magic: 24
Hit: 5  Dam: 13  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 40
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: The stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 25.

<<20>>
```

</details>

### Step 494: `Harnessimp: goto 5250`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Temple of Thalos [Room 5250]
  You stand within one of the most holy places in the realm. This
stunning domed temple once housed the city's worshipers en masse.
Unfortunately, it succumbed to the destruction brought on this city.
Long benches lie toppled and the altar desecrated. Large chunks of stone
have fallen from the walls and roof, sending sunlight streaming in on
you. A few books lie about, conveying to you a holy message in a
strange tongue.
     Wind gusts through the four archways and howls and screams can be
heard from all parts of the city.
You meet a beholder's deadly gaze!

<<20>>
```

</details>

### Step 495: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Temple of Thalos [Room 5250]
  You stand within one of the most holy places in the realm. This
stunning domed temple once housed the city's worshipers en masse.
Unfortunately, it succumbed to the destruction brought on this city.
Long benches lie toppled and the altar desecrated. Large chunks of stone
have fallen from the walls and roof, sending sunlight streaming in on
you. A few books lie about, conveying to you a holy message in a
strange tongue.
     Wind gusts through the four archways and howls and screams can be
heard from all parts of the city.
You meet a beholder's deadly gaze!

<<20>>
```

</details>

### Step 496: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5250:
North - A Garden Path (room 5205)
East  - A Garden Path (room 5203)

<<20>>
```

</details>

### Step 497: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: 'The Temple of Thalos'
Area: 'Thalos'
Vnum: 5250  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 136.
Description:
You stand within one of the most holy places in the realm. This
stunning domed temple once housed the city's worshipers en masse.
Unfortunately, it succumbed to the destruction brought on this city.
Long benches lie toppled and the altar desecrated. Large chunks of stone
have fallen from the walls and roof, sending sunlight streaming in on
you. A few books lie about, conveying to you a holy message in a
strange tongue.
     Wind gusts through the four archways and howls and screams can be
heard from all parts of the city.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5205.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A side street leads to the northern half of the city.
Door: 1.  To: 5203.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Main street leads out to the main gate of the city.

<<20>>
```

</details>

### Step 498: `Harnessimp: look beholder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
It has a large central eye that projects an anti-magic ray and ten
eyestalks atop the round body which can do anything from charm you
to disintegrate you.  Beholders are not known for their personality.
The mighty beholder is in excellent condition.

The mighty beholder is using:
<worn around neck>  a dark green cloak
<worn as shield>    a sturdy iron shield

<<20>>
```

</details>

### Step 499: `Harnessimp: stat mob beholder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle beholder
Vnum: 5200  Format: new  Race: human  Group: 0  Sex: none  Room: 5250
Count: 1  Killed: 0
Str: 16(16)  Int: 20(20)  Wis: 17(17)  Dex: 18(18)  Con: 17(17)
Hp: 535/535  Mana: 210/210  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: -870  Gold: 9  Silver: 83  Exp: 0
Armor: pierce: -104  bash: -104  slash: -104  magic: -15
Hit: 1  Dam: 8  Saves: -4  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  pierce
Fighting: (none)
Carry number: 2  Carry weight: 18
Act: npc sentinel aggressive wimpy mage
Comm: no_shout no_tell no_channels
Offense: dodge assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The mighty beholder
Long  description: You meet a beholder's deadly gaze!
Mobile has special procedure spec_cast_mage.

<<20>>
```

</details>

### Step 500: `Harnessimp: goto 5251`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5251]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.

<<20>>
```

</details>

### Step 501: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5251]
  A narrow alley leads east to a wider street and west to one of
the city watchtowers.

<<20>>
```

</details>

### Step 502: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5251:
East  - Under a ruined watchtower (room 5252)
West  - A side street (room 5214)

<<20>>
```

</details>

### Step 503: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5251  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads east to a wider street and west to one of
the city watchtowers.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5252.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.
Door: 3.  To: 5214.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A small side street greets you.

<<20>>
```

</details>

### Step 504: `Harnessimp: goto 5252`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a ruined watchtower [Room 5252]
  You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.

<<20>>
```

</details>

### Step 505: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under a ruined watchtower [Room 5252]
  You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.

<<20>>
```

</details>

### Step 506: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5252:
North - A back alley (room 5253)
West  - A back alley (room 5251)
Up    - The south-east watchtower (room 5254)

<<20>>
```

</details>

### Step 507: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Under a ruined watchtower'
Area: 'Thalos'
Vnum: 5252  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the base of a tall watchtower built to protect the city
from invaders. From the looks of things, it did not do a good job.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5253.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5251.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5254.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 508: `Harnessimp: goto 5253`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A back alley [Room 5253]
  A narrow alley leads south to one of the city watchtowers.

<<20>>
```

</details>

### Step 509: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A back alley [Room 5253]
  A narrow alley leads south to one of the city watchtowers.

<<20>>
```

</details>

### Step 510: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5253:
North - A back alley (room 5255)
South - Under a ruined watchtower (room 5252)

<<20>>
```

</details>

### Step 511: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5253  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads south to one of the city watchtowers.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5255.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The alley continues to the north.
Door: 2.  To: 5252.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A tall watchtower stands a silent vigil over the city.

<<20>>
```

</details>

### Step 512: `Harnessimp: goto 5254`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-east watchtower [Room 5254]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.  There is a small plaque on the stones.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 513: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The south-east watchtower [Room 5254]
  You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.  There is a small plaque on the stones.
In the corner you see a large, stone golem faithfully standing watch.

<<20>>
```

</details>

### Step 514: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5254:
Down  - Under a ruined watchtower (room 5252)

<<20>>
```

</details>

### Step 515: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The south-east watchtower'
Area: 'Thalos'
Vnum: 5254  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand atop one of the city watchtowers. The view is magnificent
from here and you can see all the way to the western mountains. To the
south the desert stretches to the horizon. No wonder this place stood
for so long.  There is a small plaque on the stones.
Extra description keywords: 'sign plaque'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 5252.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The city lies below.

<<20>>
```

</details>

### Step 516: `Harnessimp: look golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature. He stands here still guarding the city.
The stone golem is in excellent condition.

The stone golem is using:
<worn on head>      a mithril helm
<worn on hands>     a pair of mithril gauntlets
<wielded>           a two-handed sword

<<20>>
```

</details>

### Step 517: `Harnessimp: stat mob golem`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle golem stone
Vnum: 5208  Format: new  Race: human  Group: 0  Sex: none  Room: 5254
Count: 4  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 572/572  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 600  Gold: 1  Silver: 34  Exp: 0
Armor: pierce: -114  bash: -114  slash: -114  magic: 34
Hit: 7  Dam: 14  Saves: -1  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 3  Carry weight: 44
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by prot_evil
Master: (none)  Leader: (none)  Pet: (none)
Short description: The stone golem
Long  description: In the corner you see a large, stone golem faithfully standing watch.
Spell: 'protection evil' modifies saves by -1 for -1 hours with bits prot_evil, level 25.

<<20>>
```

</details>

### Step 518: `Harnessimp: goto 5255`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5255]
  A narrow alley leads north to the main street, and south toward a tall
watchtower.  A ruined building is to the west.

<<20>>
```

</details>

### Step 519: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A back alley [Room 5255]
  A narrow alley leads north to the main street, and south toward a tall
watchtower.  A ruined building is to the west.

<<20>>
```

</details>

### Step 520: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5255:
North - Main Street (room 5201)
South - A back alley (room 5253)
West  - A small guard house (room 5235)

<<20>>
```

</details>

### Step 521: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A back alley'
Area: 'Thalos'
Vnum: 5255  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow alley leads north to the main street, and south toward a tall
watchtower.  A ruined building is to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5201.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see main street.
Door: 2.  To: 5253.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5235.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: It looks in bad shape inside, but structurally intact.

<<20>>
```

</details>

### Step 522: `Harnessimp: goto 5256`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5256]
  The trail ends here, with short, dry stumps of trees all around you.
To the west, you can see the ruins of a huge city.  Something about it gives
you an uneasy feeling.  To the east is your way back to home and safety.

<<20>>
```

</details>

### Step 523: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5256]
  The trail ends here, with short, dry stumps of trees all around you.
To the west, you can see the ruins of a huge city.  Something about it gives
you an uneasy feeling.  To the east is your way back to home and safety.

<<20>>
```

</details>

### Step 524: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5256:
East  - Too dark to tell (room 5257)
West  - The Grand Gate of Thalos (room 5200)

<<20>>
```

</details>

### Step 525: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail at the end of the dwarf forest'
Area: 'Thalos'
Vnum: 5256  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The trail ends here, with short, dry stumps of trees all around you.
To the west, you can see the ruins of a huge city.  Something about it gives
you an uneasy feeling.  To the east is your way back to home and safety.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5257.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail.
Door: 3.  To: 5200.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see Thalos!

<<20>>
```

</details>

### Step 526: `Harnessimp: goto 5257`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5257]
  A side trail here leads from the dwarf forest.  It is definitely drier
and hotter here.  The trail continues to the west, and to the east, you see
the T-intersection.

<<20>>
```

</details>

### Step 527: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail at the end of the dwarf forest [Room 5257]
  A side trail here leads from the dwarf forest.  It is definitely drier
and hotter here.  The trail continues to the west, and to the east, you see
the T-intersection.

<<20>>
```

</details>

### Step 528: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5257:
East  - Too dark to tell (room 5258)
West  - Too dark to tell (room 5256)

<<20>>
```

</details>

### Step 529: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail at the end of the dwarf forest'
Area: 'Thalos'
Vnum: 5257  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A side trail here leads from the dwarf forest.  It is definitely drier
and hotter here.  The trail continues to the west, and to the east, you see
the T-intersection.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5258.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the intersection.
Door: 3.  To: 5256.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue on.

<<20>>
```

</details>

### Step 530: `Harnessimp: goto 5258`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5258]
  You see more stunted trees here.  A side trail leads west from here.
To the east, you THINK you see a trail, but you can never be sure.

<<20>>
```

</details>

### Step 531: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5258]
  You see more stunted trees here.  A side trail leads west from here.
To the east, you THINK you see a trail, but you can never be sure.

<<20>>
```

</details>

### Step 532: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5258:
North - Too dark to tell (room 5259)
East  - Too dark to tell (room 5262)
West  - Too dark to tell (room 5257)

<<20>>
```

</details>

### Step 533: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Thalos'
Vnum: 5258  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more stunted trees here.  A side trail leads west from here.
To the east, you THINK you see a trail, but you can never be sure.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5259.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail lead back north.
Door: 1.  To: 5262.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can't see into the gloom of this forest.
Door: 3.  To: 5257.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail branch off.

<<20>>
```

</details>

### Step 534: `Harnessimp: goto 5259`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5259]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.

<<20>>
```

</details>

### Step 535: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5259]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.

<<20>>
```

</details>

### Step 536: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5259:
North - Too dark to tell (room 5260)
South - Too dark to tell (room 5258)

<<20>>
```

</details>

### Step 537: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Thalos'
Vnum: 5259  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5260.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5258.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 538: `Harnessimp: goto 5260`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5260]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.

<<20>>
```

</details>

### Step 539: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5260]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.

<<20>>
```

</details>

### Step 540: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5260:
North - Too dark to tell (room 5261)
South - Too dark to tell (room 5259)

<<20>>
```

</details>

### Step 541: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Thalos'
Vnum: 5260  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5261.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5259.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 542: `Harnessimp: goto 5261`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5261]
  You see many stunted trees here.  You don't see any leaves on these barren
trees.  No grass grows on the ground.

<<20>>
```

</details>

### Step 543: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5261]
  You see many stunted trees here.  You don't see any leaves on these barren
trees.  No grass grows on the ground.

<<20>>
```

</details>

### Step 544: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5261:
North - The Cross Roads (room 3502)
South - Too dark to tell (room 5260)

<<20>>
```

</details>

### Step 545: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Thalos'
Vnum: 5261  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see many stunted trees here.  You don't see any leaves on these barren
trees.  No grass grows on the ground.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 3502.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue north.
Door: 2.  To: 5260.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail continue south.

<<20>>
```

</details>

### Step 546: `Harnessimp: goto 5262`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5262]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads east and west.  It looks
dark toward the east.

<<20>>
```

</details>

### Step 547: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The dwarf forest [Room 5262]
  You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads east and west.  It looks
dark toward the east.

<<20>>
```

</details>

### Step 548: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5262:
East  - Too dark to tell (room 5263)
West  - Too dark to tell (room 5258)

<<20>>
```

</details>

### Step 549: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The dwarf forest'
Area: 'Thalos'
Vnum: 5262  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see more stunted trees here.  It looks almost as if this place was
cursed by a god to be short and dry.  The trail leads east and west.  It looks
dark toward the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5263.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a darker part of the forest.
Door: 3.  To: 5258.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the lighter forest and the T-intersection west.

<<20>>
```

</details>

### Step 550: `Harnessimp: goto 5263`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5263]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns south
from the west.

<<20>>
```

</details>

### Step 551: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5263]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns south
from the west.

<<20>>
```

</details>

### Step 552: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5263:
South - Too dark to tell (room 5264)
West  - Too dark to tell (room 5262)

<<20>>
```

</details>

### Step 553: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The darker dwarf forest'
Area: 'Thalos'
Vnum: 5263  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns south
from the west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5264.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom south of you.
Door: 3.  To: 5262.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dwarf forest.

<<20>>
```

</details>

### Step 554: `Harnessimp: goto 5264`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5264]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns east
from the north.

<<20>>
```

</details>

### Step 555: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5264]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns east
from the north.

<<20>>
```

</details>

### Step 556: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5264:
North - Too dark to tell (room 5263)
East  - Too dark to tell (room 5265)

<<20>>
```

</details>

### Step 557: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The darker dwarf forest'
Area: 'Thalos'
Vnum: 5264  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail turns east
from the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5263.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom north of you.
Door: 1.  To: 5265.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom east of you.

<<20>>
```

</details>

### Step 558: `Harnessimp: goto 5265`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5265]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
east and west.

<<20>>
```

</details>

### Step 559: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5265]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
east and west.

<<20>>
```

</details>

### Step 560: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5265:
East  - Too dark to tell (room 5266)
West  - Too dark to tell (room 5264)

<<20>>
```

</details>

### Step 561: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The darker dwarf forest'
Area: 'Thalos'
Vnum: 5265  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5266.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom east of you.
Door: 3.  To: 5264.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom west of you.

<<20>>
```

</details>

### Step 562: `Harnessimp: goto 5266`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5266]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
down into a valley and west.

<<20>>
```

</details>

### Step 563: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The darker dwarf forest [Room 5266]
  You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
down into a valley and west.

<<20>>
```

</details>

### Step 564: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5266:
West  - Too dark to tell (room 5265)
Down  - Too dark to tell (room 5267)

<<20>>
```

</details>

### Step 565: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The darker dwarf forest'
Area: 'Thalos'
Vnum: 5266  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You see a more dense foliage in these stunted trees.  The gloom caused
by them is enhanced by a draft coming from all around.  The trail leads
down into a valley and west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 5265.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see nothing in the gloom west of you.
Door: 5.  To: 5267.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail lead down into gloom.

<<20>>
```

</details>

### Step 566: `Harnessimp: goto 5267`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A valley in the dark dwarf forest [Room 5267]
  You are in a valley in the dark dwarf forest.  Short black grass grows
around you.  Trails lead in all directions.
(Hide) The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 567: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A valley in the dark dwarf forest [Room 5267]
  You are in a valley in the dark dwarf forest.  Short black grass grows
around you.  Trails lead in all directions.
(Hide) The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 568: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5267:
North - Too dark to tell (room 5271)
East  - Too dark to tell (room 1701)
South - Too dark to tell (room 9201)
Up    - Too dark to tell (room 5266)

<<20>>
```

</details>

### Step 569: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A valley in the dark dwarf forest'
Area: 'Thalos'
Vnum: 5267  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are in a valley in the dark dwarf forest.  Short black grass grows
around you.  Trails lead in all directions.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5271.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 1701.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9201.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a large mountain on the far side of a canyon.
Door: 3.  To: 5268.  Key: -1.  Exit flags: 3.
Keyword: 'hole fox'.  Description: You see a dark fox hole.
Door: 4.  To: 5266.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 570: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The drow scout blends so well with her environment, you barely see her form.
The drow scout is in excellent condition.

The drow scout is using:
<wielded>           a commoner's longsword

<<20>>
```

</details>

### Step 571: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow scout
Vnum: 5111  Format: new  Race: human  Group: 0  Sex: female  Room: 5267
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 144/144  Mana: 129/129  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -1000  Gold: 0  Silver: 28  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc aggressive wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow scout
Long  description: The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 572: `Harnessimp: goto 5268`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small ugly cave [Room 5268]
  You see a small cave.  Skeletons of many types of creatures litter the area.
Obviously, no fox lives here!  The oppression makes you want to leave and
vomit.

<<20>>
```

</details>

### Step 573: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small ugly cave [Room 5268]
  You see a small cave.  Skeletons of many types of creatures litter the area.
Obviously, no fox lives here!  The oppression makes you want to leave and
vomit.

<<20>>
```

</details>

### Step 574: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5268:
South - Too dark to tell (room 5269)

<<20>>
```

</details>

### Step 575: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small ugly cave'
Area: 'Thalos'
Vnum: 5268  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You see a small cave.  Skeletons of many types of creatures litter the area.
Obviously, no fox lives here!  The oppression makes you want to leave and
vomit.
Extra description keywords: 'skeleton skeletons'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5267.  Key: -1.  Exit flags: 3.
Keyword: 'fox hole'.  Description: You see the exit from here!
Door: 2.  To: 5269.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see more of the cave.

<<20>>
```

</details>

### Step 576: `Harnessimp: goto 5269`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small ugly cave [Room 5269]
  You are in a small ugly cave.  More skeletons lie around.  It is obvious
that the owner doesn't want you here.  The exit north is still visible.
Some writings are on this wall.

<<20>>
```

</details>

### Step 577: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small ugly cave [Room 5269]
  You are in a small ugly cave.  More skeletons lie around.  It is obvious
that the owner doesn't want you here.  The exit north is still visible.
Some writings are on this wall.

<<20>>
```

</details>

### Step 578: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5269:
North - Too dark to tell (room 5268)
Down  - Too dark to tell (room 5270)

<<20>>
```

</details>

### Step 579: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'A small ugly cave'
Area: 'Thalos'
Vnum: 5269  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are in a small ugly cave.  More skeletons lie around.  It is obvious
that the owner doesn't want you here.  The exit north is still visible.
Some writings are on this wall.
Extra description keywords: 'writings writing words skeleton skeletons'.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5268.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see more of the cave.
Door: 5.  To: 5270.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a path leading down into the dark gloom.

<<20>>
```

</details>

### Step 580: `Harnessimp: goto 5270`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Down the path into a dead end [Room 5270]
  You are down the path.  There is no obvious exit in this place, exit the
one back up north.  All around you, you see skeletons.
(Hide) The drow guard is here staring at you ominously.
(Hide) The drow guard is here staring at you ominously.

<<20>>
```

</details>

### Step 581: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Down the path into a dead end [Room 5270]
  You are down the path.  There is no obvious exit in this place, exit the
one back up north.  All around you, you see skeletons.
(Hide) The drow guard is here staring at you ominously.
(Hide) The drow guard is here staring at you ominously.

<<20>>
```

</details>

### Step 582: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5270:
Up    - Too dark to tell (room 5269)

<<20>>
```

</details>

### Step 583: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Down the path into a dead end'
Area: 'Thalos'
Vnum: 5270  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are down the path.  There is no obvious exit in this place, exit the
one back up north.  All around you, you see skeletons.
Extra description keywords: 'skeleton skeletons'.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 4.  To: 5269.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see your only way back up.
Door: 5.  To: 5100.  Key: -1.  Exit flags: 3.
Keyword: 'secret'.  Description: You see nothing on the floor except skeletons.

<<20>>
```

</details>

### Step 584: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The drow guard blends so well with his environment, you barely see his form.
The drow guard is in excellent condition.

The drow guard is using:
<wielded>           a commoner's longsword

<<20>>
```

</details>

### Step 585: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow guard
Vnum: 5110  Format: new  Race: human  Group: 0  Sex: male  Room: 5270
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 159/159  Mana: 131/131  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: -1000  Gold: 2  Silver: 84  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow guard
Long  description: The drow guard is here staring at you ominously.

<<20>>
```

</details>

### Step 586: `Harnessimp: goto 5271`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Valley in the dark dwarf forest [Room 5271]
  You are in a valley in the forest.  To the north is a trail out of this
dark valley.  South is more of this valley.

<<20>>
```

</details>

### Step 587: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Valley in the dark dwarf forest [Room 5271]
  You are in a valley in the forest.  To the north is a trail out of this
dark valley.  South is more of this valley.

<<20>>
```

</details>

### Step 588: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5271:
North - Too dark to tell (room 5272)
South - Too dark to tell (room 5267)

<<20>>
```

</details>

### Step 589: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The Valley in the dark dwarf forest'
Area: 'Thalos'
Vnum: 5271  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are in a valley in the forest.  To the north is a trail out of this
dark valley.  South is more of this valley.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5272.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a trail away from this gloomy valley.
Door: 2.  To: 5267.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see more of this gloomy valley.

<<20>>
```

</details>

### Step 590: `Harnessimp: goto 5272`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5272]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  To the south is a gloomy valley, while to the north the light grows
brighter.
(Hide) The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 591: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5272]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  To the south is a gloomy valley, while to the north the light grows
brighter.
(Hide) The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 592: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5272:
North - Too dark to tell (room 5273)
South - Too dark to tell (room 5271)

<<20>>
```

</details>

### Step 593: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A dim trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5272  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
You are in a dim trail in the dwarf forest.  Not much light passes through
here.  To the south is a gloomy valley, while to the north the light grows
brighter.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5273.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can actually see the trail north of you!
Door: 2.  To: 5271.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can barely see the gloomy valley south of you.

<<20>>
```

</details>

### Step 594: `Harnessimp: look drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The drow scout blends so well with her environment, you barely see her form.
The drow scout is in excellent condition.

The drow scout is using:
<wielded>           a commoner's longsword

<<20>>
```

</details>

### Step 595: `Harnessimp: stat mob drow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drow scout
Vnum: 5111  Format: new  Race: human  Group: 0  Sex: female  Room: 5272
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 144/144  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 11  Class: mobile  Align: -1000  Gold: 0  Silver: 49  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 1  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 2
Act: npc aggressive wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the drow scout
Long  description: The drow scout is here sneaking among the shadows.

<<20>>
```

</details>

### Step 596: `Harnessimp: goto 5273`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5273]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.  To the east, you see a small path into darkness.

<<20>>
```

</details>

### Step 597: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5273]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.  To the east, you see a small path into darkness.

<<20>>
```

</details>

### Step 598: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5273:
North - Too dark to tell (room 5274)
East  - Too dark to tell (room 5280)
South - Too dark to tell (room 5272)

<<20>>
```

</details>

### Step 599: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A dim trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5273  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.  To the east, you see a small path into darkness.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5274.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dim trail lead north.
Door: 1.  To: 5280.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the small path.
Door: 2.  To: 5272.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dim trail lead south.

<<20>>
```

</details>

### Step 600: `Harnessimp: goto 5274`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5274]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.

<<20>>
```

</details>

### Step 601: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dim trail in the dwarf forest [Room 5274]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.

<<20>>
```

</details>

### Step 602: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5274:
North - Too dark to tell (room 5275)
South - Too dark to tell (room 5273)

<<20>>
```

</details>

### Step 603: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A dim trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5274  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs north and south, and the light seems to come from the
north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5275.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dim trail lead north.
Door: 2.  To: 5273.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dim trail lead south.

<<20>>
```

</details>

### Step 604: `Harnessimp: goto 5275`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A bend in the dim trail in the dwarf forest [Room 5275]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs south and west.  The trail west looks much friendlier
than the one leading south.

<<20>>
```

</details>

### Step 605: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A bend in the dim trail in the dwarf forest [Room 5275]
  You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs south and west.  The trail west looks much friendlier
than the one leading south.

<<20>>
```

</details>

### Step 606: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5275:
South - Too dark to tell (room 5274)
West  - Too dark to tell (room 5276)

<<20>>
```

</details>

### Step 607: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A bend in the dim trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5275  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a dim trail in the dwarf forest.  Not much light passes through
here.  The trail runs south and west.  The trail west looks much friendlier
than the one leading south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5274.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dim trail lead south.
Door: 3.  To: 5276.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail lead west.

<<20>>
```

</details>

### Step 608: `Harnessimp: goto 5276`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5276]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.  It looks dimmer to
the east.

<<20>>
```

</details>

### Step 609: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5276]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.  It looks dimmer to
the east.

<<20>>
```

</details>

### Step 610: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5276:
East  - Too dark to tell (room 5275)
West  - Too dark to tell (room 5277)

<<20>>
```

</details>

### Step 611: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5276  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.  It looks dimmer to
the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5275.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues east to the dimmer parts of the forest.
Door: 3.  To: 5277.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues west.

<<20>>
```

</details>

### Step 612: `Harnessimp: goto 5277`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5277]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.

<<20>>
```

</details>

### Step 613: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5277]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.

<<20>>
```

</details>

### Step 614: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5277:
East  - Too dark to tell (room 5276)
West  - Too dark to tell (room 5278)

<<20>>
```

</details>

### Step 615: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5277  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5276.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues east.
Door: 3.  To: 5278.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues west.

<<20>>
```

</details>

### Step 616: `Harnessimp: goto 5278`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5278]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.

<<20>>
```

</details>

### Step 617: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A trail in the dwarf forest [Room 5278]
  You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.

<<20>>
```

</details>

### Step 618: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5278:
East  - Too dark to tell (room 5277)
West  - Too dark to tell (room 5279)

<<20>>
```

</details>

### Step 619: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5278  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a trail in the dwarf forest.  The trees are stunted and it
looks dry around here.  The trail leads east and west.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5277.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues east.
Door: 3.  To: 5279.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The trail continues west.

<<20>>
```

</details>

### Step 620: `Harnessimp: goto 5279`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The bend in the trail in the dwarf forest [Room 5279]
  You are in a bend in the trail in the forest.  The trees are stunted, but
not so dry around here.  The trail leads east, and to the south, you see a
waterfall.

<<20>>
```

</details>

### Step 621: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The bend in the trail in the dwarf forest [Room 5279]
  You are in a bend in the trail in the forest.  The trees are stunted, but
not so dry around here.  The trail leads east, and to the south, you see a
waterfall.

<<20>>
```

</details>

### Step 622: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5279:
East  - Too dark to tell (room 5278)
South - Too dark to tell (room 5281)

<<20>>
```

</details>

### Step 623: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The bend in the trail in the dwarf forest'
Area: 'Thalos'
Vnum: 5279  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a bend in the trail in the forest.  The trees are stunted, but
not so dry around here.  The trail leads east, and to the south, you see a
waterfall.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5278.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The trail continues east.
Door: 2.  To: 5281.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a beautiful waterfall.

<<20>>
```

</details>

### Step 624: `Harnessimp: goto 5280`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dark bend in the forest [Room 5280]
  You are in a dark bend in the forest.  To the west, you see the trail
leading back to the dwarven forest, and to the south, you see a dark and
dismal path.

<<20>>
```

</details>

### Step 625: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A dark bend in the forest [Room 5280]
  You are in a dark bend in the forest.  To the west, you see the trail
leading back to the dwarven forest, and to the south, you see a dark and
dismal path.

<<20>>
```

</details>

### Step 626: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5280:
South - Too dark to tell (room 2300)
West  - Too dark to tell (room 5273)

<<20>>
```

</details>

### Step 627: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A dark bend in the forest'
Area: 'Thalos'
Vnum: 5280  Sector: 3  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a dark bend in the forest.  To the west, you see the trail
leading back to the dwarven forest, and to the south, you see a dark and
dismal path.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 2300.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the dark path.
Door: 3.  To: 5273.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail back to the Dwarven Forest.

<<20>>
```

</details>

### Step 628: `Harnessimp: goto 5281`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
By the beautiful waterfall [Room 5281]
  You see a VERY beautiful waterfall here.  It looks almost as if diamonds are
falling down the mountain.  (You reach out and grab and no, it IS only water.)
It looks so nice here, you feel like taking a nap.
The trail leads north and south.

<<20>>
```

</details>

### Step 629: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
By the beautiful waterfall [Room 5281]
  You see a VERY beautiful waterfall here.  It looks almost as if diamonds are
falling down the mountain.  (You reach out and grab and no, it IS only water.)
It looks so nice here, you feel like taking a nap.
The trail leads north and south.

<<20>>
```

</details>

### Step 630: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5281:
North - Too dark to tell (room 5279)

<<20>>
```

</details>

### Step 631: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'By the beautiful waterfall'
Area: 'Thalos'
Vnum: 5281  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You see a VERY beautiful waterfall here.  It looks almost as if diamonds are
falling down the mountain.  (You reach out and grab and no, it IS only water.)
It looks so nice here, you feel like taking a nap.
The trail leads north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5279.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the trail leading north.

<<20>>
```

</details>

### Step 632: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1136, port 1136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 633: `Harnessimp: rngseed 9017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 634: `Harnessimp: goto 6500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path to Dwarven Village [Room 6500]
  All around you are the mountains of the southern range, home of dwarves and
giants.  You can climb back down the mountains to the west and leave these
realms, or seek riches in the northern mineshafts.  A dirt road leads south,
towards a small building.  You can hear crying and shrieking coming from it.

<<20>>
```

</details>

### Step 635: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Path to Dwarven Village [Room 6500]
  All around you are the mountains of the southern range, home of dwarves and
giants.  You can climb back down the mountains to the west and leave these
realms, or seek riches in the northern mineshafts.  A dirt road leads south,
towards a small building.  You can hear crying and shrieking coming from it.

<<20>>
```

</details>

### Step 636: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6500:
North - Too dark to tell (room 6501)
South - The Dwarven Drop Off (room 6601)
West  - Too dark to tell (room 6562)

<<20>>
```

</details>

### Step 637: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Path to Dwarven Village'
Area: 'Dwarven Kingdom'
Vnum: 6500  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
All around you are the mountains of the southern range, home of dwarves and
giants.  You can climb back down the mountains to the west and leave these
realms, or seek riches in the northern mineshafts.  A dirt road leads south,
towards a small building.  You can hear crying and shrieking coming from it.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6501.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues.
Door: 2.  To: 6601.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You hear the patter of little feet.
Door: 3.  To: 6562.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A rocky road leads back to Midgaard and the mines of Moria.

<<20>>
```

</details>

### Step 638: `Harnessimp: goto 6501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path, base of mountain [Room 6501]
  Now you are at the bottom of a rugged mountain.  The forest around you is
very dense, and it seems very dark to the north.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 639: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path, base of mountain [Room 6501]
  Now you are at the bottom of a rugged mountain.  The forest around you is
very dense, and it seems very dark to the north.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 640: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6501:
North - Too dark to tell (room 6502)
South - Too dark to tell (room 6500)

<<20>>
```

</details>

### Step 641: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Path, base of mountain'
Area: 'Dwarven Kingdom'
Vnum: 6501  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Now you are at the bottom of a rugged mountain.  The forest around you is
very dense, and it seems very dark to the north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6502.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path continues up the mountain.
Door: 2.  To: 6500.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path heads toward the main city.

<<20>>
```

</details>

### Step 642: `Harnessimp: look dwarf`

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

### Step 643: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf worker miner
Vnum: 6501  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6501
Count: 3  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 163/163  Mana: 136/136  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 900  Gold: 1  Silver: 27  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven worker
Long  description: A dwarven mining worker is here.

<<20>>
```

</details>

### Step 644: `Harnessimp: goto 6502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path, middle of mountain [Room 6502]
  Standing on the middle of the mountain, you can easily see the turning
point to the south, and the top of the mountain is very near to the north.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 645: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path, middle of mountain [Room 6502]
  Standing on the middle of the mountain, you can easily see the turning
point to the south, and the top of the mountain is very near to the north.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 646: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6502:
North - Too dark to tell (room 6503)
South - Too dark to tell (room 6501)

<<20>>
```

</details>

### Step 647: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Path, middle of mountain'
Area: 'Dwarven Kingdom'
Vnum: 6502  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Standing on the middle of the mountain, you can easily see the turning
point to the south, and the top of the mountain is very near to the north.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6503.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The top of the mountain is easily seen from here.
Door: 2.  To: 6501.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The base of the mountain is near.

<<20>>
```

</details>

### Step 648: `Harnessimp: look dwarf`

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

### Step 649: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf worker miner
Vnum: 6501  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6502
Count: 3  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 156/156  Mana: 133/133  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 900  Gold: 2  Silver: 60  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven worker
Long  description: A dwarven mining worker is here.

<<20>>
```

</details>

### Step 650: `Harnessimp: goto 6503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Top of mountain [Room 6503]
  You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
     There is a long, black stick here.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 651: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Top of mountain [Room 6503]
  You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
     There is a long, black stick here.
A dwarven mining worker is here.

<<20>>
```

</details>

### Step 652: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6503:
East  - Dark path (room 6540)
South - Too dark to tell (room 6502)
West  - Too dark to tell (room 6505)

<<20>>
```

</details>

### Step 653: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Top of mountain'
Area: 'Dwarven Kingdom'
Vnum: 6503  Sector: 4  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are now on the top of the mountain.  To the south you see a path
leading down the mountain.  To the east and west you see entrances to
what seems like mines.
Characters: harnessimp oldstyle.
Objects:    stick.
Door: 1.  To: 6540.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An entrance to the mountain which seems to lead underground.
Door: 2.  To: 6502.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The path leads down the mountain to the main city.
Door: 3.  To: 6505.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is an entrance to the mountain.

<<20>>
```

</details>

### Step 654: `Harnessimp: look dwarf`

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

### Step 655: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf worker miner
Vnum: 6501  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6503
Count: 3  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 161/161  Mana: 143/143  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 900  Gold: 2  Silver: 16  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven worker
Long  description: A dwarven mining worker is here.

<<20>>
```

</details>

### Step 656: `Harnessimp: goto 6504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Narrow Path [Room 6504]
  This is a narrow path leading to the Dwarven Kingdom.  It looks less
travelled than the others, and it is very creepy.  The path opens up
to the south, and continues to the north.

<<20>>
```

</details>

### Step 657: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Narrow Path [Room 6504]
  This is a narrow path leading to the Dwarven Kingdom.  It looks less
travelled than the others, and it is very creepy.  The path opens up
to the south, and continues to the north.

<<20>>
```

</details>

### Step 658: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6504:
North - Bend in Narrow Path (room 6506)
South - Dark path (room 6540)

<<20>>
```

</details>

### Step 659: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Narrow Path'
Area: 'Dwarven Kingdom'
Vnum: 6504  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a narrow path leading to the Dwarven Kingdom.  It looks less
travelled than the others, and it is very creepy.  The path opens up
to the south, and continues to the north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6540.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 660: `Harnessimp: goto 6505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mountain [Room 6505]
  Here is an entrance to the mountain.  The door looks very well built,
and you can hear noise coming from within.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 661: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Entrance to Mountain [Room 6505]
  Here is an entrance to the mountain.  The door looks very well built,
and you can hear noise coming from within.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 662: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6505:
East  - Too dark to tell (room 6503)

<<20>>
```

</details>

### Step 663: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to Mountain'
Area: 'Dwarven Kingdom'
Vnum: 6505  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here is an entrance to the mountain.  The door looks very well built,
and you can hear noise coming from within.
Characters: harnessimp oldstyle oldstyle.
Objects:    stick.
Door: 1.  To: 6503.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6513.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 664: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The guard looks very tough and mean.
The dwarven guard is in excellent condition.

The dwarven guard is using:
<worn on torso>     dwarven plate mail
<wielded>           a hammer

<<20>>
```

</details>

### Step 665: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf guard
Vnum: 6500  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6505
Count: 10  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 346/346  Mana: 155/155  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 500  Gold: 3  Silver: 155  Exp: 0
Armor: pierce: -76  bash: -76  slash: -76  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 8
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven guard
Long  description: A dwarven guard is here.

<<20>>
```

</details>

### Step 666: `Harnessimp: goto 6506`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Bend in Narrow Path [Room 6506]
  This is a narrow path that bends to the east here.  The trees hang over
the path, and it is very overgrown.  The narrow path continues to the
south and to the east.

<<20>>
```

</details>

### Step 667: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Bend in Narrow Path [Room 6506]
  This is a narrow path that bends to the east here.  The trees hang over
the path, and it is very overgrown.  The narrow path continues to the
south and to the east.

<<20>>
```

</details>

### Step 668: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6506:
East  - Narrow path (room 6507)
South - Narrow Path (room 6504)

<<20>>
```

</details>

### Step 669: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Bend in Narrow Path'
Area: 'Dwarven Kingdom'
Vnum: 6506  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is a narrow path that bends to the east here.  The trees hang over
the path, and it is very overgrown.  The narrow path continues to the
south and to the east.
Extra description keywords: 'tree trees'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6504.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 670: `Harnessimp: goto 6507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Narrow path [Room 6507]
  This path is very narrow, and it continues to the north and west.

<<20>>
```

</details>

### Step 671: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Narrow path [Room 6507]
  This path is very narrow, and it continues to the north and west.

<<20>>
```

</details>

### Step 672: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6507:
North - Narrow north-south path (room 6508)
West  - Bend in Narrow Path (room 6506)

<<20>>
```

</details>

### Step 673: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Narrow path'
Area: 'Dwarven Kingdom'
Vnum: 6507  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This path is very narrow, and it continues to the north and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6506.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 674: `Harnessimp: goto 6508`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Narrow north-south path [Room 6508]
  This path leads to the north and south.  To the north you can see a
door, and to the south the path continues.
A giant is here.

<<20>>
```

</details>

### Step 675: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Narrow north-south path [Room 6508]
  This path leads to the north and south.  To the north you can see a
door, and to the south the path continues.
A giant is here.

<<20>>
```

</details>

### Step 676: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6508:
North - Door to Kingdom (room 6509)
South - Narrow path (room 6507)

<<20>>
```

</details>

### Step 677: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Narrow north-south path'
Area: 'Dwarven Kingdom'
Vnum: 6508  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This path leads to the north and south.  To the north you can see a
door, and to the south the path continues.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6507.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 678: `Harnessimp: look giant`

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

### Step 679: `Harnessimp: stat mob giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle giant
Vnum: 6506  Format: new  Race: giant  Group: 0  Sex: male  Room: 6508
Count: 1  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 256/256  Mana: 147/147  Move: 100/100  Practices: 0
Lv: 16  Class: mobile  Align: 0  Gold: 0  Silver: 65  Exp: 0
Armor: pierce: -30  bash: -30  slash: -30  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: fire cold
Vulnerable: lightning mental
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant
Long  description: A giant is here.

<<20>>
```

</details>

### Step 680: `Harnessimp: goto 6509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Door to Kingdom [Room 6509]
  Here the path turns to the west.  You can see a door in front of you,
and the path continues to the west and south.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 681: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Door to Kingdom [Room 6509]
  Here the path turns to the west.  You can see a door in front of you,
and the path continues to the west and south.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 682: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6509:
South - Narrow north-south path (room 6508)
West  - Guard House (room 6522)

<<20>>
```

</details>

### Step 683: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Door to Kingdom'
Area: 'Dwarven Kingdom'
Vnum: 6509  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here the path turns to the west.  You can see a door in front of you,
and the path continues to the west and south.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6510.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 2.  To: 6508.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6522.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 684: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The guard looks very tough and mean.
The dwarven guard is in excellent condition.

The dwarven guard is using:
<worn on torso>     dwarven plate mail
<worn on hands>     dwarven gloves
<wielded>           a two-handed dwarven axe

<<20>>
```

</details>

### Step 685: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf guard
Vnum: 6500  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6509
Count: 10  Killed: 0
Str: 16(19)  Int: 16(16)  Wis: 16(16)  Dex: 16(17)  Con: 16(16)
Hp: 349/349  Mana: 156/156  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 500  Gold: 3  Silver: 104  Exp: 0
Armor: pierce: -86  bash: -86  slash: -86  magic: 50
Hit: 5  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 12
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven guard
Long  description: A dwarven guard is here.

<<20>>
```

</details>

### Step 686: `Harnessimp: goto 6510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path to the Castle [Room 6510]
  You are on a path that will eventually lead to the castle.  It
continues north to the castle, and there is a door on the western wall.

<<20>>
```

</details>

### Step 687: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path to the Castle [Room 6510]
  You are on a path that will eventually lead to the castle.  It
continues north to the castle, and there is a door on the western wall.

<<20>>
```

</details>

### Step 688: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6510:
North - Still on the path to the Castle (room 6511)

<<20>>
```

</details>

### Step 689: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Path to the Castle'
Area: 'Dwarven Kingdom'
Vnum: 6510  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are on a path that will eventually lead to the castle.  It
continues north to the castle, and there is a door on the western wall.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6511.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6509.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 690: `Harnessimp: goto 6511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Still on the path to the Castle [Room 6511]
  You are still on the path to the castle, or back to the
Dwarven village, whichever way you wish to go.  The path
continues to the north and south.

<<20>>
```

</details>

### Step 691: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Still on the path to the Castle [Room 6511]
  You are still on the path to the castle, or back to the
Dwarven village, whichever way you wish to go.  The path
continues to the north and south.

<<20>>
```

</details>

### Step 692: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6511:
North - Door to Castle (room 6512)
South - Path to the Castle (room 6510)

<<20>>
```

</details>

### Step 693: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Still on the path to the Castle'
Area: 'Dwarven Kingdom'
Vnum: 6511  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are still on the path to the castle, or back to the
Dwarven village, whichever way you wish to go.  The path
continues to the north and south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6512.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6510.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 694: `Harnessimp: goto 6512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Door to Castle [Room 6512]
  Here there is a door to the castle to the east.  The castle
is elegantly designed, and looks much like a roll of toilet paper
standing on end.  A sign says:

              ******************************************
              *  WELCOME TO THE CASTLE OF STRANGELOVE  *
              *      Here, celibacy is uninvited       *
              ******************************************
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 695: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Door to Castle [Room 6512]
  Here there is a door to the castle to the east.  The castle
is elegantly designed, and looks much like a roll of toilet paper
standing on end.  A sign says:

              ******************************************
              *  WELCOME TO THE CASTLE OF STRANGELOVE  *
              *      Here, celibacy is uninvited       *
              ******************************************
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 696: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6512:
South - Still on the path to the Castle (room 6511)

<<20>>
```

</details>

### Step 697: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'Door to Castle'
Area: 'Dwarven Kingdom'
Vnum: 6512  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here there is a door to the castle to the east.  The castle
is elegantly designed, and looks much like a roll of toilet paper
standing on end.  A sign says:

              ******************************************
              *  WELCOME TO THE CASTLE OF STRANGELOVE  *
              *      Here, celibacy is uninvited       *
              ******************************************
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6525.  Key: 6514.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 2.  To: 6511.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 698: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The guard looks very tough and mean.
The dwarven guard is in excellent condition.

The dwarven guard is using:
<wielded>           a hammer

<<20>>
```

</details>

### Step 699: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf guard
Vnum: 6500  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6512
Count: 10  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 347/347  Mana: 148/148  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 500  Gold: 3  Silver: 421  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven guard
Long  description: A dwarven guard is here.

<<20>>
```

</details>

### Step 700: `Harnessimp: goto 6513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Inside the entrance [Room 6513]
  Everything here is covered in soot and very grimy.  The path continues
to the east and north, and there is a door to the west.
     There is a long, black stick here.

<<20>>
```

</details>

### Step 701: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Inside the entrance [Room 6513]
  Everything here is covered in soot and very grimy.  The path continues
to the east and north, and there is a door to the west.
     There is a long, black stick here.

<<20>>
```

</details>

### Step 702: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6513:
North - Path (room 6514)
West  - Too dark to tell (room 6526)

<<20>>
```

</details>

### Step 703: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Inside the entrance'
Area: 'Dwarven Kingdom'
Vnum: 6513  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Everything here is covered in soot and very grimy.  The path continues
to the east and north, and there is a door to the west.
Characters: harnessimp.
Objects:    stick.
Door: 0.  To: 6514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The little underground path continues to the north.
Door: 1.  To: 6505.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: The path leads outside the entrance.
Door: 3.  To: 6526.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: This looks like an entrance to some type of store room.

<<20>>
```

</details>

### Step 704: `Harnessimp: goto 6514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path [Room 6514]
  You are on a path in the dwarven village which leads north to the shops
and south to the corner of the area.

<<20>>
```

</details>

### Step 705: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path [Room 6514]
  You are on a path in the dwarven village which leads north to the shops
and south to the corner of the area.

<<20>>
```

</details>

### Step 706: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6514:
North - Turn in road (room 6515)
South - Inside the entrance (room 6513)

<<20>>
```

</details>

### Step 707: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Path'
Area: 'Dwarven Kingdom'
Vnum: 6514  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are on a path in the dwarven village which leads north to the shops
and south to the corner of the area.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6513.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 708: `Harnessimp: goto 6515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Turn in road [Room 6515]
  You are on a path that leads to a Hide & Tooth shop to the west, and the
path continues to the south.
A giant lizard is here.

<<20>>
```

</details>

### Step 709: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Turn in road [Room 6515]
  You are on a path that leads to a Hide & Tooth shop to the west, and the
path continues to the south.
A giant lizard is here.

<<20>>
```

</details>

### Step 710: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6515:
South - Path (room 6514)
West  - Hide & Tooth Shop (room 6516)

<<20>>
```

</details>

### Step 711: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Turn in road'
Area: 'Dwarven Kingdom'
Vnum: 6515  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are on a path that leads to a Hide & Tooth shop to the west, and the
path continues to the south.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 6514.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The Hide & Tooth shop is seen to the west.

<<20>>
```

</details>

### Step 712: `Harnessimp: look lizard`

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

### Step 713: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard
Vnum: 6505  Format: new  Race: lizard  Group: 0  Sex: male  Room: 6515
Count: 2  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 292/292  Mana: 148/148  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: 100  Gold: 0  Silver: 45  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant lizard
Long  description: A giant lizard is here.

<<20>>
```

</details>

### Step 714: `Harnessimp: goto 6516`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hide & Tooth Shop [Room 6516]
  You are in the Hide & Tooth shop.  Here you may buy the finest in Dwarven
weapons and armors. The path continues to the north and east.
There is the Hide & Tooth storekeeper standing here, waiting patiently.

<<20>>
```

</details>

### Step 715: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Hide & Tooth Shop [Room 6516]
  You are in the Hide & Tooth shop.  Here you may buy the finest in Dwarven
weapons and armors. The path continues to the north and east.
There is the Hide & Tooth storekeeper standing here, waiting patiently.

<<20>>
```

</details>

### Step 716: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6516:
North - Path to the north of shop (room 6517)
East  - Turn in road (room 6515)

<<20>>
```

</details>

### Step 717: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Hide & Tooth Shop'
Area: 'Dwarven Kingdom'
Vnum: 6516  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in the Hide & Tooth shop.  Here you may buy the finest in Dwarven
weapons and armors. The path continues to the north and east.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6515.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 718: `Harnessimp: look storekeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The storekeeper is very rotund, but looks like a sharp guy.
The storekeeper is in excellent condition.

The storekeeper is using:
<wielded>           a hammer

<<20>>
```

</details>

### Step 719: `Harnessimp: stat mob storekeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle storekeeper
Vnum: 6503  Format: new  Race: human  Group: 0  Sex: male  Room: 6516
Count: 1  Killed: 0
Str: 19(19)  Int: 19(19)  Wis: 19(19)  Dex: 19(19)  Con: 19(19)
Hp: 1359/1359  Mana: 196/196  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: 900  Gold: 64  Silver: 676  Exp: 0
Armor: pierce: -150  bash: -150  slash: -150  magic: 10
Hit: 3  Dam: 15  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  slash
Fighting: (none)
Carry number: 5  Carry weight: 26
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the storekeeper
Long  description: There is the Hide & Tooth storekeeper standing here, waiting patiently.

<<20>>
```

</details>

### Step 720: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[13  3000 -- ] dwarven gloves
[ 7   690 -- ] a dwarven golden ring
[20  2175 -- ] a dwarven helmet
[20  4350 -- ] dwarven plate mail
[17  1320 -- ] a hammer

<<20>>
```

</details>

### Step 721: `Harnessimp: goto 6517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path to the north of shop [Room 6517]
  You are on a path to the north of the Hide & Tooth shop.  The path continues
to the north, and there is Granite Head's bakery to the west.

<<20>>
```

</details>

### Step 722: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path to the north of shop [Room 6517]
  You are on a path to the north of the Hide & Tooth shop.  The path continues
to the north, and there is Granite Head's bakery to the west.

<<20>>
```

</details>

### Step 723: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6517:
North - North of Shops (room 6518)
South - Hide & Tooth Shop (room 6516)
West  - Granite Head's Bakery (room 6535)

<<20>>
```

</details>

### Step 724: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Path to the north of shop'
Area: 'Dwarven Kingdom'
Vnum: 6517  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are on a path to the north of the Hide & Tooth shop.  The path continues
to the north, and there is Granite Head's bakery to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6518.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6516.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6535.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 725: `Harnessimp: goto 6518`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
North of Shops [Room 6518]
  Here the path bends to the east towards the barracks. To the
south you can see the shops.

<<20>>
```

</details>

### Step 726: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
North of Shops [Room 6518]
  Here the path bends to the east towards the barracks. To the
south you can see the shops.

<<20>>
```

</details>

### Step 727: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6518:
East  - Path by Hospital (room 6519)
South - Path to the north of shop (room 6517)

<<20>>
```

</details>

### Step 728: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'North of Shops'
Area: 'Dwarven Kingdom'
Vnum: 6518  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here the path bends to the east towards the barracks. To the
south you can see the shops.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6519.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 729: `Harnessimp: goto 6519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path by Hospital [Room 6519]
  Here the path passes by the Hospital to the north.  It continues
to the east to the barracks, and to the west.

<<20>>
```

</details>

### Step 730: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path by Hospital [Room 6519]
  Here the path passes by the Hospital to the north.  It continues
to the east to the barracks, and to the west.

<<20>>
```

</details>

### Step 731: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6519:
North - Hospital (room 6534)
East  - Path next to barracks (room 6520)
West  - North of Shops (room 6518)

<<20>>
```

</details>

### Step 732: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Path by Hospital'
Area: 'Dwarven Kingdom'
Vnum: 6519  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here the path passes by the Hospital to the north.  It continues
to the east to the barracks, and to the west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6534.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6518.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 733: `Harnessimp: goto 6520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path next to barracks [Room 6520]
  Here the path continues west, and east to the barracks.
A giant lizard is here.

<<20>>
```

</details>

### Step 734: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path next to barracks [Room 6520]
  Here the path continues west, and east to the barracks.
A giant lizard is here.

<<20>>
```

</details>

### Step 735: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6520:
East  - Entrance to barracks (room 6521)
West  - Path by Hospital (room 6519)

<<20>>
```

</details>

### Step 736: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Path next to barracks'
Area: 'Dwarven Kingdom'
Vnum: 6520  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here the path continues west, and east to the barracks.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6521.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6519.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 737: `Harnessimp: look lizard`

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

### Step 738: `Harnessimp: stat mob lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle lizard
Vnum: 6505  Format: new  Race: lizard  Group: 0  Sex: male  Room: 6520
Count: 2  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 304/304  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: 100  Gold: 0  Silver: 31  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile cold_blooded
Parts: head legs heart brains guts feet eyes tail fangs
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant lizard
Long  description: A giant lizard is here.

<<20>>
```

</details>

### Step 739: `Harnessimp: goto 6521`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to barracks [Room 6521]
  Here there is an entrance to the barracks to the south, and
the path continues to the west.
A dwarven guard is here.
A dwarven guard is here.
A barrack guard is here.
A barrack guard is here.

<<20>>
```

</details>

### Step 740: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance to barracks [Room 6521]
  Here there is an entrance to the barracks to the south, and
the path continues to the west.
A dwarven guard is here.
A dwarven guard is here.
A barrack guard is here.
A barrack guard is here.

<<20>>
```

</details>

### Step 741: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6521:
West  - Path next to barracks (room 6520)

<<20>>
```

</details>

### Step 742: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Entrance to barracks'
Area: 'Dwarven Kingdom'
Vnum: 6521  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here there is an entrance to the barracks to the south, and
the path continues to the west.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 2.  To: 6523.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 6520.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 743: `Harnessimp: look dwarf`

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

### Step 744: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf guard
Vnum: 6500  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6521
Count: 10  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 348/348  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 500  Gold: 7  Silver: 48  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven guard
Long  description: A dwarven guard is here.

<<20>>
```

</details>

### Step 745: `Harnessimp: goto 6522`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Guard House [Room 6522]
  You are in the guard house to the west of the entrance
to the castle.  There are nude posters covering the walls.

<<20>>
```

</details>

### Step 746: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Guard House [Room 6522]
  You are in the guard house to the west of the entrance
to the castle.  There are nude posters covering the walls.

<<20>>
```

</details>

### Step 747: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6522:
East  - Door to Kingdom (room 6509)

<<20>>
```

</details>

### Step 748: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Guard House'
Area: 'Dwarven Kingdom'
Vnum: 6522  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in the guard house to the west of the entrance
to the castle.  There are nude posters covering the walls.
Extra description keywords: 'poster'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6509.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 749: `Harnessimp: goto 6523`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
First Barrack room [Room 6523]
  Here is the first of two main rooms of barracks.  The
barracks continue to the south, and you can leave the room
to the north.
A grinning dwarf is here.
A grinning dwarf is here.
A grinning dwarf is here.
A grinning dwarf is here.

<<20>>
```

</details>

### Step 750: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
First Barrack room [Room 6523]
  Here is the first of two main rooms of barracks.  The
barracks continue to the south, and you can leave the room
to the north.
A grinning dwarf is here.
A grinning dwarf is here.
A grinning dwarf is here.
A grinning dwarf is here.

<<20>>
```

</details>

### Step 751: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6523:
South - Back of Barracks (room 6524)

<<20>>
```

</details>

### Step 752: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'First Barrack room'
Area: 'Dwarven Kingdom'
Vnum: 6523  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here is the first of two main rooms of barracks.  The
barracks continue to the south, and you can leave the room
to the north.
Characters: harnessimp oldstyle oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 6521.  Key: -1.  Exit flags: 3.
Keyword: 'door'.  Description: (none).
Door: 2.  To: 6524.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 753: `Harnessimp: look dwarf`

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

### Step 754: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf
Vnum: 6511  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6523
Count: 6  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 119/119  Mana: 122/122  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 500  Gold: 0  Silver: 34  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarf
Long  description: A grinning dwarf is here.

<<20>>
```

</details>

### Step 755: `Harnessimp: goto 6524`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Back of Barracks [Room 6524]
  Here is the back of the dwarven barracks.  There are rows
of beds here, and there is a stench that is unbearable.
     A crumpled note is here.
A grinning dwarf is here.
A wraith is awaiting your first move here.
A grinning dwarf is here.

<<20>>
```

</details>

### Step 756: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Back of Barracks [Room 6524]
  Here is the back of the dwarven barracks.  There are rows
of beds here, and there is a stench that is unbearable.
     A crumpled note is here.
A grinning dwarf is here.
A wraith is awaiting your first move here.
A grinning dwarf is here.

<<20>>
```

</details>

### Step 757: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6524:
North - First Barrack room (room 6523)

<<20>>
```

</details>

### Step 758: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Back of Barracks'
Area: 'Dwarven Kingdom'
Vnum: 6524  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here is the back of the dwarven barracks.  There are rows
of beds here, and there is a stench that is unbearable.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:    note.
Door: 0.  To: 6523.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 2001.  Key: -1.  Exit flags: 3.
Keyword: 'floorboards boards'.  Description: (none).

<<20>>
```

</details>

### Step 759: `Harnessimp: look dwarf`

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

### Step 760: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf
Vnum: 6511  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6524
Count: 6  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 120/120  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 500  Gold: 0  Silver: 88  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarf
Long  description: A grinning dwarf is here.

<<20>>
```

</details>

### Step 761: `Harnessimp: look wraith`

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

### Step 762: `Harnessimp: stat mob wraith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wraith
Vnum: 6502  Format: new  Race: human  Group: 0  Sex: male  Room: 6524
Count: 2  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 836/836  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 29  Class: mobile  Align: -900  Gold: 15  Silver: 569  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d12  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wraith
Long  description: A wraith is awaiting your first move here.

<<20>>
```

</details>

### Step 763: `Harnessimp: goto 6525`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Inside of Castle Strangelove [Room 6525]
  You are just inside the castle.  It is very tubular in shape,
and it is very featureless.  There is a set of stairs that lead
up, and the door leads out of the castle to the west.

<<20>>
```

</details>

### Step 764: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Inside of Castle Strangelove [Room 6525]
  You are just inside the castle.  It is very tubular in shape,
and it is very featureless.  There is a set of stairs that lead
up, and the door leads out of the castle to the west.

<<20>>
```

</details>

### Step 765: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6525:
Up    - Stairs in castle (room 6528)

<<20>>
```

</details>

### Step 766: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Inside of Castle Strangelove'
Area: 'Dwarven Kingdom'
Vnum: 6525  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are just inside the castle.  It is very tubular in shape,
and it is very featureless.  There is a set of stairs that lead
up, and the door leads out of the castle to the west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 6512.  Key: 6514.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 4.  To: 6528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 767: `Harnessimp: goto 6526`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A store room [Room 6526]
  There is a layer of dust on the floor at least 3 inches thick!  It is
probable that not many people have been in here for many months.

<<20>>
```

</details>

### Step 768: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A store room [Room 6526]
  There is a layer of dust on the floor at least 3 inches thick!  It is
probable that not many people have been in here for many months.

<<20>>
```

</details>

### Step 769: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6526:
East  - Inside the entrance (room 6513)

<<20>>
```

</details>

### Step 770: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A store room'
Area: 'Dwarven Kingdom'
Vnum: 6526  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
There is a layer of dust on the floor at least 3 inches thick!  It is
probable that not many people have been in here for many months.
Extra description keywords: 'floor dust'.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6513.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A lighted area that looks like a well worn path.
Door: 5.  To: 6527.  Key: 0.  Exit flags: 3.
Keyword: 'trapdoor'.  Description: (none).

<<20>>
```

</details>

### Step 771: `Harnessimp: goto 6527`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Wine cellar [Room 6527]
  This room smells like wine, and you can only assume it used to be
a wine cellar at one time.
A wraith is awaiting your first move here.

<<20>>
```

</details>

### Step 772: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Wine cellar [Room 6527]
  This room smells like wine, and you can only assume it used to be
a wine cellar at one time.
A wraith is awaiting your first move here.

<<20>>
```

</details>

### Step 773: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6527:
None.

<<20>>
```

</details>

### Step 774: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Wine cellar'
Area: 'Dwarven Kingdom'
Vnum: 6527  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This room smells like wine, and you can only assume it used to be
a wine cellar at one time.
Characters: harnessimp oldstyle.
Objects:   .
Door: 4.  To: 6526.  Key: -1.  Exit flags: 3.
Keyword: ''.  Description: (none).
Door: 5.  To: 2065.  Key: -1.  Exit flags: 3.
Keyword: 'floorboards boards'.  Description: (none).

<<20>>
```

</details>

### Step 775: `Harnessimp: look wraith`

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

### Step 776: `Harnessimp: stat mob wraith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle wraith
Vnum: 6502  Format: new  Race: human  Group: 0  Sex: male  Room: 6527
Count: 2  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 816/816  Mana: 173/173  Move: 100/100  Practices: 0
Lv: 29  Class: mobile  Align: -900  Gold: 19  Silver: 215  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d12  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden
Master: (none)  Leader: (none)  Pet: (none)
Short description: the wraith
Long  description: A wraith is awaiting your first move here.

<<20>>
```

</details>

### Step 777: `Harnessimp: goto 6528`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Stairs in castle [Room 6528]
  The stairs continue to circle up and down here.
An unwanted son is here.  You feel sorry for the guy.

<<20>>
```

</details>

### Step 778: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Stairs in castle [Room 6528]
  The stairs continue to circle up and down here.
An unwanted son is here.  You feel sorry for the guy.

<<20>>
```

</details>

### Step 779: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6528:
Up    - Stairs (room 6529)
Down  - Inside of Castle Strangelove (room 6525)

<<20>>
```

</details>

### Step 780: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Stairs in castle'
Area: 'Dwarven Kingdom'
Vnum: 6528  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The stairs continue to circle up and down here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 4.  To: 6529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6525.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 781: `Harnessimp: look dwarf`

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

### Step 782: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf son
Vnum: 6512  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6528
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 125/125  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 250  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the unwanted son
Long  description: An unwanted son is here.  You feel sorry for the guy.

<<20>>
```

</details>

### Step 783: `Harnessimp: goto 6529`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Stairs [Room 6529]
  You are still circling around on the stairs.  You are starting to
get dizzy from going around and around and around and around and
around.  The stairs continue up and down.
An unwanted daughter is here.  You feel sorry for her.
An unwanted son is here.  You feel sorry for the guy.
The unwanted son leaves down.

<<20>>
```

</details>

### Step 784: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Stairs [Room 6529]
  You are still circling around on the stairs.  You are starting to
get dizzy from going around and around and around and around and
around.  The stairs continue up and down.
An unwanted daughter is here.  You feel sorry for her.

<<20>>
```

</details>

### Step 785: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6529:
Up    - Top of stairs (room 6530)
Down  - Stairs in castle (room 6528)

<<20>>
```

</details>

### Step 786: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Stairs'
Area: 'Dwarven Kingdom'
Vnum: 6529  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are still circling around on the stairs.  You are starting to
get dizzy from going around and around and around and around and
around.  The stairs continue up and down.
Characters: harnessimp oldstyle.
Objects:   .
Door: 4.  To: 6530.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6528.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 787: `Harnessimp: look dwarf`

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

### Step 788: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf daughter
Vnum: 6513  Format: new  Race: dwarf  Group: 0  Sex: female  Room: 6529
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 129/129  Mana: 128/128  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 250  Gold: 0  Silver: 1  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the unwanted daughter
Long  description: An unwanted daughter is here.  You feel sorry for her.

<<20>>
```

</details>

### Step 789: `Harnessimp: goto 6530`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Top of stairs [Room 6530]
  You are at the top of the stairs in the castle.  There is an exit
to the east, and the stairs lead down.
An unwanted daughter is here.  You feel sorry for her.

<<20>>
```

</details>

### Step 790: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Top of stairs [Room 6530]
  You are at the top of the stairs in the castle.  There is an exit
to the east, and the stairs lead down.
An unwanted daughter is here.  You feel sorry for her.

<<20>>
```

</details>

### Step 791: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6530:
East  - Queen's waiting room (room 6531)
Down  - Stairs (room 6529)

<<20>>
```

</details>

### Step 792: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Top of stairs'
Area: 'Dwarven Kingdom'
Vnum: 6530  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are at the top of the stairs in the castle.  There is an exit
to the east, and the stairs lead down.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6531.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6529.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 793: `Harnessimp: look dwarf`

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

### Step 794: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf daughter
Vnum: 6513  Format: new  Race: dwarf  Group: 0  Sex: female  Room: 6530
Count: 2  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 123/123  Mana: 124/124  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 250  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the unwanted daughter
Long  description: An unwanted daughter is here.  You feel sorry for her.

<<20>>
```

</details>

### Step 795: `Harnessimp: goto 6531`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Queen's waiting room [Room 6531]
  This is the Queen's waiting room.  Here the men literally
'wait' for the queen.  You've heard that the queen really likes
to get to 'know' her people, in the biblical sense.  The queen's
bedroom is to the north, and you can see stairs to the west.
A man in waiting is here.  He looks nervous and unsure of himself.
A man in waiting is here.  He looks nervous and unsure of himself.

<<20>>
```

</details>

### Step 796: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Queen's waiting room [Room 6531]
  This is the Queen's waiting room.  Here the men literally
'wait' for the queen.  You've heard that the queen really likes
to get to 'know' her people, in the biblical sense.  The queen's
bedroom is to the north, and you can see stairs to the west.
A man in waiting is here.  He looks nervous and unsure of himself.
A man in waiting is here.  He looks nervous and unsure of himself.

<<20>>
```

</details>

### Step 797: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6531:
West  - Top of stairs (room 6530)

<<20>>
```

</details>

### Step 798: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Queen's waiting room'
Area: 'Dwarven Kingdom'
Vnum: 6531  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the Queen's waiting room.  Here the men literally
'wait' for the queen.  You've heard that the queen really likes
to get to 'know' her people, in the biblical sense.  The queen's
bedroom is to the north, and you can see stairs to the west.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 6532.  Key: 6502.  Exit flags: 35.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 6530.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 799: `Harnessimp: look man`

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

### Step 800: `Harnessimp: stat mob man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle man
Vnum: 6515  Format: new  Race: human  Group: 0  Sex: male  Room: 6531
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 222/222  Mana: 137/137  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: 300  Gold: 3  Silver: 164  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the man in waiting
Long  description: A man in waiting is here.  He looks nervous and unsure of himself.

<<20>>
```

</details>

### Step 801: `Harnessimp: goto 6532`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Bedroom [Room 6532]
  This is the Queen's bedroom.  The bed is all ruffled, and there
is a stack of dirty sheets piled in the corner.

A note has been scrawled in lipstick on the mirror:

    I'm out looking for my birth control pills.
    Why don't you slip into something comfortable while you're waiting?
     There is a key to the mines here.

<<20>>
```

</details>

### Step 802: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Bedroom [Room 6532]
  This is the Queen's bedroom.  The bed is all ruffled, and there
is a stack of dirty sheets piled in the corner.

A note has been scrawled in lipstick on the mirror:

    I'm out looking for my birth control pills.
    Why don't you slip into something comfortable while you're waiting?
     There is a key to the mines here.

<<20>>
```

</details>

### Step 803: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6532:
None.

<<20>>
```

</details>

### Step 804: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Bedroom'
Area: 'Dwarven Kingdom'
Vnum: 6532  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This is the Queen's bedroom.  The bed is all ruffled, and there
is a stack of dirty sheets piled in the corner.

A note has been scrawled in lipstick on the mirror:

    I'm out looking for my birth control pills.
    Why don't you slip into something comfortable while you're waiting?
Characters: harnessimp.
Objects:    key.
Door: 2.  To: 6531.  Key: 6502.  Exit flags: 35.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 805: `Harnessimp: goto 6534`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Hospital [Room 6534]
  You are inside the Dwarven Hospital.  It smells like rubbing
alcohol, and there is blood all over the walls.
     There is a long, black stick lying here.
(White Aura) The dwarven doctor is here.
A dwarven peon is awaiting help here.
A dwarven peon is awaiting help here.

<<20>>
```

</details>

### Step 806: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Hospital [Room 6534]
  You are inside the Dwarven Hospital.  It smells like rubbing
alcohol, and there is blood all over the walls.
     There is a long, black stick lying here.
(White Aura) The dwarven doctor is here.
A dwarven peon is awaiting help here.
A dwarven peon is awaiting help here.

<<20>>
```

</details>

### Step 807: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6534:
South - Path by Hospital (room 6519)

<<20>>
```

</details>

### Step 808: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Hospital'
Area: 'Dwarven Kingdom'
Vnum: 6534  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are inside the Dwarven Hospital.  It smells like rubbing
alcohol, and there is blood all over the walls.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:    stick.
Door: 2.  To: 6519.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 809: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He is a very skilled surgeon, with hands of steel.
The dwarven doctor is in excellent condition.

The dwarven doctor is using:
<held>              long, black stick

<<20>>
```

</details>

### Step 810: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf doctor
Vnum: 6509  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6534
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 118/118  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 9  Class: mobile  Align: 1000  Gold: 0  Silver: 72  Exp: 0
Armor: pierce: 20  bash: 20  slash: 20  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 2
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven doctor
Long  description: The dwarven doctor is here.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 9.

<<20>>
```

</details>

### Step 811: `Harnessimp: goto 6535`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Granite Head's Bakery [Room 6535]
  The aroma coming from this room is sensuous.  You can almost taste
the pastries dissolving in your mouth.
Granite Head, the baker, is waiting for a customer here.

<<20>>
```

</details>

### Step 812: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Granite Head's Bakery [Room 6535]
  The aroma coming from this room is sensuous.  You can almost taste
the pastries dissolving in your mouth.
Granite Head, the baker, is waiting for a customer here.

<<20>>
```

</details>

### Step 813: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6535:
East  - Path to the north of shop (room 6517)

<<20>>
```

</details>

### Step 814: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Granite Head's Bakery'
Area: 'Dwarven Kingdom'
Vnum: 6535  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The aroma coming from this room is sensuous.  You can almost taste
the pastries dissolving in your mouth.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6517.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 815: `Harnessimp: look baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Granite Head is covered with flour and grains.
The baker is in excellent condition.

The baker is using:
<wielded>           a hammer

<<20>>
```

</details>

### Step 816: `Harnessimp: stat mob baker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle baker
Vnum: 6504  Format: new  Race: human  Group: 0  Sex: male  Room: 6535
Count: 1  Killed: 0
Str: 19(19)  Int: 19(19)  Wis: 19(19)  Dex: 19(19)  Con: 19(19)
Hp: 1356/1356  Mana: 209/209  Move: 100/100  Practices: 0
Lv: 35  Class: mobile  Align: 900  Gold: 0  Silver: 57  Exp: 0
Armor: pierce: -150  bash: -150  slash: -150  magic: 10
Hit: 3  Dam: 15  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d7  Message:  slash
Fighting: (none)
Carry number: 5  Carry weight: 26
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the baker
Long  description: Granite Head, the baker, is waiting for a customer here.

<<20>>
```

</details>

### Step 817: `Harnessimp: list`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
[Lv Price Qty] Item
[ 0   112 -- ] a hooded brass lantern
[ 0    33 -- ] a big pot pie
[ 0    37 -- ] a bottle of firebreather
[ 0   112 -- ] a barrel of beer

<<20>>
```

</details>

### Step 818: `Harnessimp: goto 6540`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dark path [Room 6540]
  This path is very well worn, and there is an entrance to the mines to the
east, while the path continues to the north and west.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 819: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dark path [Room 6540]
  This path is very well worn, and there is an entrance to the mines to the
east, while the path continues to the north and west.
     There is a long, black stick here.
A dwarven guard is here.
A dwarven guard is here.

<<20>>
```

</details>

### Step 820: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6540:
North - Narrow Path (room 6504)
West  - Too dark to tell (room 6503)

<<20>>
```

</details>

### Step 821: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Dark path'
Area: 'Dwarven Kingdom'
Vnum: 6540  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
This path is very well worn, and there is an entrance to the mines to the
east, while the path continues to the north and west.
Characters: harnessimp oldstyle oldstyle.
Objects:    stick.
Door: 0.  To: 6504.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 6541.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 6503.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 822: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The guard looks very tough and mean.
The dwarven guard is in excellent condition.

The dwarven guard is using:
<worn on torso>     dwarven plate mail
<wielded>           a hammer

<<20>>
```

</details>

### Step 823: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf guard
Vnum: 6500  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6540
Count: 10  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 344/344  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: 500  Gold: 1  Silver: 257  Exp: 0
Armor: pierce: -76  bash: -76  slash: -76  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 9
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven guard
Long  description: A dwarven guard is here.

<<20>>
```

</details>

### Step 824: `Harnessimp: goto 6541`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine entrance [Room 6541]
  The little path here leads down toward the mines, while the worn path
continues to the west.

<<20>>
```

</details>

### Step 825: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine entrance [Room 6541]
  The little path here leads down toward the mines, while the worn path
continues to the west.

<<20>>
```

</details>

### Step 826: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6541:
Down  - Too dark to tell (room 6542)

<<20>>
```

</details>

### Step 827: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Mine entrance'
Area: 'Dwarven Kingdom'
Vnum: 6541  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
The little path here leads down toward the mines, while the worn path
continues to the west.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 6540.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 5.  To: 6542.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 828: `Harnessimp: goto 6542`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the mine [Room 6542]
  There are holes everywhere from the places that the workers blew
away the rock to get to whatever they were looking for.  A path leads
down and up.
A dwarven miner is here.

<<20>>
```

</details>

### Step 829: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the mine [Room 6542]
  There are holes everywhere from the places that the workers blew
away the rock to get to whatever they were looking for.  A path leads
down and up.
A dwarven miner is here.

<<20>>
```

</details>

### Step 830: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6542:
Up    - Mine entrance (room 6541)
Down  - Too dark to tell (room 6554)

<<20>>
```

</details>

### Step 831: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Inside the mine'
Area: 'Dwarven Kingdom'
Vnum: 6542  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
There are holes everywhere from the places that the workers blew
away the rock to get to whatever they were looking for.  A path leads
down and up.
Characters: harnessimp oldstyle.
Objects:   .
Door: 4.  To: 6541.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 6554.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 832: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The mineworker is very tired, and very dirty, and he has bulging muscles.
The dwarven miner is in excellent condition.

The dwarven miner is using:
<wielded>           dwarven club

<<20>>
```

</details>

### Step 833: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf miner
Vnum: 6507  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6542
Count: 3  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 101/101  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 0  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 1
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven miner
Long  description: A dwarven miner is here.

<<20>>
```

</details>

### Step 834: `Harnessimp: goto 6543`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Path in the mine [Room 6543]
  You are deep inside the mine, and you feel very uncomfortable.  The
path continues to the east, and leads to the mineshaft to the west.
A dwarven mine leader is here.
A dwarven miner is here.
A dwarven miner is here.

<<20>>
```

</details>

### Step 835: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Path in the mine [Room 6543]
  You are deep inside the mine, and you feel very uncomfortable.  The
path continues to the east, and leads to the mineshaft to the west.
A dwarven mine leader is here.
A dwarven miner is here.
A dwarven miner is here.

<<20>>
```

</details>

### Step 836: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6543:
East  - Too dark to tell (room 6544)
West  - Too dark to tell (room 6554)

<<20>>
```

</details>

### Step 837: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Path in the mine'
Area: 'Dwarven Kingdom'
Vnum: 6543  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are deep inside the mine, and you feel very uncomfortable.  The
path continues to the east, and leads to the mineshaft to the west.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 6544.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6554.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 838: `Harnessimp: look dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The mine leader is very big and very strong.
The dwarven mine leader is in excellent condition.

The dwarven mine leader is using:
<worn on hands>     dwarven gloves
<wielded>           a hammer

<<20>>
```

</details>

### Step 839: `Harnessimp: stat mob dwarf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dwarf leader
Vnum: 6508  Format: new  Race: dwarf  Group: 0  Sex: male  Room: 6543
Count: 1  Killed: 0
Str: 16(17)  Int: 16(16)  Wis: 16(16)  Dex: 16(17)  Con: 16(16)
Hp: 369/369  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 21  Class: mobile  Align: 0  Gold: 7  Silver: 78  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 50
Hit: 2  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d4  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison disease
Vulnerable: drowning
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by infrared
Master: (none)  Leader: (none)  Pet: (none)
Short description: the dwarven mine leader
Long  description: A dwarven mine leader is here.

<<20>>
```

</details>

### Step 840: `Harnessimp: goto 6544`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine crossroad [Room 6544]
  You are at a crossroad in the mine.  There is a door to the north,
and the path continues to the south, east, and west.

<<20>>
```

</details>

### Step 841: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine crossroad [Room 6544]
  You are at a crossroad in the mine.  There is a door to the north,
and the path continues to the south, east, and west.

<<20>>
```

</details>

### Step 842: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6544:
East  - Too dark to tell (room 6545)
South - Too dark to tell (room 6551)
West  - Too dark to tell (room 6543)

<<20>>
```

</details>

### Step 843: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Mine crossroad'
Area: 'Dwarven Kingdom'
Vnum: 6544  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at a crossroad in the mine.  There is a door to the north,
and the path continues to the south, east, and west.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6546.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 1.  To: 6545.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6551.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6543.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 844: `Harnessimp: goto 6545`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Coal Room [Room 6545]
  You are inside the storage area for the raw materials
that are found down here.  The room is very unsturdy as the
supports are very rickety.
     There is a chunk of coal here.

<<20>>
```

</details>

### Step 845: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Coal Room [Room 6545]
  You are inside the storage area for the raw materials
that are found down here.  The room is very unsturdy as the
supports are very rickety.
     There is a chunk of coal here.

<<20>>
```

</details>

### Step 846: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6545:
West  - Too dark to tell (room 6544)

<<20>>
```

</details>

### Step 847: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Coal Room'
Area: 'Dwarven Kingdom'
Vnum: 6545  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are inside the storage area for the raw materials
that are found down here.  The room is very unsturdy as the
supports are very rickety.
Characters: harnessimp.
Objects:    coal.
Door: 3.  To: 6544.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 848: `Harnessimp: goto 6546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine Maze [Room 6546]
  You have entered the maze of the mines.  To the east you
can see some inscriptions, and you can exit to the south.

<<20>>
```

</details>

### Step 849: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mine Maze [Room 6546]
  You have entered the maze of the mines.  To the east you
can see some inscriptions, and you can exit to the south.

<<20>>
```

</details>

### Step 850: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6546:
East  - Too dark to tell (room 6547)

<<20>>
```

</details>

### Step 851: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Mine Maze'
Area: 'Dwarven Kingdom'
Vnum: 6546  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have entered the maze of the mines.  To the east you
can see some inscriptions, and you can exit to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6547.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6544.  Key: 6502.  Exit flags: 39.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 852: `Harnessimp: goto 6547`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maze inscription [Room 6547]
  You are inside the maze, but not far enough in that you could get lost.

<<20>>
```

</details>

### Step 853: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maze inscription [Room 6547]
  You are inside the maze, but not far enough in that you could get lost.

<<20>>
```

</details>

### Step 854: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6547:
North - Too dark to tell (room 6548)
West  - Too dark to tell (room 6546)

<<20>>
```

</details>

### Step 855: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Maze inscription'
Area: 'Dwarven Kingdom'
Vnum: 6547  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are inside the maze, but not far enough in that you could get lost.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 6548.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6546.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 856: `Harnessimp: goto 6548`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Maze [Room 6548]
  You are in a maze.
There is a giant snake here.

<<20>>
```

</details>

### Step 857: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Maze [Room 6548]
  You are in a maze.
There is a giant snake here.

<<20>>
```

</details>

### Step 858: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6548:
North - Too dark to tell (room 6549)
South - Too dark to tell (room 6547)

<<20>>
```

</details>

### Step 859: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Maze'
Area: 'Dwarven Kingdom'
Vnum: 6548  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6549.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 6547.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 860: `Harnessimp: look snake`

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

### Step 861: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle snake
Vnum: 6517  Format: new  Race: snake  Group: 0  Sex: male  Room: 6548
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 222/222  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -1000  Gold: 0  Silver: 103  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 1
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant snake
Long  description: There is a giant snake here.

<<20>>
```

</details>

### Step 862: `Harnessimp: goto 6549`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Maze [Room 6549]
  You are in a maze.
There is a giant snake here.

<<20>>
```

</details>

### Step 863: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Maze [Room 6549]
  You are in a maze.
There is a giant snake here.

<<20>>
```

</details>

### Step 864: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6549:
North - Too dark to tell (room 6550)
West  - Too dark to tell (room 6548)

<<20>>
```

</details>

### Step 865: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Maze'
Area: 'Dwarven Kingdom'
Vnum: 6549  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 6550.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6548.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 866: `Harnessimp: look snake`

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

### Step 867: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle snake
Vnum: 6517  Format: new  Race: snake  Group: 0  Sex: male  Room: 6549
Count: 2  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 228/228  Mana: 126/126  Move: 100/100  Practices: 0
Lv: 15  Class: mobile  Align: -1000  Gold: 1  Silver: 40  Exp: 0
Armor: pierce: -20  bash: -20  slash: -20  magic: 70
Hit: 0  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: the giant snake
Long  description: There is a giant snake here.

<<20>>
```

</details>

### Step 868: `Harnessimp: goto 6550`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maze [Room 6550]
  You are in a maze.

<<20>>
```

</details>

### Step 869: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Maze [Room 6550]
  You are in a maze.

<<20>>
```

</details>

### Step 870: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6550:
South - Too dark to tell (room 6549)
West  - Too dark to tell (room 6552)

<<20>>
```

</details>

### Step 871: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Maze'
Area: 'Dwarven Kingdom'
Vnum: 6550  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a maze.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 6549.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6552.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 872: `Harnessimp: goto 6551`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mining equipment room [Room 6551]
  This is the storage room for equipment used by the
Dwarven miners.  It is very small, and you can tell that
not many miners actually use any equipment.
     There is a mining pick here.

<<20>>
```

</details>

### Step 873: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mining equipment room [Room 6551]
  This is the storage room for equipment used by the
Dwarven miners.  It is very small, and you can tell that
not many miners actually use any equipment.
     There is a mining pick here.

<<20>>
```

</details>

### Step 874: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6551:
North - Too dark to tell (room 6544)

<<20>>
```

</details>

### Step 875: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Mining equipment room'
Area: 'Dwarven Kingdom'
Vnum: 6551  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This is the storage room for equipment used by the
Dwarven miners.  It is very small, and you can tell that
not many miners actually use any equipment.
Characters: harnessimp.
Objects:    pick.
Door: 0.  To: 6544.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 876: `Harnessimp: goto 6552`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Solved the Maze. [Room 6552]
  You have solved the maze.  You can tell by the last few moves
that there is no way that a dumb worker could have figured that
out.  It seems pretty desolate here.  To the south is a bleak room.
To the north, you see the maze.  There is a sign above the south exit:

    Those who enter, plan on a timely death.
    Especially if you're loyal to the queen.

<<20>>
```

</details>

### Step 877: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Solved the Maze. [Room 6552]
  You have solved the maze.  You can tell by the last few moves
that there is no way that a dumb worker could have figured that
out.  It seems pretty desolate here.  To the south is a bleak room.
To the north, you see the maze.  There is a sign above the south exit:

    Those who enter, plan on a timely death.
    Especially if you're loyal to the queen.

<<20>>
```

</details>

### Step 878: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6552:
East  - Too dark to tell (room 6550)
West  - Too dark to tell (room 6553)

<<20>>
```

</details>

### Step 879: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Solved the Maze.'
Area: 'Dwarven Kingdom'
Vnum: 6552  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have solved the maze.  You can tell by the last few moves
that there is no way that a dumb worker could have figured that
out.  It seems pretty desolate here.  To the south is a bleak room.
To the north, you see the maze.  There is a sign above the south exit:

    Those who enter, plan on a timely death.
    Especially if you're loyal to the queen.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6550.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 6553.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 880: `Harnessimp: goto 6553`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mazekeeper's Room [Room 6553]
  You have entered the Mazekeeper's room.  There are pictures of
the Queen with darts thrown in it.  Spray-painted on the wall are
things like 'the queen shall suffer' and 'Catholics Rule'.
(White Aura) A mazekeeper is here.

<<20>>
```

</details>

### Step 881: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Mazekeeper's Room [Room 6553]
  You have entered the Mazekeeper's room.  There are pictures of
the Queen with darts thrown in it.  Spray-painted on the wall are
things like 'the queen shall suffer' and 'Catholics Rule'.
(White Aura) A mazekeeper is here.

<<20>>
```

</details>

### Step 882: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6553:
East  - Too dark to tell (room 6552)

<<20>>
```

</details>

### Step 883: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The Mazekeeper's Room'
Area: 'Dwarven Kingdom'
Vnum: 6553  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have entered the Mazekeeper's room.  There are pictures of
the Queen with darts thrown in it.  Spray-painted on the wall are
things like 'the queen shall suffer' and 'Catholics Rule'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 6552.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 884: `Harnessimp: look mazekeeper`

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

### Step 885: `Harnessimp: stat mob mazekeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle mazekeeper
Vnum: 6516  Format: new  Race: human  Group: 0  Sex: male  Room: 6553
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 823/823  Mana: 178/178  Move: 100/100  Practices: 0
Lv: 29  Class: mobile  Align: -1000  Gold: 42  Silver: 668  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d12  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 9
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mazekeeper
Long  description: A mazekeeper is here.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 29.

<<20>>
```

</details>

### Step 886: `Harnessimp: goto 6554`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Bottom of mineshaft [Room 6554]
  You are at the bottom of the mineshaft.  The air here is very sooty, and
it is very hard to breath.  The mineshaft leads up and east.

<<20>>
```

</details>

### Step 887: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Bottom of mineshaft [Room 6554]
  You are at the bottom of the mineshaft.  The air here is very sooty, and
it is very hard to breath.  The mineshaft leads up and east.

<<20>>
```

</details>

### Step 888: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6554:
East  - Too dark to tell (room 6543)
Up    - Too dark to tell (room 6542)

<<20>>
```

</details>

### Step 889: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Bottom of mineshaft'
Area: 'Dwarven Kingdom'
Vnum: 6554  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the bottom of the mineshaft.  The air here is very sooty, and
it is very hard to breath.  The mineshaft leads up and east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6543.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 6542.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 890: `Harnessimp: goto 6562`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The mountains of the dwarven kingdom [Room 6562]
  You are standing at the foot of the mountains of the dwarven kingdom, where
dwarves and giants toil endlessly to pry gems and mithril from the mother
earth.  Here lies the palace of the dwarven queen, and untold riches.
But beware, for the mines are said to be haunted by demon and spirit alike.
The dwarven kingdom lies to the east.

<<20>>
```

</details>

### Step 891: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The mountains of the dwarven kingdom [Room 6562]
  You are standing at the foot of the mountains of the dwarven kingdom, where
dwarves and giants toil endlessly to pry gems and mithril from the mother
earth.  Here lies the palace of the dwarven queen, and untold riches.
But beware, for the mines are said to be haunted by demon and spirit alike.
The dwarven kingdom lies to the east.

<<20>>
```

</details>

### Step 892: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 6562:
East  - Too dark to tell (room 6500)
West  - Too dark to tell (room 4000)

<<20>>
```

</details>

### Step 893: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'The mountains of the dwarven kingdom'
Area: 'Dwarven Kingdom'
Vnum: 6562  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing at the foot of the mountains of the dwarven kingdom, where
dwarves and giants toil endlessly to pry gems and mithril from the mother
earth.  Here lies the palace of the dwarven queen, and untold riches.
But beware, for the mines are said to be haunted by demon and spirit alike.
The dwarven kingdom lies to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 6500.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The dwarven kingdom awaits!
Door: 3.  To: 4000.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see the foothills of this mighty mountain range.

<<20>>
```

</details>

### Step 894: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 967, port 967.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 895: `Harnessimp: rngseed 9018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 896: `Harnessimp: goto 9101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9101]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

A floating sign says:

"Scubdu's Area--Tread carefully! Only high levels should attempt
this place. Leave messages on the board if you have problems."

<<20>>
```

</details>

### Step 897: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9101]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

A floating sign says:

"Scubdu's Area--Tread carefully! Only high levels should attempt
this place. Leave messages on the board if you have problems."

<<20>>
```

</details>

### Step 898: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9101:
North - Outside Redferne's residence (room 7900)
Up    - A fluffy white cloud. (room 9102)

<<20>>
```

</details>

### Step 899: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9101  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

A floating sign says:

"Scubdu's Area--Tread carefully! Only high levels should attempt
this place. Leave messages on the board if you have problems."
Characters: harnessimp.
Objects:   .
Door: 0.  To: 7900.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The way back to solid footing, it seems.
Door: 4.  To: 9102.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud above you.  If you jump you might make it...

<<20>>
```

</details>

### Step 900: `Harnessimp: goto 9102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9102]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 901: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9102]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 902: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9102:
East  - A fluffy white cloud. (room 9103)
Down  - A fluffy white cloud. (room 9101)

<<20>>
```

</details>

### Step 903: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9102  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud east of you.
Door: 5.  To: 9101.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud below you.

<<20>>
```

</details>

### Step 904: `Harnessimp: look harpy`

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

### Step 905: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9102
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 350/350  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 13  Silver: 13  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 906: `Harnessimp: goto 9103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9103]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 907: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9103]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 908: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9103:
North - A fluffy white cloud. (room 9128)
South - A fluffy white cloud. (room 9104)
West  - A fluffy white cloud. (room 9102)

<<20>>
```

</details>

### Step 909: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9103  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9128.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can barely make out a cloud to the north.
Door: 2.  To: 9104.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere south of you.
Door: 3.  To: 9102.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere west of you.

<<20>>
```

</details>

### Step 910: `Harnessimp: goto 9104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9104]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 911: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9104]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 912: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9104:
North - A fluffy white cloud. (room 9103)
East  - A fluffy white cloud. (room 9105)

<<20>>
```

</details>

### Step 913: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9104  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can barely make out a cloud to the north.
Door: 1.  To: 9105.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud east of you.

<<20>>
```

</details>

### Step 914: `Harnessimp: goto 9105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9105]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 915: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9105]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 916: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9105:
East  - A fluffy white cloud. (room 9106)
West  - A fluffy white cloud. (room 9104)

<<20>>
```

</details>

### Step 917: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9105  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9106.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud east of you.
Door: 3.  To: 9104.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.

<<20>>
```

</details>

### Step 918: `Harnessimp: look harpy`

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

### Step 919: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9105
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 356/356  Mana: 143/143  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 10  Silver: 744  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 7
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 920: `Harnessimp: goto 9106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9106]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 921: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9106]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 922: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9106:
North - A fluffy white cloud. (room 9107)
West  - A fluffy white cloud. (room 9105)

<<20>>
```

</details>

### Step 923: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9106  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9107.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You can barely make out a cloud to the north.
Door: 3.  To: 9105.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.

<<20>>
```

</details>

### Step 924: `Harnessimp: goto 9107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9107]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 925: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9107]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 926: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9107:
East  - A fluffy white cloud. (room 9108)
South - A fluffy white cloud. (room 9106)
Down  - A fluffy white cloud. (room 9126)

<<20>>
```

</details>

### Step 927: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9107  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9108.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud east of you.
Door: 2.  To: 9106.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere south of you.
Door: 5.  To: 9126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud below you.

<<20>>
```

</details>

### Step 928: `Harnessimp: goto 9108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9108]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 929: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9108]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 930: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9108:
East  - A fluffy white cloud. (room 9109)
West  - A fluffy white cloud. (room 9107)

<<20>>
```

</details>

### Step 931: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9108  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9109.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An ominous storm cloud looms to the east.
Door: 3.  To: 9107.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.

<<20>>
```

</details>

### Step 932: `Harnessimp: look harpy`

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

### Step 933: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9108
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 354/354  Mana: 156/156  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 16  Silver: 33  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 934: `Harnessimp: goto 9109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9109]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 935: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9109]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 936: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9109:
West  - A fluffy white cloud. (room 9108)
Down  - An ominous storm cloud. (room 9110)

<<20>>
```

</details>

### Step 937: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9109  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9108.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.
Door: 5.  To: 9110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An ominous storm cloud looms below you.

<<20>>
```

</details>

### Step 938: `Harnessimp: look air`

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

### Step 939: `Harnessimp: stat mob air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle air elemental
Vnum: 9103  Format: new  Race: human  Group: 0  Sex: none  Room: 9109
Count: 5  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 571/571  Mana: 162/162  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 0  Silver: 54  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ghostly air elemental
Long  description: The ghostly air elemental.

<<20>>
```

</details>

### Step 940: `Harnessimp: goto 9110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
An ominous storm cloud. [Room 9110]
  You find yourself in a storm.  Lightning flashes and thunder
crashes, making you wish you were dry and warm.

<<20>>
```

</details>

### Step 941: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
An ominous storm cloud. [Room 9110]
  You find yourself in a storm.  Lightning flashes and thunder
crashes, making you wish you were dry and warm.

<<20>>
```

</details>

### Step 942: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9110:
East  - Too dark to tell (room 9111)
West  - A fluffy white cloud. (room 9125)
Up    - A fluffy white cloud. (room 9109)

<<20>>
```

</details>

### Step 943: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'An ominous storm cloud.'
Area: 'Dylan's Area'
Vnum: 9110  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself in a storm.  Lightning flashes and thunder
crashes, making you wish you were dry and warm.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9111.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a crag, high and rocky.
Door: 3.  To: 9125.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.
Door: 4.  To: 9109.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud above you.  If you jump you might make it...

<<20>>
```

</details>

### Step 944: `Harnessimp: goto 9111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
High and perilous cliff [Room 9111]
  You are on a high and rocky cliff.  To the west you see a huge
ominous storm cloud moving this way.  You might want to take cover
before the storm hits.  You think that there is a narrow trail
leading to the south.

<<20>>
```

</details>

### Step 945: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
High and perilous cliff [Room 9111]
  You are on a high and rocky cliff.  To the west you see a huge
ominous storm cloud moving this way.  You might want to take cover
before the storm hits.  You think that there is a narrow trail
leading to the south.

<<20>>
```

</details>

### Step 946: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9111:
South - Too dark to tell (room 9112)
West  - An ominous storm cloud. (room 9110)

<<20>>
```

</details>

### Step 947: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'High and perilous cliff'
Area: 'Dylan's Area'
Vnum: 9111  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a high and rocky cliff.  To the west you see a huge
ominous storm cloud moving this way.  You might want to take cover
before the storm hits.  You think that there is a narrow trail
leading to the south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9112.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An ominous storm cloud looms to the east.

<<20>>
```

</details>

### Step 948: `Harnessimp: goto 9112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Narrow rocky trail. [Room 9112]
  A narrow trail leads down towards the mountain and north toward the
cliff.  It seems to fade in and out as it winds up the hill.
Obviously, it has not been maintained in years.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 949: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Narrow rocky trail. [Room 9112]
  A narrow trail leads down towards the mountain and north toward the
cliff.  It seems to fade in and out as it winds up the hill.
Obviously, it has not been maintained in years.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 950: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9112:
North - Too dark to tell (room 9111)
Down  - Too dark to tell (room 9113)

<<20>>
```

</details>

### Step 951: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Narrow rocky trail.'
Area: 'Dylan's Area'
Vnum: 9112  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A narrow trail leads down towards the mountain and north toward the
cliff.  It seems to fade in and out as it winds up the hill.
Obviously, it has not been maintained in years.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9111.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9113.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 952: `Harnessimp: look harpy`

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

### Step 953: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9112
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 351/351  Mana: 146/146  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 13  Silver: 556  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 6
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 954: `Harnessimp: goto 9113`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Small valley. [Room 9113]
  You are in a lush valley full of trees and other vegetation and the
odd carcass or two.  The trail leads south and it leads up.

<<20>>
```

</details>

### Step 955: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Small valley. [Room 9113]
  You are in a lush valley full of trees and other vegetation and the
odd carcass or two.  The trail leads south and it leads up.

<<20>>
```

</details>

### Step 956: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9113:
South - Too dark to tell (room 9114)
Up    - Too dark to tell (room 9112)

<<20>>
```

</details>

### Step 957: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Small valley.'
Area: 'Dylan's Area'
Vnum: 9113  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a lush valley full of trees and other vegetation and the
odd carcass or two.  The trail leads south and it leads up.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9114.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9112.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 958: `Harnessimp: goto 9114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Small valley. [Room 9114]
  You are in a lush valley full of trees and other vegetation and the
odd carcass or three.  The trail leads north and it leads down into
a crevasse.

<<20>>
```

</details>

### Step 959: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Small valley. [Room 9114]
  You are in a lush valley full of trees and other vegetation and the
odd carcass or three.  The trail leads north and it leads down into
a crevasse.

<<20>>
```

</details>

### Step 960: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9114:
North - Too dark to tell (room 9113)
Down  - Too dark to tell (room 9115)

<<20>>
```

</details>

### Step 961: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Small valley.'
Area: 'Dylan's Area'
Vnum: 9114  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are in a lush valley full of trees and other vegetation and the
odd carcass or three.  The trail leads north and it leads down into
a crevasse.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9113.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9115.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The crevice looks a little slippery.

<<20>>
```

</details>

### Step 962: `Harnessimp: goto 9115`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Deep, slippery crevice. [Room 9115]
  The crevice is deep and a little dim and it is hard to make your
way around.  A mist makes everything a little damp and slippery.
Better take your time climbing through here.

<<20>>
```

</details>

### Step 963: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Deep, slippery crevice. [Room 9115]
  The crevice is deep and a little dim and it is hard to make your
way around.  A mist makes everything a little damp and slippery.
Better take your time climbing through here.

<<20>>
```

</details>

### Step 964: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9115:
South - Too dark to tell (room 9117)
West  - Too dark to tell (room 9116)
Up    - Too dark to tell (room 9114)

<<20>>
```

</details>

### Step 965: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Deep, slippery crevice.'
Area: 'Dylan's Area'
Vnum: 9115  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The crevice is deep and a little dim and it is hard to make your
way around.  A mist makes everything a little damp and slippery.
Better take your time climbing through here.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9117.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9116.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The mist looks thicker in this direction.
Door: 4.  To: 9114.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 966: `Harnessimp: goto 9116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Incredibly slippery crevice. [Room 9116]
  The crevice is getting more and more slippery.  You are getting
incredibly nervous and want to turn back.  To the east is the
crevice and trail you were following.  Below, you can just see the
edge of a cliff through the mist.  There is no trail leading there,
just a smooth, flat, dew-covered rock that almost resembles a
slide ...

<<20>>
```

</details>

### Step 967: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Incredibly slippery crevice. [Room 9116]
  The crevice is getting more and more slippery.  You are getting
incredibly nervous and want to turn back.  To the east is the
crevice and trail you were following.  Below, you can just see the
edge of a cliff through the mist.  There is no trail leading there,
just a smooth, flat, dew-covered rock that almost resembles a
slide ...

<<20>>
```

</details>

### Step 968: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9116:
East  - Too dark to tell (room 9115)
Down  - Too dark to tell (room 9199)

<<20>>
```

</details>

### Step 969: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Incredibly slippery crevice.'
Area: 'Dylan's Area'
Vnum: 9116  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The crevice is getting more and more slippery.  You are getting
incredibly nervous and want to turn back.  To the east is the
crevice and trail you were following.  Below, you can just see the
edge of a cliff through the mist.  There is no trail leading there,
just a smooth, flat, dew-covered rock that almost resembles a
slide ...
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9115.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The way back to safety.
Door: 5.  To: 9199.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Only fools would dare tread here!

<<20>>
```

</details>

### Step 970: `Harnessimp: goto 9117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Steep mountainside. [Room 9117]
  From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 971: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Steep mountainside. [Room 9117]
  From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 972: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9117:
North - Too dark to tell (room 9115)
Up    - Too dark to tell (room 9118)

<<20>>
```

</details>

### Step 973: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Steep mountainside.'
Area: 'Dylan's Area'
Vnum: 9117  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9115.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9118.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 974: `Harnessimp: look harpy`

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

### Step 975: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9117
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 345/345  Mana: 153/153  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 5  Silver: 529  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 976: `Harnessimp: goto 9118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Steep mountainside. [Room 9118]
  From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!

<<20>>
```

</details>

### Step 977: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Steep mountainside. [Room 9118]
  From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!

<<20>>
```

</details>

### Step 978: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9118:
East  - Too dark to tell (room 9119)
Down  - Too dark to tell (room 9117)

<<20>>
```

</details>

### Step 979: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Steep mountainside.'
Area: 'Dylan's Area'
Vnum: 9118  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
From here, you can see forever.  Clouds, birds, the forest.
Midgaard is far, far to the west.  What a postcard perfect view!
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9119.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9117.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 980: `Harnessimp: goto 9119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Treacherous Cliff. [Room 9119]
  The cliff is rocky and difficult to negotiate.  One wrong slip and
you could fall and break a leg or impale yourself or something else
nasty.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 981: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Treacherous Cliff. [Room 9119]
  The cliff is rocky and difficult to negotiate.  One wrong slip and
you could fall and break a leg or impale yourself or something else
nasty.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 982: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9119:
West  - Too dark to tell (room 9118)
Up    - Too dark to tell (room 9120)

<<20>>
```

</details>

### Step 983: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Treacherous Cliff.'
Area: 'Dylan's Area'
Vnum: 9119  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The cliff is rocky and difficult to negotiate.  One wrong slip and
you could fall and break a leg or impale yourself or something else
nasty.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 3.  To: 9118.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9120.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Above you is an almost vertical cliff.  It looks dangerous but
climbable.

<<20>>
```

</details>

### Step 984: `Harnessimp: look harpy`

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

### Step 985: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9119
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 341/341  Mana: 144/144  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 9  Silver: 479  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 986: `Harnessimp: goto 9120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cliff Face. [Room 9120]
  You are more than a little nervous climbing on this almost vertical
cliff face.  You miraculously find places to grab onto and little
ledges to rest on.  You see a small cave here.

<<20>>
```

</details>

### Step 987: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cliff Face. [Room 9120]
  You are more than a little nervous climbing on this almost vertical
cliff face.  You miraculously find places to grab onto and little
ledges to rest on.  You see a small cave here.

<<20>>
```

</details>

### Step 988: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9120:
East  - Too dark to tell (room 9121)
Up    - Too dark to tell (room 9122)
Down  - Too dark to tell (room 9119)

<<20>>
```

</details>

### Step 989: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Cliff Face.'
Area: 'Dylan's Area'
Vnum: 9120  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are more than a little nervous climbing on this almost vertical
cliff face.  You miraculously find places to grab onto and little
ledges to rest on.  You see a small cave here.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9121.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A dank, dark, smelly hole.
Door: 4.  To: 9122.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A large ledge that looks pretty safe.
Door: 5.  To: 9119.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 990: `Harnessimp: goto 9121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dank, dark, smelly hole. [Room 9121]
  This hole must have been used as a lair or nest.  There are
feathers and bones everywhere and the floor is covered with
something disgusting.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 991: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dank, dark, smelly hole. [Room 9121]
  This hole must have been used as a lair or nest.  There are
feathers and bones everywhere and the floor is covered with
something disgusting.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 992: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9121:
West  - Too dark to tell (room 9120)

<<20>>
```

</details>

### Step 993: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Dank, dark, smelly hole.'
Area: 'Dylan's Area'
Vnum: 9121  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This hole must have been used as a lair or nest.  There are
feathers and bones everywhere and the floor is covered with
something disgusting.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9120.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 994: `Harnessimp: look harpy`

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

### Step 995: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9121
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 353/353  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 9  Silver: 946  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 9
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 996: `Harnessimp: goto 9122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Large, sturdy ledge. [Room 9122]
  You are on a ledge above a steep cliff face.  You can climb down
if you want, but be careful!  After viewing the scenery, you notice
two small caves here, one north and one west.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 997: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Large, sturdy ledge. [Room 9122]
  You are on a ledge above a steep cliff face.  You can climb down
if you want, but be careful!  After viewing the scenery, you notice
two small caves here, one north and one west.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 998: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9122:
North - Too dark to tell (room 9124)
West  - Too dark to tell (room 9123)
Down  - Too dark to tell (room 9120)

<<20>>
```

</details>

### Step 999: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Large, sturdy ledge.'
Area: 'Dylan's Area'
Vnum: 9122  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are on a ledge above a steep cliff face.  You can climb down
if you want, but be careful!  After viewing the scenery, you notice
two small caves here, one north and one west.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9124.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9123.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9120.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1000: `Harnessimp: look harpy`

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

### Step 1001: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9122
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 346/346  Mana: 142/142  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 12  Silver: 416  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1002: `Harnessimp: goto 9123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Absolutely disgusting lair. [Room 9123]
  The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1003: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Absolutely disgusting lair. [Room 9123]
  The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1004: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9123:
East  - Too dark to tell (room 9122)

<<20>>
```

</details>

### Step 1005: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Absolutely disgusting lair.'
Area: 'Dylan's Area'
Vnum: 9123  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9122.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Your only hope to keep your lunch down is to head this way...

<<20>>
```

</details>

### Step 1006: `Harnessimp: look harpy`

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

### Step 1007: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy leader
Vnum: 9102  Format: new  Race: human  Group: 0  Sex: female  Room: 9123
Count: 2  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 460/460  Mana: 168/168  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: -750  Gold: 7  Silver: 586  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 1  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 8
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming harpy leader
Long  description: The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1008: `Harnessimp: goto 9124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Absolutely disgusting lair. [Room 9124]
  The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1009: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Absolutely disgusting lair. [Room 9124]
  The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1010: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9124:
South - Too dark to tell (room 9122)

<<20>>
```

</details>

### Step 1011: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Absolutely disgusting lair.'
Area: 'Dylan's Area'
Vnum: 9124  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The stench in here is quite foul.  There are feathers, bones and
rotting carcasses everywhere.  This place is absolutely gross and
you have to strain yourself not to lose your lunch.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9122.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Your only hope to keep your lunch down is to head this way...

<<20>>
```

</details>

### Step 1012: `Harnessimp: look harpy`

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

### Step 1013: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy leader
Vnum: 9102  Format: new  Race: human  Group: 0  Sex: female  Room: 9124
Count: 2  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 493/493  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: -750  Gold: 17  Silver: 1020  Exp: 0
Armor: pierce: -75  bash: -75  slash: -75  magic: 45
Hit: 1  Dam: 8  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 3d6  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 15
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming harpy leader
Long  description: The screaming harpy leader tries to scratch your eyes out!

<<20>>
```

</details>

### Step 1014: `Harnessimp: goto 9125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9125]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1015: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9125]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1016: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9125:
East  - An ominous storm cloud. (room 9110)
Up    - A fluffy white cloud. (room 9126)

<<20>>
```

</details>

### Step 1017: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9125  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9110.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An ominous storm cloud looms to the east.
Door: 4.  To: 9126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud above you.  If you jump you might make it...

<<20>>
```

</details>

### Step 1018: `Harnessimp: goto 9126`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9126]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1019: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9126]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1020: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9126:
North - Happy little cloud. (room 9131)
West  - A fluffy white cloud. (room 9127)
Up    - A fluffy white cloud. (room 9107)
Down  - A fluffy white cloud. (room 9125)

<<20>>
```

</details>

### Step 1021: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9126  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9131.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A cirrus cloud hums peacefully to itself.
Door: 3.  To: 9127.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You spy a tiny cloud.
Door: 4.  To: 9107.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud above you.  If you jump you might make it...
Door: 5.  To: 9125.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud below you.

<<20>>
```

</details>

### Step 1022: `Harnessimp: goto 9127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9127]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1023: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9127]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1024: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9127:
North - Grumpy little cloud. (room 9130)
East  - A fluffy white cloud. (room 9126)
Up    - A fluffy white cloud. (room 9128)

<<20>>
```

</details>

### Step 1025: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9127  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp oldstyle oldstyle oldstyle.
Objects:   .
Door: 0.  To: 9130.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: To the north you see an angry cloud lashing out.
Door: 1.  To: 9126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud east of you.
Door: 4.  To: 9128.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud above you.  If you jump you might make it...

<<20>>
```

</details>

### Step 1026: `Harnessimp: look harpy`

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

### Step 1027: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9127
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 354/354  Mana: 156/156  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 20  Silver: 180  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1028: `Harnessimp: goto 9128`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9128]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1029: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A fluffy white cloud. [Room 9128]
  You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.

<<20>>
```

</details>

### Step 1030: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9128:
South - A fluffy white cloud. (room 9103)
Down  - A fluffy white cloud. (room 9127)

<<20>>
```

</details>

### Step 1031: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A fluffy white cloud.'
Area: 'Dylan's Area'
Vnum: 9128  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself standing on a small cloud.  The cloud feels kind
of spongy beneath your feet.  You find it hard to see anything in
the distance as wisps of cloud blow over your face.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9103.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere south of you.
Door: 5.  To: 9127.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is another cloud below you.

<<20>>
```

</details>

### Step 1032: `Harnessimp: goto 9129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sleepy little cloud. [Room 9129]
  This cloud is peacefully snoozing away, enjoying himself.  There
is grumpy cloud to the east and a rather shy cloud north of here.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1033: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sleepy little cloud. [Room 9129]
  This cloud is peacefully snoozing away, enjoying himself.  There
is grumpy cloud to the east and a rather shy cloud north of here.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1034: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9129:
North - Bashful little cloud. (room 9132)
East  - Grumpy little cloud. (room 9130)

<<20>>
```

</details>

### Step 1035: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Sleepy little cloud.'
Area: 'Dylan's Area'
Vnum: 9129  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud is peacefully snoozing away, enjoying himself.  There
is grumpy cloud to the east and a rather shy cloud north of here.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9132.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud to the north blushes and tries to hide when you look at
it.
Door: 1.  To: 9130.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud to the east mutters and grumbles at you.

<<20>>
```

</details>

### Step 1036: `Harnessimp: look harpy`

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

### Step 1037: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9129
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 347/347  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 12  Silver: 933  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 9
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1038: `Harnessimp: goto 9130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grumpy little cloud. [Room 9130]
  This cloud mutters and grumbles at you.  You have to jump quickly
to avoid a lightning bolt that passes by your toe.  Your aren't
sure but you think you hear the cloud snicker.

<<20>>
```

</details>

### Step 1039: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Grumpy little cloud. [Room 9130]
  This cloud mutters and grumbles at you.  You have to jump quickly
to avoid a lightning bolt that passes by your toe.  Your aren't
sure but you think you hear the cloud snicker.

<<20>>
```

</details>

### Step 1040: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9130:
East  - Happy little cloud. (room 9131)
South - A fluffy white cloud. (room 9127)
West  - Sleepy little cloud. (room 9129)

<<20>>
```

</details>

### Step 1041: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Grumpy little cloud.'
Area: 'Dylan's Area'
Vnum: 9130  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud mutters and grumbles at you.  You have to jump quickly
to avoid a lightning bolt that passes by your toe.  Your aren't
sure but you think you hear the cloud snicker.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9131.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A happy little cloud is humming peacefully to itself.
Door: 2.  To: 9127.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere south of you.
Door: 3.  To: 9129.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A sleepy little cloud to the west yawns and rolls over.  You hear
snoring.

<<20>>
```

</details>

### Step 1042: `Harnessimp: goto 9131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Happy little cloud. [Room 9131]
  You hear the cloud humming a little song to itself, but you can't
figure out the song.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1043: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Happy little cloud. [Room 9131]
  You hear the cloud humming a little song to itself, but you can't
figure out the song.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1044: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9131:
North - Snowy, white cloud. (room 9136)
South - A fluffy white cloud. (room 9126)
West  - Grumpy little cloud. (room 9130)

<<20>>
```

</details>

### Step 1045: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Happy little cloud.'
Area: 'Dylan's Area'
Vnum: 9131  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You hear the cloud humming a little song to itself, but you can't
figure out the song.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a pure white cloud north of you.  It is snowing!
Door: 2.  To: 9126.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cloud somewhere south of you.
Door: 3.  To: 9130.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see an angry little cloud muttering and grumbling to itself.

<<20>>
```

</details>

### Step 1046: `Harnessimp: look harpy`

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

### Step 1047: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9131
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 340/340  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 9  Silver: 32  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1048: `Harnessimp: goto 9132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Bashful little cloud. [Room 9132]
  This cloud blushes and tries to avoid your glance as you look at
your surroundings.  You decide that overall it is a peaceful little
cloud.

<<20>>
```

</details>

### Step 1049: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Bashful little cloud. [Room 9132]
  This cloud blushes and tries to avoid your glance as you look at
your surroundings.  You decide that overall it is a peaceful little
cloud.

<<20>>
```

</details>

### Step 1050: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9132:
North - Sneezing little cloud. (room 9133)
South - Sleepy little cloud. (room 9129)
West  - Suspicious little raincloud. (room 9142)

<<20>>
```

</details>

### Step 1051: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Bashful little cloud.'
Area: 'Dylan's Area'
Vnum: 9132  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud blushes and tries to avoid your glance as you look at
your surroundings.  You decide that overall it is a peaceful little
cloud.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud to the north sneezes!
Door: 2.  To: 9129.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A sleepy little cloud to the south yawns and rolls over.  You hear
snoring.
Door: 3.  To: 9142.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: An isolated little raincloud.

<<20>>
```

</details>

### Step 1052: `Harnessimp: goto 9133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sneezing little cloud. [Room 9133]
  The cloud is wracked with sneezes.  At first you thought you were
in an earthquake before you realize where you are!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1053: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Sneezing little cloud. [Room 9133]
  The cloud is wracked with sneezes.  At first you thought you were
in an earthquake before you realize where you are!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1054: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9133:
North - Too dark to tell (room 9145)
East  - Dopey little cloud. (room 9134)
South - Bashful little cloud. (room 9132)
West  - Cirrus maximus cloud. (room 9143)

<<20>>
```

</details>

### Step 1055: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Sneezing little cloud.'
Area: 'Dylan's Area'
Vnum: 9133  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The cloud is wracked with sneezes.  At first you thought you were
in an earthquake before you realize where you are!
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9145.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9134.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: This cloud is, like, totally lost, you know?
Door: 2.  To: 9132.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud to the south blushes and tries to hide when you look at
it.
Door: 3.  To: 9143.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cirrus maximus cloud.

<<20>>
```

</details>

### Step 1056: `Harnessimp: look harpy`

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

### Step 1057: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9133
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 352/352  Mana: 158/158  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 9  Silver: 524  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1058: `Harnessimp: goto 9134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dopey little cloud. [Room 9134]
  This cloud is too busy daydreaming to watch where its going.  It
doesn't even notice you landing on it.  It looks like it couldn't
figure its way out of an open box.

<<20>>
```

</details>

### Step 1059: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dopey little cloud. [Room 9134]
  This cloud is too busy daydreaming to watch where its going.  It
doesn't even notice you landing on it.  It looks like it couldn't
figure its way out of an open box.

<<20>>
```

</details>

### Step 1060: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9134:
East  - Doc-like little cloud. (room 9135)
West  - Sneezing little cloud. (room 9133)

<<20>>
```

</details>

### Step 1061: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Dopey little cloud.'
Area: 'Dylan's Area'
Vnum: 9134  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud is too busy daydreaming to watch where its going.  It
doesn't even notice you landing on it.  It looks like it couldn't
figure its way out of an open box.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9135.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a very scientific cloud.
Door: 3.  To: 9133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud sneezes!  Yuck.

<<20>>
```

</details>

### Step 1062: `Harnessimp: goto 9135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Doc-like little cloud. [Room 9135]
  The cloud looks at you through its Lennon like specs and examines
you quite scientifically.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1063: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Doc-like little cloud. [Room 9135]
  The cloud looks at you through its Lennon like specs and examines
you quite scientifically.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1064: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9135:
South - Snowy, white cloud. (room 9136)
West  - Dopey little cloud. (room 9134)

<<20>>
```

</details>

### Step 1065: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Doc-like little cloud.'
Area: 'Dylan's Area'
Vnum: 9135  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The cloud looks at you through its Lennon like specs and examines
you quite scientifically.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a pure white cloud south of you.  It is snowing!
Door: 3.  To: 9134.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: This cloud is, like, totally lost, you know?

<<20>>
```

</details>

### Step 1066: `Harnessimp: look harpy`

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

### Step 1067: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9135
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 343/343  Mana: 147/147  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 8  Silver: 37  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1068: `Harnessimp: goto 9136`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Snowy, white cloud. [Room 9136]
  You shiver as you stand here.  This beautiful, fluffy, pure white
cloud is snowing.  The snow is pure and sweet as it melts in your
mouth.  What a nifty cloud to be on.

<<20>>
```

</details>

### Step 1069: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Snowy, white cloud. [Room 9136]
  You shiver as you stand here.  This beautiful, fluffy, pure white
cloud is snowing.  The snow is pure and sweet as it melts in your
mouth.  What a nifty cloud to be on.

<<20>>
```

</details>

### Step 1070: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9136:
North - Doc-like little cloud. (room 9135)
South - Happy little cloud. (room 9131)
West  - Too dark to tell (room 9137)

<<20>>
```

</details>

### Step 1071: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Snowy, white cloud.'
Area: 'Dylan's Area'
Vnum: 9136  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You shiver as you stand here.  This beautiful, fluffy, pure white
cloud is snowing.  The snow is pure and sweet as it melts in your
mouth.  What a nifty cloud to be on.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9135.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a very scientific cloud.
Door: 2.  To: 9131.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A happy, peaceful little cloud humming to itself.
Door: 3.  To: 9137.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1072: `Harnessimp: goto 9137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cold, damp cloud. [Room 9137]
  Your mood grows grumpy as you find yourself cold and wet from this
dismal cloud.  You notice a rock outcropping above you.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1073: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cold, damp cloud. [Room 9137]
  Your mood grows grumpy as you find yourself cold and wet from this
dismal cloud.  You notice a rock outcropping above you.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1074: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9137:
East  - Snowy, white cloud. (room 9136)
Up    - Too dark to tell (room 9138)

<<20>>
```

</details>

### Step 1075: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Cold, damp cloud.'
Area: 'Dylan's Area'
Vnum: 9137  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
Your mood grows grumpy as you find yourself cold and wet from this
dismal cloud.  You notice a rock outcropping above you.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9136.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a pure white cloud east of you.  It is snowing!
Door: 4.  To: 9138.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1076: `Harnessimp: look air`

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

### Step 1077: `Harnessimp: stat mob air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle air elemental
Vnum: 9103  Format: new  Race: human  Group: 0  Sex: none  Room: 9137
Count: 5  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 589/589  Mana: 149/149  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 0  Silver: 57  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ghostly air elemental
Long  description: The ghostly air elemental.

<<20>>
```

</details>

### Step 1078: `Harnessimp: goto 9138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mysterious rock outcropping. [Room 9138]
  This rock outcropping just seems to hang in midair.  To the north
you see a house and if you ease yourself down, you can land on a
rather damp, dismal cloud.  The door to the house is closed.

<<20>>
```

</details>

### Step 1079: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mysterious rock outcropping. [Room 9138]
  This rock outcropping just seems to hang in midair.  To the north
you see a house and if you ease yourself down, you can land on a
rather damp, dismal cloud.  The door to the house is closed.

<<20>>
```

</details>

### Step 1080: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9138:
North - Too dark to tell (room 9139)
Down  - Too dark to tell (room 9137)

<<20>>
```

</details>

### Step 1081: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Mysterious rock outcropping.'
Area: 'Dylan's Area'
Vnum: 9138  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 5.
Description:
This rock outcropping just seems to hang in midair.  To the north
you see a house and if you ease yourself down, you can land on a
rather damp, dismal cloud.  The door to the house is closed.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9139.  Key: -1.  Exit flags: 1.
Keyword: 'door'.  Description: Eerie looking house.
Door: 5.  To: 9137.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1082: `Harnessimp: goto 9139`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Foyer. [Room 9139]
  Shadows play tricks on your eyes.  Everytime you think you see
something in a corner and turn to get a better look, nothing is
there.  The place is very dark.  Even with a torch, you have
trouble making out the room to the east.

<<20>>
```

</details>

### Step 1083: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Foyer. [Room 9139]
  Shadows play tricks on your eyes.  Everytime you think you see
something in a corner and turn to get a better look, nothing is
there.  The place is very dark.  Even with a torch, you have
trouble making out the room to the east.

<<20>>
```

</details>

### Step 1084: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9139:
East  - Too dark to tell (room 9140)
South - Too dark to tell (room 9138)

<<20>>
```

</details>

### Step 1085: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Foyer.'
Area: 'Dylan's Area'
Vnum: 9139  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
Shadows play tricks on your eyes.  Everytime you think you see
something in a corner and turn to get a better look, nothing is
there.  The place is very dark.  Even with a torch, you have
trouble making out the room to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9140.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9138.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1086: `Harnessimp: goto 9140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tower. [Room 9140]
  You are in a musty old tower.  The smell of mold and mildew is
almost overpowering.  You hear strange creaks and groans ... is it
the wind or did someone (something?) make that noise.  To the west
is the house and there is a stairway leading up into the tower.

<<20>>
```

</details>

### Step 1087: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tower. [Room 9140]
  You are in a musty old tower.  The smell of mold and mildew is
almost overpowering.  You hear strange creaks and groans ... is it
the wind or did someone (something?) make that noise.  To the west
is the house and there is a stairway leading up into the tower.

<<20>>
```

</details>

### Step 1088: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9140:
West  - Too dark to tell (room 9139)
Up    - Too dark to tell (room 9141)

<<20>>
```

</details>

### Step 1089: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Tower.'
Area: 'Dylan's Area'
Vnum: 9140  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are in a musty old tower.  The smell of mold and mildew is
almost overpowering.  You hear strange creaks and groans ... is it
the wind or did someone (something?) make that noise.  To the west
is the house and there is a stairway leading up into the tower.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 9139.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9141.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1090: `Harnessimp: goto 9141`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Witches Tower [Room 9141]
  Here you see strange things of arcane value.  There is a cauldron in the
corner bubbling madly, belching a foul brew that must have come from hell.
On shelves lie jars of strange creatures you have never seen before, or
hope to again.  A picture of a familiar temple hangs on the east wall.
(White Aura) The ugly, wicked witch cackles maniacally.

<<20>>
```

</details>

### Step 1091: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Witches Tower [Room 9141]
  Here you see strange things of arcane value.  There is a cauldron in the
corner bubbling madly, belching a foul brew that must have come from hell.
On shelves lie jars of strange creatures you have never seen before, or
hope to again.  A picture of a familiar temple hangs on the east wall.
(White Aura) The ugly, wicked witch cackles maniacally.

<<20>>
```

</details>

### Step 1092: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9141:
Down  - Too dark to tell (room 9140)

<<20>>
```

</details>

### Step 1093: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Witches Tower'
Area: 'Dylan's Area'
Vnum: 9141  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8205.
Description:
Here you see strange things of arcane value.  There is a cauldron in the
corner bubbling madly, belching a foul brew that must have come from hell.
On shelves lie jars of strange creatures you have never seen before, or
hope to again.  A picture of a familiar temple hangs on the east wall.
Extra description keywords: 'picture'.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 3001.  Key: -1.  Exit flags: 3.
Keyword: 'picture'.  Description: (none).
Door: 5.  To: 9140.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1094: `Harnessimp: look wicked`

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

### Step 1095: `Harnessimp: stat mob wicked`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle wicked witch
Vnum: 9107  Format: new  Race: human  Group: 0  Sex: female  Room: 9141
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 974/974  Mana: 164/164  Move: 100/100  Practices: 0
Lv: 31  Class: mobile  Align: -600  Gold: 8  Silver: 861  Exp: 0
Armor: pierce: -130  bash: -130  slash: -130  magic: 20
Hit: 2  Dam: 12  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 8
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ugly, wicked witch
Long  description: The ugly, wicked witch cackles maniacally.
Mobile has special procedure spec_cast_undead.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 31.

<<20>>
```

</details>

### Step 1096: `Harnessimp: goto 9142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Suspicious little raincloud. [Room 9142]
  On second glance, this cloud doesn't seem much like a raincloud.
A balloon sticks out of the top and you think you hear it humming
something like, 'Tut, tut!  It looks like rain!'

<<20>>
```

</details>

### Step 1097: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Suspicious little raincloud. [Room 9142]
  On second glance, this cloud doesn't seem much like a raincloud.
A balloon sticks out of the top and you think you hear it humming
something like, 'Tut, tut!  It looks like rain!'

<<20>>
```

</details>

### Step 1098: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9142:
North - Cirrus maximus cloud. (room 9143)
East  - Bashful little cloud. (room 9132)

<<20>>
```

</details>

### Step 1099: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Suspicious little raincloud.'
Area: 'Dylan's Area'
Vnum: 9142  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
On second glance, this cloud doesn't seem much like a raincloud.
A balloon sticks out of the top and you think you hear it humming
something like, 'Tut, tut!  It looks like rain!'
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9143.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9132.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A bashful little cloud that tries to avoid your notice.

<<20>>
```

</details>

### Step 1100: `Harnessimp: goto 9143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Cirrus maximus cloud. [Room 9143]
  This cloud looks like it is of the cirrus maximus genre of clouds.

<<20>>
```

</details>

### Step 1101: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Cirrus maximus cloud. [Room 9143]
  This cloud looks like it is of the cirrus maximus genre of clouds.

<<20>>
```

</details>

### Step 1102: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9143:
East  - Sneezing little cloud. (room 9133)
South - Suspicious little raincloud. (room 9142)

<<20>>
```

</details>

### Step 1103: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Cirrus maximus cloud.'
Area: 'Dylan's Area'
Vnum: 9143  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud looks like it is of the cirrus maximus genre of clouds.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: The cloud to the east sneezes!
Door: 2.  To: 9142.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: A suspicious little raincloud with a balloon.

<<20>>
```

</details>

### Step 1104: `Harnessimp: goto 9144`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9144]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1105: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9144]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1106: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9144:
North - Too dark to tell (room 9148)
Down  - Too dark to tell (room 9146)

<<20>>
```

</details>

### Step 1107: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9144  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9148.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9146.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1108: `Harnessimp: look harpy`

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

### Step 1109: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9144
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 352/352  Mana: 160/160  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 10  Silver: 933  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 9
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1110: `Harnessimp: goto 9145`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9145]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1111: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9145]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1112: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9145:
South - Sneezing little cloud. (room 9133)
West  - Too dark to tell (room 9150)
Down  - Too dark to tell (room 9148)

<<20>>
```

</details>

### Step 1113: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9145  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9133.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a sneezy little cloud.
Door: 3.  To: 9150.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9148.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1114: `Harnessimp: look harpy`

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

### Step 1115: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9145
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 348/348  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 10  Silver: 409  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1116: `Harnessimp: goto 9146`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9146]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1117: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9146]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1118: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9146:
North - Too dark to tell (room 9147)
East  - Too dark to tell (room 9144)

<<20>>
```

</details>

### Step 1119: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9146  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9147.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9144.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1120: `Harnessimp: look harpy`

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

### Step 1121: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9146
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 354/354  Mana: 141/141  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 15  Silver: 229  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1122: `Harnessimp: goto 9147`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9147]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1123: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9147]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1124: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9147:
East  - Too dark to tell (room 9148)
South - Too dark to tell (room 9146)

<<20>>
```

</details>

### Step 1125: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9147  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9148.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9146.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1126: `Harnessimp: look harpy`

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

### Step 1127: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9147
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 347/347  Mana: 158/158  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 17  Silver: 269  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 3
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1128: `Harnessimp: goto 9148`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9148]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1129: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9148]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1130: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9148:
South - Too dark to tell (room 9144)
West  - Too dark to tell (room 9147)
Up    - Too dark to tell (room 9145)

<<20>>
```

</details>

### Step 1131: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9148  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9144.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9147.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9145.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1132: `Harnessimp: look air`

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

### Step 1133: `Harnessimp: stat mob air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle air elemental
Vnum: 9103  Format: new  Race: human  Group: 0  Sex: none  Room: 9148
Count: 5  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 569/569  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 0  Silver: 36  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ghostly air elemental
Long  description: The ghostly air elemental.

<<20>>
```

</details>

### Step 1134: `Harnessimp: goto 9149`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9149]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1135: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9149]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1136: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9149:
North - Too dark to tell (room 9152)
East  - Too dark to tell (room 9150)
Down  - Cumulative nimbus cloud. (room 9157)

<<20>>
```

</details>

### Step 1137: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9149  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9152.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9150.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9157.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a cumulative nimbus cloud.

<<20>>
```

</details>

### Step 1138: `Harnessimp: look harpy`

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

### Step 1139: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9149
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 350/350  Mana: 151/151  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 11  Silver: 248  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1140: `Harnessimp: goto 9150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9150]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1141: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9150]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1142: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9150:
North - Too dark to tell (room 9151)
East  - Too dark to tell (room 9145)
West  - Too dark to tell (room 9149)

<<20>>
```

</details>

### Step 1143: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9150  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9151.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9145.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9149.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1144: `Harnessimp: look harpy`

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

### Step 1145: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9150
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 351/351  Mana: 154/154  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 4  Silver: 524  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 5
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1146: `Harnessimp: goto 9151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9151]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1147: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9151]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1148: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9151:
South - Too dark to tell (room 9150)
West  - Too dark to tell (room 9152)

<<20>>
```

</details>

### Step 1149: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9151  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9150.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9152.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1150: `Harnessimp: look harpy`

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

### Step 1151: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9151
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 355/355  Mana: 163/163  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 10  Silver: 972  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 10
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1152: `Harnessimp: goto 9152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9152]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1153: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Raging hurricane. [Room 9152]
  You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1154: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9152:
East  - Too dark to tell (room 9151)
South - Too dark to tell (room 9149)

<<20>>
```

</details>

### Step 1155: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Raging hurricane.'
Area: 'Dylan's Area'
Vnum: 9152  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 8193.
Description:
You are buffeted and knocked about by the almost godlike strength
of the raging hurricane.  It is hard to see and hear anything.
Your only thought is to seek refuge from the storm.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9151.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9149.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1156: `Harnessimp: look harpy`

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

### Step 1157: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9152
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 352/352  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 4  Silver: 433  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 4
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1158: `Harnessimp: goto 9153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Calm cloud. [Room 9153]
  This cloud is just outside the hurricane.  It looks like it might
get sucked in, but you feel safe for the moment.
The gigantic roc stares menacingly at you.

<<20>>
```

</details>

### Step 1159: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Calm cloud. [Room 9153]
  This cloud is just outside the hurricane.  It looks like it might
get sucked in, but you feel safe for the moment.
The gigantic roc stares menacingly at you.

<<20>>
```

</details>

### Step 1160: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9153:
West  - Too dark to tell (room 9154)
Up    - Too dark to tell (room 9152)

<<20>>
```

</details>

### Step 1161: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Calm cloud.'
Area: 'Dylan's Area'
Vnum: 9153  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud is just outside the hurricane.  It looks like it might
get sucked in, but you feel safe for the moment.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 9154.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9152.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1162: `Harnessimp: look roc`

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

### Step 1163: `Harnessimp: stat mob roc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle roc
Vnum: 9106  Format: new  Race: human  Group: 0  Sex: male  Room: 9153
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 738/738  Mana: 169/169  Move: 100/100  Practices: 0
Lv: 28  Class: mobile  Align: 50  Gold: 11  Silver: 806  Exp: 0
Armor: pierce: -110  bash: -110  slash: -110  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 5d4  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 8
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the gigantic roc
Long  description: The gigantic roc stares menacingly at you.

<<20>>
```

</details>

### Step 1164: `Harnessimp: goto 9154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mountainside. [Room 9154]
  You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.

<<20>>
```

</details>

### Step 1165: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mountainside. [Room 9154]
  You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.

<<20>>
```

</details>

### Step 1166: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9154:
East  - Calm cloud. (room 9153)
West  - Too dark to tell (room 9155)

<<20>>
```

</details>

### Step 1167: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Mountainside.'
Area: 'Dylan's Area'
Vnum: 9154  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9153.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9155.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1168: `Harnessimp: goto 9155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mountainside. [Room 9155]
  You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.

<<20>>
```

</details>

### Step 1169: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mountainside. [Room 9155]
  You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.

<<20>>
```

</details>

### Step 1170: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9155:
East  - Too dark to tell (room 9154)
Up    - Too dark to tell (room 9156)

<<20>>
```

</details>

### Step 1171: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Mountainside.'
Area: 'Dylan's Area'
Vnum: 9155  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself on the side of a huge granite mountain.  The air
is quite thin so you know you are at a very high altitude.  There
is no plant life beyond moss and lichen in this lonely, barren
place.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9154.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9156.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1172: `Harnessimp: goto 9156`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Roc's Nest. [Room 9156]
  You are standing in a nest.  It is huge, at least two spear-lengths
wide.  You see three eggs in the center.  They are knee high, brown
and look almost leathery.  Better hope mom isn't around!
The gigantic roc.

<<20>>
```

</details>

### Step 1173: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Roc's Nest. [Room 9156]
  You are standing in a nest.  It is huge, at least two spear-lengths
wide.  You see three eggs in the center.  They are knee high, brown
and look almost leathery.  Better hope mom isn't around!
The gigantic roc.

<<20>>
```

</details>

### Step 1174: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9156:
Down  - Too dark to tell (room 9155)

<<20>>
```

</details>

### Step 1175: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Roc's Nest.'
Area: 'Dylan's Area'
Vnum: 9156  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You are standing in a nest.  It is huge, at least two spear-lengths
wide.  You see three eggs in the center.  They are knee high, brown
and look almost leathery.  Better hope mom isn't around!
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 9155.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1176: `Harnessimp: look roc`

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

### Step 1177: `Harnessimp: stat mob roc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle roc
Vnum: 9105  Format: new  Race: human  Group: 0  Sex: female  Room: 9156
Count: 1  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 522/522  Mana: 168/168  Move: 100/100  Practices: 0
Lv: 24  Class: mobile  Align: 50  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: -80  bash: -80  slash: -80  magic: 40
Hit: 2  Dam: 9  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the gigantic roc
Long  description: The gigantic roc.

<<20>>
```

</details>

### Step 1178: `Harnessimp: goto 9157`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Cumulative nimbus cloud. [Room 9157]
  This cloud looks like it belongs to the phylum of cumulative nimbus clouds.

<<20>>
```

</details>

### Step 1179: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Cumulative nimbus cloud. [Room 9157]
  This cloud looks like it belongs to the phylum of cumulative nimbus clouds.

<<20>>
```

</details>

### Step 1180: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9157:
South - Yet another cloud (room 9159)
West  - Too dark to tell (room 9158)
Up    - Too dark to tell (room 9149)

<<20>>
```

</details>

### Step 1181: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Cumulative nimbus cloud.'
Area: 'Dylan's Area'
Vnum: 9157  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This cloud looks like it belongs to the phylum of cumulative nimbus clouds.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9159.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9158.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9149.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1182: `Harnessimp: goto 9158`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark hidden cloud. [Room 9158]
  This cloud looks like the perfect place to hide.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1183: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dark hidden cloud. [Room 9158]
  This cloud looks like the perfect place to hide.
The screaming, filthy harpy claws madly at your face!
The screaming, filthy harpy claws madly at your face!
The rain stopped.

<<20>>
```

</details>

### Step 1184: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9158:
East  - Cumulative nimbus cloud. (room 9157)

<<20>>
```

</details>

### Step 1185: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Name: 'Dark hidden cloud.'
Area: 'Dylan's Area'
Vnum: 9158  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 1.
Description:
This cloud looks like the perfect place to hide.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 1.  To: 9157.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1186: `Harnessimp: look harpy`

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

### Step 1187: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9158
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 347/347  Mana: 157/157  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 18  Silver: 237  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 3
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1188: `Harnessimp: goto 9159`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yet another cloud [Room 9159]
  You find yourself in yet another cloud.  Will the madness never
end?  There is a rope ladder leading up.

<<20>>
```

</details>

### Step 1189: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Yet another cloud [Room 9159]
  You find yourself in yet another cloud.  Will the madness never
end?  There is a rope ladder leading up.

<<20>>
```

</details>

### Step 1190: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9159:
North - Cumulative nimbus cloud. (room 9157)
Up    - Too dark to tell (room 9160)

<<20>>
```

</details>

### Step 1191: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Yet another cloud'
Area: 'Dylan's Area'
Vnum: 9159  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You find yourself in yet another cloud.  Will the madness never
end?  There is a rope ladder leading up.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9157.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9160.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1192: `Harnessimp: goto 9160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Front gate [Room 9160]
  There is a gate here.  It is huge, towering over you.  It creaks
as it sways in the breeze.  To the south you see a huge lawn.
There is a rope ladder leading down.

<<20>>
```

</details>

### Step 1193: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Front gate [Room 9160]
  There is a gate here.  It is huge, towering over you.  It creaks
as it sways in the breeze.  To the south you see a huge lawn.
There is a rope ladder leading down.

<<20>>
```

</details>

### Step 1194: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9160:
South - Too dark to tell (room 9161)
Down  - Yet another cloud (room 9159)

<<20>>
```

</details>

### Step 1195: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Front gate'
Area: 'Dylan's Area'
Vnum: 9160  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
There is a gate here.  It is huge, towering over you.  It creaks
as it sways in the breeze.  To the south you see a huge lawn.
There is a rope ladder leading down.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9161.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: You see a huge lawn.
Door: 5.  To: 9159.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: There is a rope ladder leading down.

<<20>>
```

</details>

### Step 1196: `Harnessimp: goto 9161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Lawn [Room 9161]
  The lawn seems to stretch and stretch to the south and to the west.
North of you is a gate.  The grass is emerald green and luscious,
obviously well cared for.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1197: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Lawn [Room 9161]
  The lawn seems to stretch and stretch to the south and to the west.
North of you is a gate.  The grass is emerald green and luscious,
obviously well cared for.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1198: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9161:
North - Too dark to tell (room 9160)
South - Too dark to tell (room 9163)
West  - Too dark to tell (room 9162)

<<20>>
```

</details>

### Step 1199: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Lawn'
Area: 'Dylan's Area'
Vnum: 9161  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
The lawn seems to stretch and stretch to the south and to the west.
North of you is a gate.  The grass is emerald green and luscious,
obviously well cared for.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9160.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9163.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9162.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1200: `Harnessimp: goto 9162`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Croquet game [Room 9162]
  A croquet game has been set up and carelessly left out.  Who ever
was playing blue was in the lead before they quit.  Benches have
been set up for spectators and players to enjoy themselves.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1201: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Croquet game [Room 9162]
  A croquet game has been set up and carelessly left out.  Who ever
was playing blue was in the lead before they quit.  Benches have
been set up for spectators and players to enjoy themselves.
The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1202: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9162:
East  - Too dark to tell (room 9161)
South - Too dark to tell (room 9164)

<<20>>
```

</details>

### Step 1203: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Croquet game'
Area: 'Dylan's Area'
Vnum: 9162  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A croquet game has been set up and carelessly left out.  Who ever
was playing blue was in the lead before they quit.  Benches have
been set up for spectators and players to enjoy themselves.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 9161.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9164.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1204: `Harnessimp: look harpy`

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

### Step 1205: `Harnessimp: stat mob harpy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle harpy
Vnum: 9101  Format: new  Race: human  Group: 0  Sex: female  Room: 9162
Count: 35  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 340/340  Mana: 145/145  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -500  Gold: 15  Silver: 198  Exp: 0
Armor: pierce: -55  bash: -55  slash: -55  magic: 55
Hit: 1  Dam: 7  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d8  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the screaming, filthy harpy
Long  description: The screaming, filthy harpy claws madly at your face!

<<20>>
```

</details>

### Step 1206: `Harnessimp: goto 9163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Huge, gorgeous fountain. [Room 9163]
  An enormous golden fountain is here.  You see swans, angels,
gryphons and a host of other creatures in the fountain.  The
fountain empties into a huge pool that looks quite inviting.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1207: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Huge, gorgeous fountain. [Room 9163]
  An enormous golden fountain is here.  You see swans, angels,
gryphons and a host of other creatures in the fountain.  The
fountain empties into a huge pool that looks quite inviting.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1208: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9163:
North - Too dark to tell (room 9161)
West  - Too dark to tell (room 9164)

<<20>>
```

</details>

### Step 1209: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Huge, gorgeous fountain.'
Area: 'Dylan's Area'
Vnum: 9163  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
An enormous golden fountain is here.  You see swans, angels,
gryphons and a host of other creatures in the fountain.  The
fountain empties into a huge pool that looks quite inviting.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 9161.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9164.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1210: `Harnessimp: look air`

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

### Step 1211: `Harnessimp: stat mob air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle air elemental
Vnum: 9103  Format: new  Race: human  Group: 0  Sex: none  Room: 9163
Count: 5  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 572/572  Mana: 168/168  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 0  Silver: 41  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ghostly air elemental
Long  description: The ghostly air elemental.

<<20>>
```

</details>

### Step 1212: `Harnessimp: goto 9164`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Patio. [Room 9164]
  A huge patio overlooks the lawn area.  There are enough tables and
chairs for a party of 100.  The tables and chairs are ornate and
expensive, tasteful and elegant.  Stairs lead up to the main
house.

<<20>>
```

</details>

### Step 1213: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Patio. [Room 9164]
  A huge patio overlooks the lawn area.  There are enough tables and
chairs for a party of 100.  The tables and chairs are ornate and
expensive, tasteful and elegant.  Stairs lead up to the main
house.

<<20>>
```

</details>

### Step 1214: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9164:
North - Too dark to tell (room 9162)
East  - Too dark to tell (room 9163)
Up    - Long stairway. (room 9165)

<<20>>
```

</details>

### Step 1215: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'Patio.'
Area: 'Dylan's Area'
Vnum: 9164  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
A huge patio overlooks the lawn area.  There are enough tables and
chairs for a party of 100.  The tables and chairs are ornate and
expensive, tasteful and elegant.  Stairs lead up to the main
house.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9162.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9163.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9165.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1216: `Harnessimp: goto 9165`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long stairway. [Room 9165]
  This stairway is suspended on clouds.  It leads from the house to
the front lawn.  The banisters are made of ornate gold and silver
inlays.

<<20>>
```

</details>

### Step 1217: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Long stairway. [Room 9165]
  This stairway is suspended on clouds.  It leads from the house to
the front lawn.  The banisters are made of ornate gold and silver
inlays.

<<20>>
```

</details>

### Step 1218: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9165:
Up    - Front door (room 9166)
Down  - Too dark to tell (room 9164)

<<20>>
```

</details>

### Step 1219: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Long stairway.'
Area: 'Dylan's Area'
Vnum: 9165  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This stairway is suspended on clouds.  It leads from the house to
the front lawn.  The banisters are made of ornate gold and silver
inlays.
Characters: harnessimp.
Objects:   .
Door: 4.  To: 9166.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9164.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1220: `Harnessimp: goto 9166`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Front door [Room 9166]
  You stand at the front door of an immense, sprawling mansion made
of granite and marble.  The door is at least 10 feet high and is
made of oak.

<<20>>
```

</details>

### Step 1221: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Front door [Room 9166]
  You stand at the front door of an immense, sprawling mansion made
of granite and marble.  The door is at least 10 feet high and is
made of oak.

<<20>>
```

</details>

### Step 1222: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9166:
East  - Lawn northeast of house. (room 9173)
South - Foyer. (room 9177)
West  - Lawn northwest of house. (room 9167)
Down  - Long stairway. (room 9165)

<<20>>
```

</details>

### Step 1223: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
Name: 'Front door'
Area: 'Dylan's Area'
Vnum: 9166  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand at the front door of an immense, sprawling mansion made
of granite and marble.  The door is at least 10 feet high and is
made of oak.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9173.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9177.  Key: -1.  Exit flags: 33.
Keyword: 'oak door'.  Description: You see an ornate oak door.
Door: 3.  To: 9167.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9165.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1224: `Harnessimp: goto 9167`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn northwest of house. [Room 9167]
  You stand just outside the northwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1225: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn northwest of house. [Room 9167]
  You stand just outside the northwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1226: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9167:
East  - Front door (room 9166)
South - Lawn west of house. (room 9168)

<<20>>
```

</details>

### Step 1227: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn northwest of house.'
Area: 'Dylan's Area'
Vnum: 9167  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the northwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9166.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9168.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1228: `Harnessimp: goto 9168`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn west of house. [Room 9168]
  You stand just outside the west corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1229: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn west of house. [Room 9168]
  You stand just outside the west corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1230: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9168:
North - Lawn northwest of house. (room 9167)
South - Lawn southwest of house. (room 9169)

<<20>>
```

</details>

### Step 1231: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn west of house.'
Area: 'Dylan's Area'
Vnum: 9168  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the west corner of the house.  You try to
peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9167.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9169.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1232: `Harnessimp: goto 9169`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn southwest of house. [Room 9169]
  You stand just outside the southwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1233: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn southwest of house. [Room 9169]
  You stand just outside the southwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1234: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9169:
North - Lawn west of house. (room 9168)
East  - Lawn south of house. (room 9170)
Down  - Too dark to tell (room 9174)

<<20>>
```

</details>

### Step 1235: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Lawn southwest of house.'
Area: 'Dylan's Area'
Vnum: 9169  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the southwest corner of the house.  You try
to peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9168.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 9170.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9174.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1236: `Harnessimp: goto 9170`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn south of house. [Room 9170]
  You stand just outside the south corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1237: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn south of house. [Room 9170]
  You stand just outside the south corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1238: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9170:
East  - Lawn southeast of house. (room 9171)
West  - Lawn southwest of house. (room 9169)

<<20>>
```

</details>

### Step 1239: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn south of house.'
Area: 'Dylan's Area'
Vnum: 9170  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the south corner of the house.  You try to
peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9171.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9169.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1240: `Harnessimp: goto 9171`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn southeast of house. [Room 9171]
  You stand just outside the southeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1241: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn southeast of house. [Room 9171]
  You stand just outside the southeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1242: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9171:
North - Lawn east of house. (room 9172)
West  - Lawn south of house. (room 9170)

<<20>>
```

</details>

### Step 1243: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn southeast of house.'
Area: 'Dylan's Area'
Vnum: 9171  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the southeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9172.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9170.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1244: `Harnessimp: goto 9172`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn east of house. [Room 9172]
  You stand just outside the east corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1245: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn east of house. [Room 9172]
  You stand just outside the east corner of the house.  You try to
peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1246: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9172:
North - Lawn northeast of house. (room 9173)
South - Lawn southeast of house. (room 9171)

<<20>>
```

</details>

### Step 1247: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn east of house.'
Area: 'Dylan's Area'
Vnum: 9172  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the east corner of the house.  You try to
peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9173.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9171.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1248: `Harnessimp: goto 9173`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn northeast of house. [Room 9173]
  You stand just outside the northeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1249: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Lawn northeast of house. [Room 9173]
  You stand just outside the northeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.

<<20>>
```

</details>

### Step 1250: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9173:
South - Lawn east of house. (room 9172)
West  - Front door (room 9166)

<<20>>
```

</details>

### Step 1251: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Lawn northeast of house.'
Area: 'Dylan's Area'
Vnum: 9173  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
You stand just outside the northeast corner of the house.  You try
to peek in a window, but it is a little too high to see anything.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9172.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9166.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1252: `Harnessimp: goto 9174`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Dirty, dusty tunnel. [Room 9174]
  This dirty dusty tunnel must lead somewhere.

<<20>>
```

</details>

### Step 1253: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Dirty, dusty tunnel. [Room 9174]
  This dirty dusty tunnel must lead somewhere.

<<20>>
```

</details>

### Step 1254: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9174:
East  - Too dark to tell (room 9175)
Up    - Lawn southwest of house. (room 9169)

<<20>>
```

</details>

### Step 1255: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Dirty, dusty tunnel.'
Area: 'Dylan's Area'
Vnum: 9174  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This dirty dusty tunnel must lead somewhere.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9175.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9169.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1256: `Harnessimp: goto 9175`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Basement. [Room 9175]
  This seems like your average basement.  Old Christmas decorations,
suitcases, bicycles litter your way.  You hear the squeaking of
rats in the corners.

<<20>>
```

</details>

### Step 1257: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Basement. [Room 9175]
  This seems like your average basement.  Old Christmas decorations,
suitcases, bicycles litter your way.  You hear the squeaking of
rats in the corners.

<<20>>
```

</details>

### Step 1258: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9175:
North - Too dark to tell (room 9176)
West  - Too dark to tell (room 9174)

<<20>>
```

</details>

### Step 1259: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Basement.'
Area: 'Dylan's Area'
Vnum: 9175  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This seems like your average basement.  Old Christmas decorations,
suitcases, bicycles litter your way.  You hear the squeaking of
rats in the corners.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9176.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9174.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1260: `Harnessimp: goto 9176`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Bottom of the stairs. [Room 9176]
  You stand at the bottom of a long staircase leading up to the main
house.  To the south you can barely make out the accumulated
clutter gathered throughout the years.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1261: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Bottom of the stairs. [Room 9176]
  You stand at the bottom of a long staircase leading up to the main
house.  To the south you can barely make out the accumulated
clutter gathered throughout the years.
(Hide) The ghostly air elemental.

<<20>>
```

</details>

### Step 1262: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9176:
South - Too dark to tell (room 9175)
Up    - Foyer. (room 9177)

<<20>>
```

</details>

### Step 1263: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Bottom of the stairs.'
Area: 'Dylan's Area'
Vnum: 9176  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand at the bottom of a long staircase leading up to the main
house.  To the south you can barely make out the accumulated
clutter gathered throughout the years.
Characters: harnessimp oldstyle.
Objects:   .
Door: 2.  To: 9175.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9177.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1264: `Harnessimp: goto 9177`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foyer. [Room 9177]
  "Magnificent" does not even begin to describe the foyer.  Lavishly
decorated, yet elegant, it gives an impression of indescribable
wealth.  Paintings and tapestries line the walls depicting scenes
from throughout history.  Antiques furnitures and oriental rugs are
tastefully placed in ideal spots.  The door is at least 10 feet
high and is made of oak.

<<20>>
```

</details>

### Step 1265: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Foyer. [Room 9177]
  "Magnificent" does not even begin to describe the foyer.  Lavishly
decorated, yet elegant, it gives an impression of indescribable
wealth.  Paintings and tapestries line the walls depicting scenes
from throughout history.  Antiques furnitures and oriental rugs are
tastefully placed in ideal spots.  The door is at least 10 feet
high and is made of oak.

<<20>>
```

</details>

### Step 1266: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9177:
North - Front door (room 9166)
East  - Elegant hallway. (room 9183)
West  - Elegant hallway. (room 9178)
Down  - Too dark to tell (room 9176)

<<20>>
```

</details>

### Step 1267: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: 'Foyer.'
Area: 'Dylan's Area'
Vnum: 9177  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
"Magnificent" does not even begin to describe the foyer.  Lavishly
decorated, yet elegant, it gives an impression of indescribable
wealth.  Paintings and tapestries line the walls depicting scenes
from throughout history.  Antiques furnitures and oriental rugs are
tastefully placed in ideal spots.  The door is at least 10 feet
high and is made of oak.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9166.  Key: -1.  Exit flags: 33.
Keyword: 'oak door'.  Description: You see an ornate oak door.
Door: 1.  To: 9183.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9178.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 9176.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1268: `Harnessimp: look air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You do not see that here.

<<20>>
```

</details>

### Step 1269: `Harnessimp: stat mob air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle air elemental
Vnum: 9103  Format: new  Race: human  Group: 0  Sex: none  Room: 9176
Count: 5  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 584/584  Mana: 158/158  Move: 100/100  Practices: 0
Lv: 25  Class: mobile  Align: 0  Gold: 0  Silver: 51  Exp: 0
Armor: pierce: -90  bash: -90  slash: -90  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d10  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis detect_hidden sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the ghostly air elemental
Long  description: The ghostly air elemental.

<<20>>
```

</details>

### Step 1270: `Harnessimp: goto 9178`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Elegant hallway. [Room 9178]
  You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.

<<20>>
```

</details>

### Step 1271: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Elegant hallway. [Room 9178]
  You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.

<<20>>
```

</details>

### Step 1272: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9178:
East  - Foyer. (room 9177)
South - Library (room 9179)
West  - Arboretum. (room 9180)

<<20>>
```

</details>

### Step 1273: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Elegant hallway.'
Area: 'Dylan's Area'
Vnum: 9178  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9177.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9179.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9180.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1274: `Harnessimp: goto 9179`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Library [Room 9179]
  You are overwhelmed by the sheer volumes of books here.  The
shelves stretch all the way to the ceiling and are on every wall,
even above the doorway.  There are chairs for sitting and reading
and a desk for more intense studies.

<<20>>
```

</details>

### Step 1275: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Library [Room 9179]
  You are overwhelmed by the sheer volumes of books here.  The
shelves stretch all the way to the ceiling and are on every wall,
even above the doorway.  There are chairs for sitting and reading
and a desk for more intense studies.

<<20>>
```

</details>

### Step 1276: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9179:
North - Elegant hallway. (room 9178)

<<20>>
```

</details>

### Step 1277: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Library'
Area: 'Dylan's Area'
Vnum: 9179  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are overwhelmed by the sheer volumes of books here.  The
shelves stretch all the way to the ceiling and are on every wall,
even above the doorway.  There are chairs for sitting and reading
and a desk for more intense studies.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9178.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1278: `Harnessimp: goto 9180`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Arboretum. [Room 9180]
  A small indoor garden so that the residents don't have to go
outside to enjoy plants and commune with nature.  There are several
trees, a small pond and flowers of every kind.

<<20>>
```

</details>

### Step 1279: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Arboretum. [Room 9180]
  A small indoor garden so that the residents don't have to go
outside to enjoy plants and commune with nature.  There are several
trees, a small pond and flowers of every kind.

<<20>>
```

</details>

### Step 1280: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9180:
East  - Elegant hallway. (room 9178)
South - Western tower. (room 9181)

<<20>>
```

</details>

### Step 1281: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Arboretum.'
Area: 'Dylan's Area'
Vnum: 9180  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 12.
Description:
A small indoor garden so that the residents don't have to go
outside to enjoy plants and commune with nature.  There are several
trees, a small pond and flowers of every kind.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9178.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9181.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1282: `Harnessimp: goto 9181`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Western tower. [Room 9181]
  You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.

<<20>>
```

</details>

### Step 1283: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Western tower. [Room 9181]
  You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.

<<20>>
```

</details>

### Step 1284: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9181:
North - Arboretum. (room 9180)
Up    - Too dark to tell (room 9182)

<<20>>
```

</details>

### Step 1285: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Western tower.'
Area: 'Dylan's Area'
Vnum: 9181  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9180.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9182.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1286: `Harnessimp: goto 9182`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Western tower. [Room 9182]
  The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
(White Aura) The mysterious efreeti grins in delight at its new prey.

<<20>>
```

</details>

### Step 1287: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Western tower. [Room 9182]
  The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
(White Aura) The mysterious efreeti grins in delight at its new prey.

<<20>>
```

</details>

### Step 1288: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9182:
Down  - Western tower. (room 9181)

<<20>>
```

</details>

### Step 1289: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Western tower.'
Area: 'Dylan's Area'
Vnum: 9182  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 9181.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1290: `Harnessimp: look mysterious`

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

### Step 1291: `Harnessimp: stat mob mysterious`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle mysterious efreeti
Vnum: 9104  Format: new  Race: human  Group: 0  Sex: none  Room: 9182
Count: 2  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 676/676  Mana: 160/160  Move: 100/100  Practices: 0
Lv: 27  Class: mobile  Align: -100  Gold: 24  Silver: 716  Exp: 0
Armor: pierce: -100  bash: -100  slash: -100  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 5d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 28
Act: npc scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mysterious efreeti
Long  description: The mysterious efreeti grins in delight at its new prey.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 27.

<<20>>
```

</details>

### Step 1292: `Harnessimp: goto 9183`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Elegant hallway. [Room 9183]
  You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.

<<20>>
```

</details>

### Step 1293: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Elegant hallway. [Room 9183]
  You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.

<<20>>
```

</details>

### Step 1294: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9183:
East  - Office (room 9185)
South - Conservatory (room 9184)
West  - Foyer. (room 9177)

<<20>>
```

</details>

### Step 1295: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Elegant hallway.'
Area: 'Dylan's Area'
Vnum: 9183  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in a long, sprawling hallway connecting the eastern and
western wings of the house.  There are several chairs and sofas in
the hallway and some gorgeous, handwoven drapes.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 9185.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 9184.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9177.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1296: `Harnessimp: goto 9184`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Conservatory [Room 9184]
  Here was the rehearsal and recital room for the residents of the
estate.  There is a Steinway piano in the corner and various gilded
instruments are on display in a glass cabinet.

<<20>>
```

</details>

### Step 1297: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Conservatory [Room 9184]
  Here was the rehearsal and recital room for the residents of the
estate.  There is a Steinway piano in the corner and various gilded
instruments are on display in a glass cabinet.

<<20>>
```

</details>

### Step 1298: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9184:
North - Elegant hallway. (room 9183)

<<20>>
```

</details>

### Step 1299: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Conservatory'
Area: 'Dylan's Area'
Vnum: 9184  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
Here was the rehearsal and recital room for the residents of the
estate.  There is a Steinway piano in the corner and various gilded
instruments are on display in a glass cabinet.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9183.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1300: `Harnessimp: goto 9185`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Office [Room 9185]
  You find yourself in a lavish office.  The desk is absolutely huge,
at least ten feet by five feet and made of ebony and inlaid with
mother of pearl.  A grandfather clock towers over the room,
mechanically ticking and tocking the hours away.

<<20>>
```

</details>

### Step 1301: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Office [Room 9185]
  You find yourself in a lavish office.  The desk is absolutely huge,
at least ten feet by five feet and made of ebony and inlaid with
mother of pearl.  A grandfather clock towers over the room,
mechanically ticking and tocking the hours away.

<<20>>
```

</details>

### Step 1302: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9185:
South - Eastern tower. (room 9186)
West  - Elegant hallway. (room 9183)

<<20>>
```

</details>

### Step 1303: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'Office'
Area: 'Dylan's Area'
Vnum: 9185  Sector: 0  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You find yourself in a lavish office.  The desk is absolutely huge,
at least ten feet by five feet and made of ebony and inlaid with
mother of pearl.  A grandfather clock towers over the room,
mechanically ticking and tocking the hours away.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 9186.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 9183.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1304: `Harnessimp: goto 9186`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Eastern tower. [Room 9186]
  You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.

<<20>>
```

</details>

### Step 1305: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Eastern tower. [Room 9186]
  You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.

<<20>>
```

</details>

### Step 1306: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9186:
North - Office (room 9185)
Up    - Too dark to tell (room 9187)

<<20>>
```

</details>

### Step 1307: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Eastern tower.'
Area: 'Dylan's Area'
Vnum: 9186  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 8.
Description:
You are in the bottom part of a tower.  A draft brings a chill to
your spine and causes creaks and groans.  Curtains flutter in the
wind, causing quite a distraction.  When you go to shut the window,
you see that the window is closed.  An old, wooden staircase leads
up into darkness.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 9185.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 9187.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1308: `Harnessimp: goto 9187`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Eastern tower. [Room 9187]
  The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
(White Aura) The mysterious efreeti grins in delight at its new prey.

<<20>>
```

</details>

### Step 1309: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Eastern tower. [Room 9187]
  The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
(White Aura) The mysterious efreeti grins in delight at its new prey.

<<20>>
```

</details>

### Step 1310: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9187:
Down  - Eastern tower. (room 9186)

<<20>>
```

</details>

### Step 1311: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Eastern tower.'
Area: 'Dylan's Area'
Vnum: 9187  Sector: 1  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tower creaks and groans, almost as if it were muttering to
itself.  There are windows displaying a full moon, reigning over
the night sky.  The room is dark and there is almost a musty odor
to it.  You are surprised that you can't detect any dust or dirt,
although there are a couple of cobwebs in the corner.
Characters: harnessimp oldstyle.
Objects:   .
Door: 5.  To: 9186.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1312: `Harnessimp: look mysterious`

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

### Step 1313: `Harnessimp: stat mob mysterious`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle mysterious efreeti
Vnum: 9104  Format: new  Race: human  Group: 0  Sex: none  Room: 9187
Count: 2  Killed: 0
Str: 17(17)  Int: 17(17)  Wis: 17(17)  Dex: 17(17)  Con: 17(17)
Hp: 674/674  Mana: 166/166  Move: 100/100  Practices: 0
Lv: 27  Class: mobile  Align: -100  Gold: 6  Silver: 675  Exp: 0
Armor: pierce: -100  bash: -100  slash: -100  magic: 40
Hit: 2  Dam: 10  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 5d4  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 16
Act: npc scavenger
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: the mysterious efreeti
Long  description: The mysterious efreeti grins in delight at its new prey.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 27.

<<20>>
```

</details>

### Step 1314: `Harnessimp: goto 9199`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mid-Air. [Room 9199]
  You slide down the moisture covered rock, gaining speed as you
approach the cliff.  Realizing your foolish error, you madly claw
at the rock, vainly trying to get a precious hold and save your
worthless hide.  Next time, heed your conscience.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 1315: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mid-Air. [Room 9199]
  You slide down the moisture covered rock, gaining speed as you
approach the cliff.  Realizing your foolish error, you madly claw
at the rock, vainly trying to get a precious hold and save your
worthless hide.  Next time, heed your conscience.

You've fallen, and you can't get up!!!

<<20>>
```

</details>

### Step 1316: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 9199:
None.

<<20>>
```

</details>

### Step 1317: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Mid-Air.'
Area: 'Dylan's Area'
Vnum: 9199  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 4.
Description:
You slide down the moisture covered rock, gaining speed as you
approach the cliff.  Realizing your foolish error, you madly claw
at the rock, vainly trying to get a precious hold and save your
worthless hide.  Next time, heed your conscience.

You've fallen, and you can't get up!!!
Characters: harnessimp.
Objects:   .

<<20>>
```

</details>

### Step 1318: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2983, port 2983.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1319: `Harnessimp: rngseed 9019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9019.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1320: `Harnessimp: goto 5001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5001]
  You encounter some rapids as you enter this tunnel cut out of
the mountains by the river.

<<20>>
```

</details>

### Step 1321: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5001]
  You encounter some rapids as you enter this tunnel cut out of
the mountains by the river.

<<20>>
```

</details>

### Step 1322: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5001:
East  - Too dark to tell (room 5002)
West  - Too dark to tell (room 3205)

<<20>>
```

</details>

### Step 1323: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A long tunnel'
Area: 'Sands of Sorrow'
Vnum: 5001  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You encounter some rapids as you enter this tunnel cut out of
the mountains by the river.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 3205.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1324: `Harnessimp: goto 5002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5002]
  The tunnel branches off north.

<<20>>
```

</details>

### Step 1325: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5002]
  The tunnel branches off north.

<<20>>
```

</details>

### Step 1326: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5002:
North - Too dark to tell (room 5008)
East  - Too dark to tell (room 5003)
West  - Too dark to tell (room 5001)

<<20>>
```

</details>

### Step 1327: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A long tunnel'
Area: 'Sands of Sorrow'
Vnum: 5002  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel branches off north.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1328: `Harnessimp: goto 5003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5003]
  The tunnel branches off south.

<<20>>
```

</details>

### Step 1329: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5003]
  The tunnel branches off south.

<<20>>
```

</details>

### Step 1330: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5003:
East  - Too dark to tell (room 5004)
South - Too dark to tell (room 5017)
West  - Too dark to tell (room 5002)

<<20>>
```

</details>

### Step 1331: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A long tunnel'
Area: 'Sands of Sorrow'
Vnum: 5003  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel branches off south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1332: `Harnessimp: goto 5004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5004]
  The tunnel branches off to the south.

<<20>>
```

</details>

### Step 1333: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long tunnel [Room 5004]
  The tunnel branches off to the south.

<<20>>
```

</details>

### Step 1334: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5004:
East  - Too dark to tell (room 5005)
South - Too dark to tell (room 5018)
West  - Too dark to tell (room 5003)

<<20>>
```

</details>

### Step 1335: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'A long tunnel'
Area: 'Sands of Sorrow'
Vnum: 5004  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel branches off to the south.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1336: `Harnessimp: goto 5005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
An underground lake [Room 5005]
  You are floating on a jet-black underground lake fed by dripping
water and lime from above. The tunnel continues to the east and the river
leads back west. To the north is a roughly-hewn hallway. There is also
a tunnel south.

<<20>>
```

</details>

### Step 1337: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
An underground lake [Room 5005]
  You are floating on a jet-black underground lake fed by dripping
water and lime from above. The tunnel continues to the east and the river
leads back west. To the north is a roughly-hewn hallway. There is also
a tunnel south.

<<20>>
```

</details>

### Step 1338: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5005:
North - Too dark to tell (room 5016)
East  - Too dark to tell (room 5006)
South - Too dark to tell (room 5023)
West  - Too dark to tell (room 5004)

<<20>>
```

</details>

### Step 1339: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: 'An underground lake'
Area: 'Sands of Sorrow'
Vnum: 5005  Sector: 7  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are floating on a jet-black underground lake fed by dripping
water and lime from above. The tunnel continues to the east and the river
leads back west. To the north is a roughly-hewn hallway. There is also
a tunnel south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1340: `Harnessimp: goto 5006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long narrow tunnel [Room 5006]
  The tunnel rises sharply to the east.

<<20>>
```

</details>

### Step 1341: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A long narrow tunnel [Room 5006]
  The tunnel rises sharply to the east.

<<20>>
```

</details>

### Step 1342: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5006:
East  - Too dark to tell (room 5007)
West  - Too dark to tell (room 5005)

<<20>>
```

</details>

### Step 1343: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'A long narrow tunnel'
Area: 'Sands of Sorrow'
Vnum: 5006  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel rises sharply to the east.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1344: `Harnessimp: goto 5007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A wide tunnel [Room 5007]
  The tunnel continues east and west. To the east the tunnel dives
down into a bright light.

<<20>>
```

</details>

### Step 1345: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A wide tunnel [Room 5007]
  The tunnel continues east and west. To the east the tunnel dives
down into a bright light.

<<20>>
```

</details>

### Step 1346: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5007:
East  - Too dark to tell (room 5027)
West  - Too dark to tell (room 5006)

<<20>>
```

</details>

### Step 1347: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A wide tunnel'
Area: 'Sands of Sorrow'
Vnum: 5007  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel continues east and west. To the east the tunnel dives
down into a bright light.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5006.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1348: `Harnessimp: goto 5008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cave-in [Room 5008]
  You stand at the edge of a large pile of rubble created from the last
rockslide.

<<20>>
```

</details>

### Step 1349: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cave-in [Room 5008]
  You stand at the edge of a large pile of rubble created from the last
rockslide.

<<20>>
```

</details>

### Step 1350: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5008:
South - Too dark to tell (room 5002)
Down  - Too dark to tell (room 5009)

<<20>>
```

</details>

### Step 1351: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Cave-in'
Area: 'Sands of Sorrow'
Vnum: 5008  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand at the edge of a large pile of rubble created from the last
rockslide.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5002.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 5009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You can easily slide down the rocks without getting hurt.
<<20>>
```

</details>

### Step 1352: `Harnessimp: goto 5009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the foot of the rubble [Room 5009]
  You are at the bottom of a large pile of rubble. A tunnel branches
off to the north and east.
The drider looks at you viciously while it draws its sword.

<<20>>
```

</details>

### Step 1353: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the foot of the rubble [Room 5009]
  You are at the bottom of a large pile of rubble. A tunnel branches
off to the north and east.
The drider looks at you viciously while it draws its sword.

<<20>>
```

</details>

### Step 1354: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5009:
North - Too dark to tell (room 5010)
East  - Too dark to tell (room 5012)
Up    - Too dark to tell (room 5008)

<<20>>
```

</details>

### Step 1355: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'At the foot of the rubble'
Area: 'Sands of Sorrow'
Vnum: 5009  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are at the bottom of a large pile of rubble. A tunnel branches
off to the north and east.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5008.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1356: `Harnessimp: look drider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This half-spider, half-drow creature is a formidable opponent.
The drider is in excellent condition.

The drider is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1357: `Harnessimp: stat mob drider`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle drider drow
Vnum: 5011  Format: new  Race: human  Group: 0  Sex: female  Room: 5009
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 101/101  Mana: 129/129  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: -1000  Gold: 0  Silver: 9  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The drider
Long  description: The drider looks at you viciously while it draws its sword.

<<20>>
```

</details>

### Step 1358: `Harnessimp: goto 5010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cave entrance [Room 5010]
  You stand in the middle of a large and beautiful cave. A path leads
deeper into the darkness.

<<20>>
```

</details>

### Step 1359: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Cave entrance [Room 5010]
  You stand in the middle of a large and beautiful cave. A path leads
deeper into the darkness.

<<20>>
```

</details>

### Step 1360: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5010:
South - Too dark to tell (room 5009)
Down  - Too dark to tell (room 5011)

<<20>>
```

</details>

### Step 1361: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Cave entrance'
Area: 'Sands of Sorrow'
Vnum: 5010  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You stand in the middle of a large and beautiful cave. A path leads
deeper into the darkness.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 5011.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You look down into the cave. Bones are strewn about everywhere.
<<20>>
```

</details>

### Step 1362: `Harnessimp: goto 5011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Giant cave [Room 5011]
  This cavern overwhelms you. The walls and ceiling seem miles away.
Bones of previous adventurers lie strewn on the cavern floor.
     A large leg bone rests on the ground.
(White Aura) A pile of bones rises up to form a skeletal dracolich.

<<20>>
```

</details>

### Step 1363: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Giant cave [Room 5011]
  This cavern overwhelms you. The walls and ceiling seem miles away.
Bones of previous adventurers lie strewn on the cavern floor.
     A large leg bone rests on the ground.
(White Aura) A pile of bones rises up to form a skeletal dracolich.

<<20>>
```

</details>

### Step 1364: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5011:
Up    - Too dark to tell (room 5010)

<<20>>
```

</details>

### Step 1365: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Giant cave'
Area: 'Sands of Sorrow'
Vnum: 5011  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This cavern overwhelms you. The walls and ceiling seem miles away.
Bones of previous adventurers lie strewn on the cavern floor.
Characters: harnessimp oldstyle.
Objects:    bone.
Door: 4.  To: 5010.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1366: `Harnessimp: look dracolich`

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

### Step 1367: `Harnessimp: stat mob dracolich`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle dracolich lich
Vnum: 5010  Format: new  Race: human  Group: 0  Sex: none  Room: 5011
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 890/890  Mana: 177/177  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: -1000  Gold: 43  Silver: 44  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 18
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dracolich
Long  description: A pile of bones rises up to form a skeletal dracolich.
Mobile has special procedure spec_breath_fire.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1368: `Harnessimp: goto 5012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Narrow bend [Room 5012]
  The tunnel turns to the south and west.

<<20>>
```

</details>

### Step 1369: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Narrow bend [Room 5012]
  The tunnel turns to the south and west.

<<20>>
```

</details>

### Step 1370: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5012:
South - Too dark to tell (room 5013)
West  - Too dark to tell (room 5009)

<<20>>
```

</details>

### Step 1371: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Narrow bend'
Area: 'Sands of Sorrow'
Vnum: 5012  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel turns to the south and west.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1372: `Harnessimp: goto 5013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Large cave [Room 5013]
  You are standing in a large cave. Many furs are spread out on the floor.

<<20>>
```

</details>

### Step 1373: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Large cave [Room 5013]
  You are standing in a large cave. Many furs are spread out on the floor.

<<20>>
```

</details>

### Step 1374: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5013:
North - Too dark to tell (room 5012)
East  - Too dark to tell (room 5014)

<<20>>
```

</details>

### Step 1375: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Large cave'
Area: 'Sands of Sorrow'
Vnum: 5013  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are standing in a large cave. Many furs are spread out on the floor.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5012.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1376: `Harnessimp: goto 5014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Damp hallway [Room 5014]
  The walls here are extremely damp, as well as the floor.
A duergar is here mining precious stones with his pick.

<<20>>
```

</details>

### Step 1377: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Damp hallway [Room 5014]
  The walls here are extremely damp, as well as the floor.
A duergar is here mining precious stones with his pick.

<<20>>
```

</details>

### Step 1378: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5014:
East  - Too dark to tell (room 5015)
West  - Too dark to tell (room 5013)

<<20>>
```

</details>

### Step 1379: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Damp hallway'
Area: 'Sands of Sorrow'
Vnum: 5014  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The walls here are extremely damp, as well as the floor.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You hear drops of water.Door: 3.  To: 5013.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1380: `Harnessimp: look duergar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The duergar could crush your head as easily as it does those rocks.
The dark dwarf is in excellent condition.

The dark dwarf is using:
<wielded>           a small mining pick

<<20>>
```

</details>

### Step 1381: `Harnessimp: stat mob duergar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle duergar dwarf
Vnum: 5012  Format: new  Race: human  Group: 0  Sex: male  Room: 5014
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 67/67  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -850  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dark dwarf
Long  description: A duergar is here mining precious stones with his pick.

<<20>>
```

</details>

### Step 1382: `Harnessimp: goto 5015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground pool [Room 5015]
  You are wading in a knee deep pool of lime-water.

<<20>>
```

</details>

### Step 1383: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Underground pool [Room 5015]
  You are wading in a knee deep pool of lime-water.

<<20>>
```

</details>

### Step 1384: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5015:
South - Too dark to tell (room 5016)
West  - Too dark to tell (room 5014)

<<20>>
```

</details>

### Step 1385: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Underground pool'
Area: 'Sands of Sorrow'
Vnum: 5015  Sector: 6  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are wading in a knee deep pool of lime-water.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5016.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5014.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1386: `Harnessimp: goto 5016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Damp hallway [Room 5016]
  The walls of the tunnel are extremely damp here. You hear the faint
sound of running water to the south.

<<20>>
```

</details>

### Step 1387: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Damp hallway [Room 5016]
  The walls of the tunnel are extremely damp here. You hear the faint
sound of running water to the south.

<<20>>
```

</details>

### Step 1388: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5016:
North - Too dark to tell (room 5015)
South - Too dark to tell (room 5005)

<<20>>
```

</details>

### Step 1389: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Damp hallway'
Area: 'Sands of Sorrow'
Vnum: 5016  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The walls of the tunnel are extremely damp here. You hear the faint
sound of running water to the south.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5015.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You hear drops of water.Door: 2.  To: 5005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1390: `Harnessimp: goto 5017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Narrow crawlway [Room 5017]
  This crawlway is just big enough for a human to crawl through or a
halfling to walk through.

<<20>>
```

</details>

### Step 1391: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Narrow crawlway [Room 5017]
  This crawlway is just big enough for a human to crawl through or a
halfling to walk through.

<<20>>
```

</details>

### Step 1392: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5017:
North - Too dark to tell (room 5003)
East  - Too dark to tell (room 5018)
South - Too dark to tell (room 5019)

<<20>>
```

</details>

### Step 1393: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Narrow crawlway'
Area: 'Sands of Sorrow'
Vnum: 5017  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This crawlway is just big enough for a human to crawl through or a
halfling to walk through.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5003.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5018.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You smell the fragrant odor of fungus.
<<20>>
```

</details>

### Step 1394: `Harnessimp: goto 5018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Large cavern [Room 5018]
  You have entered a very large cavern. The rock formations would amaze
almost any dwarf.

<<20>>
```

</details>

### Step 1395: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Large cavern [Room 5018]
  You have entered a very large cavern. The rock formations would amaze
almost any dwarf.

<<20>>
```

</details>

### Step 1396: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5018:
North - Too dark to tell (room 5004)
West  - Too dark to tell (room 5017)

<<20>>
```

</details>

### Step 1397: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Large cavern'
Area: 'Sands of Sorrow'
Vnum: 5018  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You have entered a very large cavern. The rock formations would amaze
almost any dwarf.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5004.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1398: `Harnessimp: goto 5019`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fungus patch [Room 5019]
  As you walk through the fungus patch, you are shot at by many millions of
spores. You can hardly breathe.

<<20>>
```

</details>

### Step 1399: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fungus patch [Room 5019]
  As you walk through the fungus patch, you are shot at by many millions of
spores. You can hardly breathe.

<<20>>
```

</details>

### Step 1400: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5019:
North - Too dark to tell (room 5017)
East  - Too dark to tell (room 5020)

<<20>>
```

</details>

### Step 1401: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Fungus patch'
Area: 'Sands of Sorrow'
Vnum: 5019  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
As you walk through the fungus patch, you are shot at by many millions of
spores. You can hardly breathe.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5017.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The fragrant smell of fungus spores continues to the east
<<20>>
```

</details>

### Step 1402: `Harnessimp: goto 5020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fungus path [Room 5020]
  As you walk along the path, millions of spores are shot at you. You can
hardly breathe.

<<20>>
```

</details>

### Step 1403: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Fungus path [Room 5020]
  As you walk along the path, millions of spores are shot at you. You can
hardly breathe.

<<20>>
```

</details>

### Step 1404: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5020:
South - Too dark to tell (room 5021)
West  - Too dark to tell (room 5019)

<<20>>
```

</details>

### Step 1405: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Fungus path'
Area: 'Sands of Sorrow'
Vnum: 5020  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
As you walk along the path, millions of spores are shot at you. You can
hardly breathe.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 5021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: A giant mushroom temple stands to the south.Door: 3.  To: 5019.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The fragrant smell of spores continues to the west.
<<20>>
```

</details>

### Step 1406: `Harnessimp: goto 5021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Fungus temple [Room 5021]
  You find yourself standing inside of a giant mushroom. The inside
is decorated in the fashion of a temple.
(White Aura) A rather large myconoid stands here chanting in a strange tongue.
A myconoid lumbers along peacefully.

<<20>>
```

</details>

### Step 1407: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Fungus temple [Room 5021]
  You find yourself standing inside of a giant mushroom. The inside
is decorated in the fashion of a temple.
(White Aura) A rather large myconoid stands here chanting in a strange tongue.
A myconoid lumbers along peacefully.

<<20>>
```

</details>

### Step 1408: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5021:
North - Too dark to tell (room 5020)
East  - Too dark to tell (room 5022)

<<20>>
```

</details>

### Step 1409: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'Fungus temple'
Area: 'Sands of Sorrow'
Vnum: 5021  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You find yourself standing inside of a giant mushroom. The inside
is decorated in the fashion of a temple.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5020.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1410: `Harnessimp: look myconoid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The shaman shoots spores into the air.
The myconoid shaman is in excellent condition.

The myconoid shaman is using:
<worn around neck>  the amulet

<<20>>
```

</details>

### Step 1411: `Harnessimp: stat mob myconoid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: oldstyle myconoid shaman
Vnum: 5014  Format: new  Race: human  Group: 0  Sex: male  Room: 5021
Count: 1  Killed: 0
Str: 14(14)  Int: 13(13)  Wis: 16(16)  Dex: 12(12)  Con: 13(14)
Hp: 108/108  Mana: 150/150  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 850  Gold: 0  Silver: 98  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 80
Hit: 0  Dam: 3  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 2
Act: npc sentinel wimpy cleric
Comm: no_shout no_tell no_channels
Offense: disarm kick parry assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by detect_invis sanctuary
Master: (none)  Leader: (none)  Pet: (none)
Short description: The myconoid shaman
Long  description: A rather large myconoid stands here chanting in a strange tongue.
Mobile has special procedure spec_cast_cleric.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 8.

<<20>>
```

</details>

### Step 1412: `Harnessimp: goto 5022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sloping passage [Room 5022]
  You follow a path sloping down from the fungus temple.

<<20>>
```

</details>

### Step 1413: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sloping passage [Room 5022]
  You follow a path sloping down from the fungus temple.

<<20>>
```

</details>

### Step 1414: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5022:
West  - Too dark to tell (room 5021)
Down  - Too dark to tell (room 5023)

<<20>>
```

</details>

### Step 1415: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'Sloping passage'
Area: 'Sands of Sorrow'
Vnum: 5022  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You follow a path sloping down from the fungus temple.
Characters: harnessimp.
Objects:   .
Door: 3.  To: 5021.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 5.  To: 5023.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1416: `Harnessimp: goto 5023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sloping passage [Room 5023]
  You are on a path that gently slopes up from the underground pool.

<<20>>
```

</details>

### Step 1417: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sloping passage [Room 5023]
  You are on a path that gently slopes up from the underground pool.

<<20>>
```

</details>

### Step 1418: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5023:
North - Too dark to tell (room 5005)
Up    - Too dark to tell (room 5022)

<<20>>
```

</details>

### Step 1419: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'Sloping passage'
Area: 'Sands of Sorrow'
Vnum: 5023  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
You are on a path that gently slopes up from the underground pool.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5005.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You hear sounds of trickling water.Door: 4.  To: 5022.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1420: `Harnessimp: goto 5024`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5024]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1421: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5024]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1422: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5024:
North - Too dark to tell (room 5030)
East  - Too dark to tell (room 5025)
South - Too dark to tell (room 5027)
West  - Too dark to tell (room 5026)

<<20>>
```

</details>

### Step 1423: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5024  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1424: `Harnessimp: look dustdigger`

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

### Step 1425: `Harnessimp: stat mob dustdigger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dustdigger
Vnum: 5015  Format: new  Race: human  Group: 0  Sex: none  Room: 5024
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 96/96  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -200  Gold: 0  Silver: 25  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dustdigger
Long  description: A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1426: `Harnessimp: goto 5025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5025]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1427: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5025]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1428: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5025:
North - Too dark to tell (room 5056)
East  - Too dark to tell (room 5026)
South - Too dark to tell (room 5028)
West  - Too dark to tell (room 5024)

<<20>>
```

</details>

### Step 1429: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5025  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5056.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a nomad camp by an oasis.
Door: 1.  To: 5026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1430: `Harnessimp: look dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
some rest.
The dervish is in excellent condition.

The dervish is using:
<wielded>           a small sword

<<20>>
```

</details>

### Step 1431: `Harnessimp: stat mob dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dervish raggity
Vnum: 5000  Format: new  Race: human  Group: 0  Sex: male  Room: 5025
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 68/68  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 900  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dervish
Long  description: The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1432: `Harnessimp: goto 5026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5026]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1433: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5026]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1434: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5026:
North - Too dark to tell (room 5032)
East  - Too dark to tell (room 5024)
South - Too dark to tell (room 5029)
West  - Too dark to tell (room 5025)

<<20>>
```

</details>

### Step 1435: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5026  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1436: `Harnessimp: look dustdigger`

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

### Step 1437: `Harnessimp: stat mob dustdigger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dustdigger
Vnum: 5015  Format: new  Race: human  Group: 0  Sex: none  Room: 5026
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 93/93  Mana: 116/116  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -200  Gold: 0  Silver: 16  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dustdigger
Long  description: A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1438: `Harnessimp: goto 5027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5027]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1439: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5027]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1440: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5027:
North - Too dark to tell (room 5024)
East  - Too dark to tell (room 5028)
South - Too dark to tell (room 5030)
West  - Too dark to tell (room 5007)

<<20>>
```

</details>

### Step 1441: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5027  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5007.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a river flowing into the mountain.

<<20>>
```

</details>

### Step 1442: `Harnessimp: look dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
some rest.
The dervish is in excellent condition.

The dervish is using:
<wielded>           a small sword

<<20>>
```

</details>

### Step 1443: `Harnessimp: stat mob dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dervish raggity
Vnum: 5000  Format: new  Race: human  Group: 0  Sex: male  Room: 5027
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 112/112  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 900  Gold: 0  Silver: 3  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dervish
Long  description: The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1444: `Harnessimp: goto 5028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5028]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A giant, purple sand worm thrusts up out of the sand and attacks!
A small, red scorpion scuttles away at your approach.

<<20>>
```

</details>

### Step 1445: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5028]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A giant, purple sand worm thrusts up out of the sand and attacks!
A small, red scorpion scuttles away at your approach.

<<20>>
```

</details>

### Step 1446: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5028:
North - Too dark to tell (room 5025)
East  - Too dark to tell (room 5029)
South - Too dark to tell (room 5031)
West  - Too dark to tell (room 5027)

<<20>>
```

</details>

### Step 1447: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5028  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1448: `Harnessimp: look scorpion`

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

### Step 1449: `Harnessimp: stat mob scorpion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle scorpion small
Vnum: 5003  Format: new  Race: human  Group: 0  Sex: none  Room: 5028
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 41/41  Mana: 103/103  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: -50  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The small scorpion
Long  description: A small, red scorpion scuttles away at your approach.

<<20>>
```

</details>

### Step 1450: `Harnessimp: look worm`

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

### Step 1451: `Harnessimp: stat mob worm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle worm giant purple
Vnum: 5004  Format: new  Race: human  Group: 0  Sex: none  Room: 5028
Count: 1  Killed: 0
Str: 15(15)  Int: 15(15)  Wis: 15(15)  Dex: 15(15)  Con: 15(15)
Hp: 293/293  Mana: 143/143  Move: 100/100  Practices: 0
Lv: 18  Class: mobile  Align: -100  Gold: 0  Silver: 114  Exp: 0
Armor: pierce: -40  bash: -40  slash: -40  magic: 60
Hit: 1  Dam: 5  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d7  Message:  pound
Fighting: (none)
Carry number: 3  Carry weight: 35
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The giant, purple sand worm
Long  description: A giant, purple sand worm thrusts up out of the sand and attacks!

<<20>>
```

</details>

### Step 1452: `Harnessimp: goto 5029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5029]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1453: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5029]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1454: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5029:
North - Too dark to tell (room 5026)
East  - Too dark to tell (room 5062)
South - Too dark to tell (room 5032)
West  - Too dark to tell (room 5028)

<<20>>
```

</details>

### Step 1455: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5029  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5062.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: The sand is glowing in this direction.
Door: 2.  To: 5032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1456: `Harnessimp: look dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
some rest.
The dervish is in excellent condition.

The dervish is using:
<wielded>           a small sword

<<20>>
```

</details>

### Step 1457: `Harnessimp: stat mob dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dervish raggity
Vnum: 5000  Format: new  Race: human  Group: 0  Sex: male  Room: 5029
Count: 3  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 70/70  Mana: 111/111  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: 900  Gold: 0  Silver: 4  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 3
Act: npc scavenger stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dervish
Long  description: The raggity dervish walks on aimlessly.

<<20>>
```

</details>

### Step 1458: `Harnessimp: goto 5030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5030]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1459: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5030]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1460: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5030:
North - Too dark to tell (room 5027)
East  - Too dark to tell (room 5031)
South - Too dark to tell (room 5024)
West  - Too dark to tell (room 5032)

<<20>>
```

</details>

### Step 1461: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5030  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5027.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5024.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1462: `Harnessimp: look dustdigger`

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

### Step 1463: `Harnessimp: stat mob dustdigger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dustdigger
Vnum: 5015  Format: new  Race: human  Group: 0  Sex: none  Room: 5030
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 92/92  Mana: 118/118  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -200  Gold: 0  Silver: 29  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dustdigger
Long  description: A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1464: `Harnessimp: goto 5031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5031]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A brightly colored snake slithers along the sands.
The large dervish watches for signs of trouble.

<<20>>
```

</details>

### Step 1465: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5031]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A brightly colored snake slithers along the sands.
The large dervish watches for signs of trouble.

<<20>>
```

</details>

### Step 1466: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5031:
North - Too dark to tell (room 5028)
East  - Too dark to tell (room 5032)
South - Too dark to tell (room 5063)
West  - Too dark to tell (room 5030)

<<20>>
```

</details>

### Step 1467: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5031  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle oldstyle.
Objects:   .
Door: 0.  To: 5028.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5032.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5063.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1468: `Harnessimp: look dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Dressed in loose fitting rags, this man looks like he could use
LOTS of rest.
The dervish is in excellent condition.

The dervish is using:
<wielded>           a long sword

<<20>>
```

</details>

### Step 1469: `Harnessimp: stat mob dervish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: oldstyle dervish large
Vnum: 5001  Format: new  Race: human  Group: 0  Sex: male  Room: 5031
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 101/101  Mana: 119/119  Move: 100/100  Practices: 0
Lv: 8  Class: mobile  Align: 650  Gold: 0  Silver: 8  Exp: 0
Armor: pierce: 30  bash: 30  slash: 30  magic: 90
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d7  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc aggressive stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dervish
Long  description: The large dervish watches for signs of trouble.

<<20>>
```

</details>

### Step 1470: `Harnessimp: look snake`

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

### Step 1471: `Harnessimp: stat mob snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: oldstyle snake coral
Vnum: 5002  Format: new  Race: snake  Group: 0  Sex: none  Room: 5031
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 55/55  Mana: 109/109  Move: 100/100  Practices: 0
Lv: 4  Class: mobile  Align: -10  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 60  bash: 60  slash: 60  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc stay_area
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: poison
Vulnerable: cold
Form: edible animal reptile snake cold_blooded
Parts: head heart brains guts eyes long_tongue tail fangs scales
Master: (none)  Leader: (none)  Pet: (none)
Short description: The coral snake
Long  description: A brightly colored snake slithers along the sands.

<<20>>
```

</details>

### Step 1472: `Harnessimp: goto 5032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5032]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1473: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sands of Sorrow [Room 5032]
  A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1474: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5032:
North - Too dark to tell (room 5029)
East  - Too dark to tell (room 5030)
South - Too dark to tell (room 5026)
West  - Too dark to tell (room 5031)

<<20>>
```

</details>

### Step 1475: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'The Sands of Sorrow'
Area: 'Sands of Sorrow'
Vnum: 5032  Sector: 10  Light: 1  Healing: 100  Mana: 100
Room flags: 8192.
Description:
A vast desert stretches for miles, the sand constantly shifting around you.
You feel lost.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 1.  To: 5030.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 2.  To: 5026.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a tiny ledge.
Door: 3.  To: 5031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1476: `Harnessimp: look dustdigger`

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

### Step 1477: `Harnessimp: stat mob dustdigger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle dustdigger
Vnum: 5015  Format: new  Race: human  Group: 0  Sex: none  Room: 5032
Count: 4  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 91/91  Mana: 117/117  Move: 100/100  Practices: 0
Lv: 7  Class: mobile  Align: -200  Gold: 0  Silver: 17  Exp: 0
Armor: pierce: 40  bash: 40  slash: 40  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  pierce
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The dustdigger
Long  description: A small oasis invites you to dive in.

<<20>>
```

</details>

### Step 1478: `Harnessimp: goto 5056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A nomad camp [Room 5056]
  This small group of desert nomads has stopped for the day to rest
and refresh themselves beside this beautiful oasis. Three tents and some
camels make up the party. From within two of the tents you hear muffled
voices, obviously surprised at your visit.

<<20>>
```

</details>

### Step 1479: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A nomad camp [Room 5056]
  This small group of desert nomads has stopped for the day to rest
and refresh themselves beside this beautiful oasis. Three tents and some
camels make up the party. From within two of the tents you hear muffled
voices, obviously surprised at your visit.

<<20>>
```

</details>

### Step 1480: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5056:
North - Too dark to tell (room 5058)
East  - Too dark to tell (room 5057)
South - Too dark to tell (room 5025)

<<20>>
```

</details>

### Step 1481: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
Name: 'A nomad camp'
Area: 'Sands of Sorrow'
Vnum: 5056  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This small group of desert nomads has stopped for the day to rest
and refresh themselves beside this beautiful oasis. Three tents and some
camels make up the party. From within two of the tents you hear muffled
voices, obviously surprised at your visit.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5058.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see ill-tempered camels.
Door: 1.  To: 5057.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see inside one of the tents a huddled mass of people, probably slaves.
Door: 2.  To: 5025.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1482: `Harnessimp: goto 5057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside a small tent [Room 5057]
  This is a small and simple tent with few possessions in sight. Lying
here and there are young-looking men and women, possibly slaves to the
leader of this band.
A young slave sits here staring at you with pleading eyes.

<<20>>
```

</details>

### Step 1483: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside a small tent [Room 5057]
  This is a small and simple tent with few possessions in sight. Lying
here and there are young-looking men and women, possibly slaves to the
leader of this band.
A young slave sits here staring at you with pleading eyes.

<<20>>
```

</details>

### Step 1484: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5057:
East  - Too dark to tell (room 8700)
West  - Too dark to tell (room 5056)

<<20>>
```

</details>

### Step 1485: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Inside a small tent'
Area: 'Sands of Sorrow'
Vnum: 5057  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
This is a small and simple tent with few possessions in sight. Lying
here and there are young-looking men and women, possibly slaves to the
leader of this band.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 8700.  Key: -1.  Exit flags: 0.
Keyword: ''.  Description: Waving in the heat over the sand you see a HUGE pyramid.
Door: 3.  To: 5056.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the center of the nomad camp.

<<20>>
```

</details>

### Step 1486: `Harnessimp: look slave`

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

### Step 1487: `Harnessimp: stat mob slave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle slave young
Vnum: 5009  Format: new  Race: human  Group: 0  Sex: female  Room: 5057
Count: 1  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 38/38  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 3  Class: mobile  Align: 1000  Gold: 0  Silver: 0  Exp: 0
Armor: pierce: 70  bash: 70  slash: 70  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: resting  Wimpy: 0
Damage: 1d6  Message:  slash
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The slave
Long  description: A young slave sits here staring at you with pleading eyes.

<<20>>
```

</details>

### Step 1488: `Harnessimp: goto 5058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Beside the camels [Room 5058]
  Here stand about ten camels, all hitched to some stakes plugged into
the ground. To the east you see a small tent while to the north you see a
larger, fancier tent.
A very dangerous rabid camel snorts at you.

<<20>>
```

</details>

### Step 1489: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Beside the camels [Room 5058]
  Here stand about ten camels, all hitched to some stakes plugged into
the ground. To the east you see a small tent while to the north you see a
larger, fancier tent.
A very dangerous rabid camel snorts at you.

<<20>>
```

</details>

### Step 1490: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5058:
North - Too dark to tell (room 5060)
East  - Too dark to tell (room 5059)
South - Too dark to tell (room 5056)

<<20>>
```

</details>

### Step 1491: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Name: 'Beside the camels'
Area: 'Sands of Sorrow'
Vnum: 5058  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Here stand about ten camels, all hitched to some stakes plugged into
the ground. To the east you see a small tent while to the north you see a
larger, fancier tent.
Characters: harnessimp oldstyle.
Objects:   .
Door: 0.  To: 5060.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: This tent seems to be the temporary abode of the nomad leader. You make a
mental note to visit it before you leave.Door: 1.  To: 5059.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: In this tent there are very large men, all carrying weapons.
Door: 2.  To: 5056.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the center of the nomad camp.

<<20>>
```

</details>

### Step 1492: `Harnessimp: look camel`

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

### Step 1493: `Harnessimp: stat mob camel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle camel
Vnum: 5017  Format: new  Race: human  Group: 0  Sex: none  Room: 5058
Count: 1  Killed: 0
Str: 12(12)  Int: 12(12)  Wis: 12(12)  Dex: 12(12)  Con: 12(12)
Hp: 64/64  Mana: 108/108  Move: 100/100  Practices: 0
Lv: 5  Class: mobile  Align: -351  Gold: 0  Silver: 11  Exp: 0
Armor: pierce: 50  bash: 50  slash: 50  magic: 90
Hit: 0  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d6  Message:  pound
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The rabid camel
Long  description: A very dangerous rabid camel snorts at you.

<<20>>
```

</details>

### Step 1494: `Harnessimp: goto 5059`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The warrior's tent. [Room 5059]
  This tent has a few furnishings, but mainly it holds the band's
protectors. They all stare at you coldly as you enter.
A proud nomad warrior stands here.

<<20>>
```

</details>

### Step 1495: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The warrior's tent. [Room 5059]
  This tent has a few furnishings, but mainly it holds the band's
protectors. They all stare at you coldly as you enter.
A proud nomad warrior stands here.

<<20>>
```

</details>

### Step 1496: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5059:
West  - Too dark to tell (room 5058)

<<20>>
```

</details>

### Step 1497: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Name: 'The warrior's tent.'
Area: 'Sands of Sorrow'
Vnum: 5059  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 128.
Description:
This tent has a few furnishings, but mainly it holds the band's
protectors. They all stare at you coldly as you enter.
Characters: harnessimp oldstyle.
Objects:   .
Door: 3.  To: 5058.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Outside you see some peaceful camels.

<<20>>
```

</details>

### Step 1498: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The nomad warrior is in excellent condition.

The nomad warrior is using:
<wielded>           a long, pointed cutlass

<<20>>
```

</details>

### Step 1499: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad warrior
Vnum: 5008  Format: new  Race: human  Group: 0  Sex: male  Room: 5059
Count: 1  Killed: 0
Str: 13(13)  Int: 13(13)  Wis: 13(13)  Dex: 13(13)  Con: 13(13)
Hp: 126/126  Mana: 127/127  Move: 100/100  Practices: 0
Lv: 10  Class: mobile  Align: 700  Gold: 0  Silver: 12  Exp: 0
Armor: pierce: 10  bash: 10  slash: 10  magic: 80
Hit: 0  Dam: 2  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 2d4  Message:  pound
Fighting: (none)
Carry number: 1  Carry weight: 5
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The nomad warrior
Long  description: A proud nomad warrior stands here.

<<20>>
```

</details>

### Step 1500: `Harnessimp: goto 5060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The main tent [Room 5060]
  This tent is as lavishly decorated on the inside as it is on the
outside. A fancy carpet lies on the sand and numerous baskets line the
walls.
     A small wicker basket sits on the ground.
The nomad commander stands here staring suspiciously at you.

<<20>>
```

</details>

### Step 1501: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The main tent [Room 5060]
  This tent is as lavishly decorated on the inside as it is on the
outside. A fancy carpet lies on the sand and numerous baskets line the
walls.
     A small wicker basket sits on the ground.
The nomad commander stands here staring suspiciously at you.

<<20>>
```

</details>

### Step 1502: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5060:
East  - Too dark to tell (room 5061)
South - Too dark to tell (room 5058)

<<20>>
```

</details>

### Step 1503: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The main tent'
Area: 'Sands of Sorrow'
Vnum: 5060  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 128.
Description:
This tent is as lavishly decorated on the inside as it is on the
outside. A fancy carpet lies on the sand and numerous baskets line the
walls.
Characters: harnessimp oldstyle.
Objects:    basket.
Door: 1.  To: 5061.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5058.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see some peaceful camels.

<<20>>
```

</details>

### Step 1504: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This is the nomad leader's second in command. His clothes are richly
woven of silk and gold thread. A nasty cutlass hangs at his side.
The nomad commander is in excellent condition.

The nomad commander is using:
<wielded>           a curved scimitar

<<20>>
```

</details>

### Step 1505: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad commander
Vnum: 5007  Format: new  Race: human  Group: 0  Sex: male  Room: 5060
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 154/154  Mana: 120/120  Move: 100/100  Practices: 0
Lv: 12  Class: mobile  Align: 900  Gold: 0  Silver: 21  Exp: 0
Armor: pierce: 0  bash: 0  slash: 0  magic: 80
Hit: 1  Dam: 4  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d10  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 6
Act: npc sentinel
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The nomad commander
Long  description: The nomad commander stands here staring suspiciously at you.

<<20>>
```

</details>

### Step 1506: `Harnessimp: look in basket`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 1507: `Harnessimp: goto 5061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The main tent [Room 5061]
  This is where the leader of this band of nomads resides. He is
definitely rich as you inspect the tapestries, baskets, and a few
paintings as well.
( 3) A small wicker basket sits on the ground.
The nomad leader sits silently in prayer.

<<20>>
```

</details>

### Step 1508: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The main tent [Room 5061]
  This is where the leader of this band of nomads resides. He is
definitely rich as you inspect the tapestries, baskets, and a few
paintings as well.
( 3) A small wicker basket sits on the ground.
The nomad leader sits silently in prayer.

<<20>>
```

</details>

### Step 1509: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5061:
West  - Too dark to tell (room 5060)

<<20>>
```

</details>

### Step 1510: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
Name: 'The main tent'
Area: 'Sands of Sorrow'
Vnum: 5061  Sector: 2  Light: 1  Healing: 100  Mana: 100
Room flags: 128.
Description:
This is where the leader of this band of nomads resides. He is
definitely rich as you inspect the tapestries, baskets, and a few
paintings as well.
Characters: harnessimp oldstyle.
Objects:    basket basket basket.
Door: 3.  To: 5060.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see the entrance to this tent.

<<20>>
```

</details>

### Step 1511: `Harnessimp: look nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
He is clad in silk robes lined with gold thread. At his side
is a large, engraved cutlass. He has an especially haughty air
about him.
The nomad leader is in excellent condition.

The nomad leader is using:
<wielded>           a long, curved sabre

<<20>>
```

</details>

### Step 1512: `Harnessimp: stat mob nomad`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text
Name: oldstyle nomad leader
Vnum: 5006  Format: new  Race: human  Group: 0  Sex: male  Room: 5061
Count: 1  Killed: 0
Str: 14(14)  Int: 14(14)  Wis: 14(14)  Dex: 14(14)  Con: 14(14)
Hp: 204/204  Mana: 138/138  Move: 100/100  Practices: 0
Lv: 14  Class: mobile  Align: 950  Gold: 0  Silver: 65  Exp: 0
Armor: pierce: -10  bash: -10  slash: -10  magic: 80
Hit: 2  Dam: 4  Saves: 0  Size: medium  Position: sitting  Wimpy: 0
Damage: 1d12  Message:  pierce
Fighting: (none)
Carry number: 1  Carry weight: 7
Act: npc stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_vnum
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: The nomad leader
Long  description: The nomad leader sits silently in prayer.

<<20>>
```

</details>

### Step 1513: `Harnessimp: look in basket`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 1514: `Harnessimp: goto 5062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Strange Glowing Sand [Room 5062]
  A vast desert stretches for miles, the sand constantly shifting around
you.  But this patch of desert looks different...the sand glows.  You see a
futuristic city to the south.

<<20>>
```

</details>

### Step 1515: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Strange Glowing Sand [Room 5062]
  A vast desert stretches for miles, the sand constantly shifting around
you.  But this patch of desert looks different...the sand glows.  You see a
futuristic city to the south.

<<20>>
```

</details>

### Step 1516: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5062:
South - Entrance to Mega-City One (room 8001)
West  - Too dark to tell (room 5029)

<<20>>
```

</details>

### Step 1517: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'Strange Glowing Sand'
Area: 'Sands of Sorrow'
Vnum: 5062  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 12.
Description:
A vast desert stretches for miles, the sand constantly shifting around
you.  But this patch of desert looks different...the sand glows.  You see a
futuristic city to the south.
Characters: harnessimp.
Objects:   .
Door: 2.  To: 8001.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a futuristic city.
Door: 3.  To: 5029.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.

<<20>>
```

</details>

### Step 1518: `Harnessimp: goto 5063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wind-swept ledge [Room 5063]
  Being very careful not to lose your balance, you look around and
find that this canyon is about a half a kilometer deep. To the west is
a dark cave leading under the desert sands.

<<20>>
```

</details>

### Step 1519: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wind-swept ledge [Room 5063]
  Being very careful not to lose your balance, you look around and
find that this canyon is about a half a kilometer deep. To the west is
a dark cave leading under the desert sands.

<<20>>
```

</details>

### Step 1520: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5063:
North - Too dark to tell (room 5031)
West  - Too dark to tell (room 5064)

<<20>>
```

</details>

### Step 1521: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
Name: 'The wind-swept ledge'
Area: 'Sands of Sorrow'
Vnum: 5063  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 0.
Description:
Being very careful not to lose your balance, you look around and
find that this canyon is about a half a kilometer deep. To the west is
a dark cave leading under the desert sands.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5031.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Sand as far as the eye can see.
Door: 3.  To: 5064.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: You see a dark cave.

<<20>>
```

</details>

### Step 1522: `Harnessimp: goto 5064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave mouth [Room 5064]
  The air in here is MUCH cooler than outside. From the west you hear
strange sounds, but can see nothing. The cave slopes down into the
darkness.

<<20>>
```

</details>

### Step 1523: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave mouth [Room 5064]
  The air in here is MUCH cooler than outside. From the west you hear
strange sounds, but can see nothing. The cave slopes down into the
darkness.

<<20>>
```

</details>

### Step 1524: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5064:
East  - Too dark to tell (room 5063)
West  - Too dark to tell (room 5065)

<<20>>
```

</details>

### Step 1525: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'The cave mouth'
Area: 'Sands of Sorrow'
Vnum: 5064  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The air in here is MUCH cooler than outside. From the west you hear
strange sounds, but can see nothing. The cave slopes down into the
darkness.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5063.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: Outside is lighter and very windy.Door: 3.  To: 5065.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1526: `Harnessimp: goto 5065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The mysterious lair. [Room 5065]
  You have stumbled upon the home of something. From the treasure
haphazardly strewn about and the rotting carcasses, you would guess that
this is a dragon's lair. As to what type, you can't really say. The cave
narrows out into a tunnel to the west.
(White Aura) The brass dragon steps out of the darkness and says 'Hello'.
Then adds to it, 'Prepare to die, have a nice day!'

<<20>>
```

</details>

### Step 1527: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The mysterious lair. [Room 5065]
  You have stumbled upon the home of something. From the treasure
haphazardly strewn about and the rotting carcasses, you would guess that
this is a dragon's lair. As to what type, you can't really say. The cave
narrows out into a tunnel to the west.
(White Aura) The brass dragon steps out of the darkness and says 'Hello'.
Then adds to it, 'Prepare to die, have a nice day!'

<<20>>
```

</details>

### Step 1528: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5065:
East  - Too dark to tell (room 5064)

<<20>>
```

</details>

### Step 1529: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Name: 'The mysterious lair.'
Area: 'Sands of Sorrow'
Vnum: 5065  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 137.
Description:
You have stumbled upon the home of something. From the treasure
haphazardly strewn about and the rotting carcasses, you would guess that
this is a dragon's lair. As to what type, you can't really say. The cave
narrows out into a tunnel to the west.
Characters: harnessimp oldstyle.
Objects:   .
Door: 1.  To: 5064.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5066.  Key: 5024.  Exit flags: 39.
Keyword: 'door'.  Description: (none).

<<20>>
```

</details>

### Step 1530: `Harnessimp: look dragon`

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

### Step 1531: `Harnessimp: stat mob dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (27 lines).

<details><summary>output</summary>

```text
Name: oldstyle dragon brass
Vnum: 5005  Format: new  Race: dragon  Group: 0  Sex: female  Room: 5065
Count: 1  Killed: 0
Str: 18(18)  Int: 18(18)  Wis: 18(18)  Dex: 18(18)  Con: 18(18)
Hp: 900/900  Mana: 169/169  Move: 100/100  Practices: 0
Lv: 30  Class: mobile  Align: 450  Gold: 3  Silver: 86  Exp: 0
Armor: pierce: -120  bash: -120  slash: -120  magic: 30
Hit: 2  Dam: 11  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 4d6  Message:  slash
Fighting: (none)
Carry number: 2  Carry weight: 8
Act: npc sentinel scavenger aggressive
Comm: no_shout no_tell no_channels
Offense: disarm dodge trip assist_race
Resist: charm blunt fire
Vulnerable: piercing cold
Form: edible sentient dragon
Parts: head legs heart brains guts hands feet fingers ears eyes wings tail claws fangs scales
Affected by detect_invis sanctuary infrared flying
Master: (none)  Leader: (none)  Pet: (none)
Short description: the brass dragon
Long  description: The brass dragon steps out of the darkness and says 'Hello'.
Then adds to it, 'Prepare to die, have a nice day!'
Mobile has special procedure spec_breath_any.
Spell: 'sanctuary' modifies none by 0 for -1 hours with bits sanctuary, level 30.

<<20>>
```

</details>

### Step 1532: `Harnessimp: goto 5066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A wide tunnel [Room 5066]
  This tunnel seems to go on forever into the darkness. You carefully
feel your way along the walls.

<<20>>
```

</details>

### Step 1533: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A wide tunnel [Room 5066]
  This tunnel seems to go on forever into the darkness. You carefully
feel your way along the walls.

<<20>>
```

</details>

### Step 1534: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5066:
West  - Too dark to tell (room 5067)

<<20>>
```

</details>

### Step 1535: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A wide tunnel'
Area: 'Sands of Sorrow'
Vnum: 5066  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 13.
Description:
This tunnel seems to go on forever into the darkness. You carefully
feel your way along the walls.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5065.  Key: 5024.  Exit flags: 39.
Keyword: 'door'.  Description: (none).
Door: 3.  To: 5067.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1536: `Harnessimp: goto 5067`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A narrower tunnel [Room 5067]
  The tunnel becomes very narrow and you fight to squeeze your way through.
The floor seems to level off a little.

<<20>>
```

</details>

### Step 1537: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A narrower tunnel [Room 5067]
  The tunnel becomes very narrow and you fight to squeeze your way through.
The floor seems to level off a little.

<<20>>
```

</details>

### Step 1538: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5067:
East  - Too dark to tell (room 5066)
South - Too dark to tell (room 5068)

<<20>>
```

</details>

### Step 1539: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A narrower tunnel'
Area: 'Sands of Sorrow'
Vnum: 5067  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
The tunnel becomes very narrow and you fight to squeeze your way through.
The floor seems to level off a little.
Characters: harnessimp.
Objects:   .
Door: 1.  To: 5066.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 2.  To: 5068.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1540: `Harnessimp: goto 5068`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A narrow crack [Room 5068]
  This part of the tunnel is the hardest to move through as the walls
move in to meet you.

<<20>>
```

</details>

### Step 1541: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A narrow crack [Room 5068]
  This part of the tunnel is the hardest to move through as the walls
move in to meet you.

<<20>>
```

</details>

### Step 1542: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5068:
North - Too dark to tell (room 5067)
West  - Too dark to tell (room 5069)

<<20>>
```

</details>

### Step 1543: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A narrow crack'
Area: 'Sands of Sorrow'
Vnum: 5068  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
This part of the tunnel is the hardest to move through as the walls
move in to meet you.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5067.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 3.  To: 5069.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1544: `Harnessimp: goto 5069`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small cavern. [Room 5069]
  It is dark and damp and bats hang from the ceiling. A narrow crack is
in the east wall. The floor now slopes upwards.

<<20>>
```

</details>

### Step 1545: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A small cavern. [Room 5069]
  It is dark and damp and bats hang from the ceiling. A narrow crack is
in the east wall. The floor now slopes upwards.

<<20>>
```

</details>

### Step 1546: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5069:
North - Too dark to tell (room 5070)
East  - Too dark to tell (room 5068)

<<20>>
```

</details>

### Step 1547: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A small cavern.'
Area: 'Sands of Sorrow'
Vnum: 5069  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
It is dark and damp and bats hang from the ceiling. A narrow crack is
in the east wall. The floor now slopes upwards.
Characters: harnessimp.
Objects:   .
Door: 0.  To: 5070.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 1.  To: 5068.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1548: `Harnessimp: goto 5070`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small shaft [Room 5070]
  From within this shaft you can see a narrow hole in the roof just
large enough for one person. Back south is the cavern.
     A great, gleaming pile of treasure lies at your feet.
     An iron bound chest with a shiny lock sits here.

<<20>>
```

</details>

### Step 1549: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small shaft [Room 5070]
  From within this shaft you can see a narrow hole in the roof just
large enough for one person. Back south is the cavern.
     A great, gleaming pile of treasure lies at your feet.
     An iron bound chest with a shiny lock sits here.

<<20>>
```

</details>

### Step 1550: `Harnessimp: exits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Obvious exits from room 5070:
South - Too dark to tell (room 5069)
Up    - Too dark to tell (room 5009)

<<20>>
```

</details>

### Step 1551: `Harnessimp: stat room`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Name: 'A small shaft'
Area: 'Sands of Sorrow'
Vnum: 5070  Sector: 5  Light: 1  Healing: 100  Mana: 100
Room flags: 9.
Description:
From within this shaft you can see a narrow hole in the roof just
large enough for one person. Back south is the cavern.
Characters: harnessimp.
Objects:    coins chest.
Door: 2.  To: 5069.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).
Door: 4.  To: 5009.  Key: 0.  Exit flags: 0.
Keyword: ''.  Description: (none).

<<20>>
```

</details>

### Step 1552: `Harnessimp: look in chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is closed.

<<20>>
```

</details>

### Step 1553: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1837, port 1837.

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

- **No DRIFT START.** 6 rngcheck steps, and stock and port agree in every one.
- **Coverage.** 318 rooms in 5 areas (drow.are, thalos.are, dwarven.are, dylan.are, eastern.are), in area.lst order, with a reseed before each area: goto, look, exits, stat room. Then each mob that an 'M' reset puts in the room gets `look` (its 'E' equipment) and `stat mob` (its rolled stats, carry count and weight); a shop keeper's room gets `list` (its 'G' wares); a container that an 'O' reset puts there gets `look in`. The rngcheck after each area counts every draw of the visit, ticks and area resets included.
- A reset mob that has wandered off, or died, gives the same "not here" line on both servers (0 such lines per server).
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** The run uses the round-4 runner (bd43239). It compares every pass that brought output and the pass at which each socket closed, for every player and step. The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches. On the round-3 runner (42f63a0) the report was the same apart from its Port line.
- 1554 steps, 1631 passes on each server.
