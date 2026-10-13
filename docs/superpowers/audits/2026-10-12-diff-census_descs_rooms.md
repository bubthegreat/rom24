# Differential run: `census_descs_rooms`

| | |
|---|---|
| Scenario | `census_descs_rooms` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 516dd9e |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1778, 1855 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 301 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: remove banner | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: remove vest | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: remove sword | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: remove shield | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: rngseed 9000 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: goto 1206 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: look crater | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: goto 1207 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: look rose-brambled | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: look rosewood | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: look stark | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: look print | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: look yeats | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: look chandler | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: look barrie | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: look tennyson | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: look battered | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: look dusty | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: goto 1209 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: look tools | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: look clutter | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: goto 1210 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: look bookshelf | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: goto 1211 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: goto 1212 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: look sky | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: look floor | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: goto 1218 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: goto 1220 | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: look clouds | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 40 / 40 | same |
| 55 | Harnessimp: rngseed 9003 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: goto 3003 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: goto 3007 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: goto 3009 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: look danish | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: goto 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: goto 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: goto 3020 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: goto 3026 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: look guild | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: goto 3028 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: look furniture | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: goto 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: goto 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: look scrolls | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: look books | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: look jars | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: goto 3034 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: look oil | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: goto 3035 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: look pot | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: look table | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: look fireplace | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: goto 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: goto 3041 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: goto 3042 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: goto 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: goto 3047 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: goto 3051 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: look opening | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: goto 3052 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: goto 3053 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: goto 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: goto 3104 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: goto 3111 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: look building | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: goto 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: look chain | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: goto 3124 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: look elm | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: look grate | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: goto 3138 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: goto 3142 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: look arms | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: goto 3143 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: goto 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: goto 3160 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: look bookcase | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: goto 3161 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: look chest | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: goto 3170 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: look puddle | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: goto 3200 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: goto 3253 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: look opening | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: goto 3334 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: look tapestries | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: goto 3352 | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: look table | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: goto 3357 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: goto 3358 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 781 / 781 | same |
| 208 | Harnessimp: rngseed 9004 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: goto 315 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: goto 324 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: look pine | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: look mountains | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: goto 326 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: look pool | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: goto 331 | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: look fireplace | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: goto 335 | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: look markers | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: goto 336 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: look rock | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: goto 337 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: look rock | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: goto 339 | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: look death | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: look stones | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: goto 340 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: look meat | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: goto 342 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: look meat | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: goto 343 | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: goto 344 | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 154 / 154 | same |
| 249 | Harnessimp: rngseed 9005 | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: goto 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: goto 6001 | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: look birds | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: goto 6002 | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: goto 6003 | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: goto 6004 | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: goto 6005 | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: goto 6006 | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: goto 6007 | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: goto 6008 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: look stump | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: look stake | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: look log | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: goto 6009 | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: look cabin | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: goto 6010 | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: look table | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: look bed | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: goto 6011 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: goto 6012 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: goto 6013 | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: goto 6014 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: goto 6015 | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: goto 6016 | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: goto 6017 | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: goto 6018 | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: goto 6019 | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: goto 6020 | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: goto 6021 | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: look cave | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: goto 6022 | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: look air | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: look cave | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: look debris | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: goto 6023 | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: look grass | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: goto 6100 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: goto 6101 | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: goto 6102 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: goto 6103 | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: look trees | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: goto 6104 | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: goto 6105 | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: goto 6106 | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: goto 6107 | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: goto 6108 | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: goto 6109 | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: goto 6110 | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: goto 6111 | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: goto 6112 | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: goto 6113 | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: goto 6114 | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: goto 6115 | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: goto 6116 | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: goto 6117 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: goto 6118 | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: goto 6119 | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: goto 6120 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: look bank | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: goto 6121 | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: look bank | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: goto 6122 | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: goto 6123 | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: look bank | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: goto 6124 | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: look bank | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: goto 6125 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: look bank | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: goto 6126 | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: goto 6127 | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: goto 6128 | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: goto 6129 | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: goto 6130 | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: look substance | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: goto 6132 | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: goto 6133 | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: look cave | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: goto 6134 | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: look cocoon | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: goto 6135 | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: goto 6136 | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: look trail | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: goto 6137 | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: goto 6142 | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: look cave | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: goto 6143 | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: look bone | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: goto 6144 | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look path | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: look substance | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1610 / 1610 | same |
| 527 | Harnessimp: rngseed 9007 | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: goto 6200 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: goto 6201 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: goto 6202 | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: goto 6203 | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: look web | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: goto 6367 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 544 | Harnessimp: rngseed 9008 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: goto 7700 | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: goto 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: goto 7702 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: goto 7703 | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: goto 7704 | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: look motes | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: goto 7705 | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: look motes | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: look rainbow | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: goto 7706 | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: goto 7707 | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: goto 7750 | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: look steel | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: goto 7751 | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: look steel | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: goto 7752 | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: goto 7753 | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: look iron | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: goto 7755 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: look doors | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: goto 7756 | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: goto 7757 | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: goto 7758 | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: goto 7760 | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: goto 7761 | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: look iron | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: goto 7762 | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: goto 7763 | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: goto 7764 | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: goto 7765 | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: goto 7766 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: goto 7767 | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: goto 7769 | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: goto 7770 | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: goto 7771 | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: goto 7772 | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: goto 7773 | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: goto 7774 | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: look doors | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: look weapons | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: look armor | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: goto 7775 | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: look arch | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: look weapons | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: look armor | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: goto 7776 | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: look arch | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: goto 7777 | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: look hole | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look blood | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: goto 7778 | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: look field | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: look blood | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 991 / 991 | same |
| 664 | Harnessimp: rngseed 9009 | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: goto 9203 | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: look bodies | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: look heaps | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: goto 9227 | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: look marble | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: goto 9258 | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: look portal | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: goto 9259 | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: look portal | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: goto 9260 | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: look throne | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 229 / 229 | same |
| 682 | Harnessimp: rngseed 9010 | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: goto 2002 | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: look cross | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: goto 2013 | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: look papers | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: goto 2018 | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: look painting | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: goto 2043 | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: look hole | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: goto 2046 | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: look stairs | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 303 / 303 | same |
| 699 | Harnessimp: rngseed 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: goto 3405 | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: look benches | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: look glass | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: goto 3409 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: look corpse | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: goto 3412 | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: look stain | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: goto 3414 | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: look coffin | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: goto 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: look walls | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: goto 3418 | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: look ghost | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: goto 3421 | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: look oak | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: look staircase | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: look tapestry | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: goto 3448 | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: look painting | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: goto 3465 | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: look etchings | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: goto 3466 | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: look etchings | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: goto 3467 | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: look etchings | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: goto 3468 | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: look etchings | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: goto 3469 | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: look etchings | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: goto 3470 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: look east | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 940 / 940 | same |
| 750 | Harnessimp: rngseed 9012 | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: goto 6601 | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: goto 6624 | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 332 / 332 | same |
| 758 | Harnessimp: rngseed 9013 | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: goto 2201 | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: goto 2202 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: look painting | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: goto 2204 | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: look inscription | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: goto 2206 | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: look dust | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: goto 2207 | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: goto 2222 | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: look coffin | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: goto 2229 | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: goto 2239 | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: look well | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: goto 2243 | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 664 / 664 | same |
| 789 | Harnessimp: rngseed 9014 | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: goto 8632 | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: look dancer | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: goto 8636 | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: look shack | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 797 | Harnessimp: rngseed 9015 | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: goto 5100 | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: look hole | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 341 / 341 | same |
| 803 | Harnessimp: rngseed 9016 | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: goto 5254 | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: goto 5268 | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: goto 5269 | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: look writings | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: goto 5270 | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 352 / 352 | same |
| 818 | Harnessimp: rngseed 9017 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: goto 6506 | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: goto 6522 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: look poster | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: goto 6526 | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: look floor | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 829 | Harnessimp: rngseed 9018 | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: goto 9141 | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: look picture | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 410 / 410 | same |
| 834 | Harnessimp: rngseed 9021 | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: goto 1504 | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: goto 1517 | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: look stream | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: goto 1518 | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: look hut | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: look stream | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: goto 1519 | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: goto 1526 | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: look fortress | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: goto 1538 | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: look machine | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 440 / 440 | same |
| 855 | Harnessimp: rngseed 9022 | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: goto 3606 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: goto 3608 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: goto 3610 | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: goto 3614 | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: goto 3616 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: goto 3618 | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: goto 3638 | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: goto 3640 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: goto 3642 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: goto 3644 | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: goto 3646 | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: goto 3648 | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: goto 3650 | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 894 / 894 | same |
| 896 | Harnessimp: rngseed 9023 | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: goto 8903 | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: look tablet | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: goto 8906 | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: look mansion | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: goto 8907 | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: look mansion | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: goto 8908 | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: look mansion | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: goto 8909 | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: look mansion | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: goto 8910 | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: look painting | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: goto 8918 | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: look painting | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 455 / 455 | same |
| 919 | Harnessimp: rngseed 9025 | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: goto 1334 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: look walls | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: goto 1336 | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look mirror | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: goto 1341 | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: goto 1477 | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: look throne | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 502 / 502 | same |
| 933 | Harnessimp: rngseed 9026 | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: goto 2129 | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 938 | Harnessimp: rngseed 9028 | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: goto 2300 | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: goto 2302 | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: look blood | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: goto 2316 | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: look pile | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: goto 2324 | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: look portal | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: goto 2362 | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: goto 2366 | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: goto 2367 | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: goto 2372 | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: look red | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: goto 2373 | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: look black | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: goto 2374 | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: look white | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: goto 2383 | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: look throne | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: goto 2385 | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: look huge | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: look gold | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: goto 2386 | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: goto 2388 | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: look yellow | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: look red | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: goto 2389 | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: look maroon | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: look black | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: goto 2390 | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: look yellow | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: goto 2391 | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: look maroon | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: goto 2392 | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: look green | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: look white | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: goto 2394 | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look green | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: goto 2397 | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: look grey | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: look brown | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: goto 2398 | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: look grey | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: goto 2399 | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: look brown | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3011 / 3011 | same |
| 1012 | Harnessimp: rngseed 9029 | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: goto 8301 | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: look swamp | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: goto 8303 | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: look pieces | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: look humanoid | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: goto 8305 | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: look beasts | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: goto 8306 | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: look limb | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: goto 8307 | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: look corpses | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: goto 8308 | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: look quicksand | 1 (prompt) / 1 (prompt) |  | same |
| 1032 | Harnessimp: look lights | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: goto 8309 | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: look pond | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: goto 8310 | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: look vegetation | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look fortress | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: look beast | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: look clouds | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: goto 8312 | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: look plant | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: goto 8313 | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: look monolith | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: goto 8314 | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: look monolith | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: goto 8316 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: look north | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: goto 8317 | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: look fortress | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1819 / 1819 | same |
| 1058 | Harnessimp: rngseed 9030 | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: goto 8016 | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: goto 8026 | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: goto 8027 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: look vault | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1069 | Harnessimp: rngseed 9031 | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: goto 3505 | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: look credits | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: goto 3521 | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: look carcass | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: goto 3554 | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: look twigs | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: goto 3570 | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: look credits | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 640 / 640 | same |
| 1084 | Harnessimp: rngseed 9032 | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: goto 5300 | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: goto 5371 | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: look foundation | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: goto 5372 | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: look foundation | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: goto 5373 | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: look dome | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: goto 5374 | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: look dome | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: goto 5379 | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: goto 5381 | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: goto 5384 | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: goto 5385 | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: look tower | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: look gate | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: look bridge | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: goto 5386 | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2186 / 2186 | same |
| 1123 | Harnessimp: rngseed 9034 | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: goto 4002 | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: look bushes | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: goto 4010 | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: look tombstone | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: goto 4018 | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: look pile | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: goto 4031 | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: look cave | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: goto 4160 | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: look inscription | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 754 / 754 | same |
| 1141 | Harnessimp: rngseed 9035 | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: goto 9501 | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: look 1.4.picture | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: look 1.3.picture | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: look 1.2.picture | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: look 1.1.1picture | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: goto 9502 | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: purge bartender | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: look bar | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: goto 9506 | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: goto 9526 | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: look poster | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: goto 9528 | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: goto 9542 | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: goto 9569 | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: look footprint | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: goto 9571 | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: look pothole | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: goto 9590 | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: look boulder | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: goto 9591 | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: look fire | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: goto 9592 | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: look cloud | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: goto 9605 | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: look statue | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: goto 9614 | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: goto 9615 | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: goto 9622 | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: look vat | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: goto 9623 | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: goto 9624 | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: goto 9629 | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: goto 9636 | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: goto 9637 | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: goto 9638 | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: goto 9642 | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: goto 9644 | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: goto 9652 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: look banner | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: goto 9664 | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: look message | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: goto 9665 | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: goto 9676 | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: look mirror | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: goto 9678 | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: goto 9679 | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5319 / 5319 | same |
| 1236 | Harnessimp: rngseed 9036 | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: goto 9012 | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: goto 9013 | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1244 | Harnessimp: rngseed 9037 | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: goto 5577 | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: look friend | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: look foe | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: look pictures | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 891 / 891 | same |
| 1251 | Harnessimp: rngseed 9038 | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: goto 910 | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: look throne | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1256 | Harnessimp: rngseed 9039 | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: goto 8700 | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: goto 8701 | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: goto 8702 | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: goto 8703 | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: goto 8704 | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: goto 8705 | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: look pyramid | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: goto 8706 | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: look stones | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: goto 8708 | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: look stones | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: goto 8709 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: look sigils | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: goto 8717 | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: look bones | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: look u | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: goto 8718 | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: look bones | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: look u | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: goto 8719 | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: look rough | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: goto 8720 | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: goto 8722 | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: look tiger | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: look black | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: goto 8723 | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: look treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: goto 8726 | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: look man | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: look coffin | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: goto 8727 | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: look coffin | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: look inscriptions | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: goto 8729 | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: look walls | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: goto 8730 | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: look writings | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: goto 8731 | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: look pedestal | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: goto 8735 | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: look s | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: goto 8743 | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: look cracks | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: goto 8744 | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: look hieroglyphics | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: look tomb | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: goto 8745 | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: look treasures | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: goto 8750 | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: look bricks | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: look rug | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: goto 8752 | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: look particles | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: goto 8753 | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: goto 8754 | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: goto 8755 | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: goto 8756 | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: goto 8757 | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: goto 8758 | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: look hieroglyphics | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: look riddle | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6513 / 6513 | same |
| 1365 | Harnessimp: rngseed 9040 | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: goto 6901 | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: look fireplace | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: look bookcase | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: goto 6902 | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: look shelves | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: goto 6903 | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: look forest | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: look balcony | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: goto 6904 | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: look mirror | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 934 / 934 | same |
| 1385 | Harnessimp: rngseed 9041 | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: goto 7001 | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: goto 7002 | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: goto 7003 | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: goto 7005 | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Harnessimp: goto 7006 | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: goto 7007 | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: goto 7008 | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: goto 7009 | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: goto 7011 | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: goto 7012 | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: goto 7013 | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: look sediment | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: goto 7014 | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: goto 7015 | 1 (prompt) / 1 (prompt) |  | same |
| 1424 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: look bars | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: goto 7026 | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: goto 7030 | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: look ladder | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: goto 7041 | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: look ladder | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: goto 7050 | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: goto 7055 | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: goto 7060 | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: goto 7061 | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: goto 7062 | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | Harnessimp: goto 7063 | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: goto 7064 | 1 (prompt) / 1 (prompt) |  | same |
| 1454 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: goto 7065 | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: goto 7066 | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: goto 7067 | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: goto 7068 | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: goto 7069 | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: goto 7070 | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: goto 7101 | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: goto 7102 | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: look ladder | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: goto 7103 | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: goto 7105 | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: look bars | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: goto 7111 | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: look rock | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Harnessimp: look step | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Harnessimp: look edge | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: goto 7116 | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Harnessimp: look soil | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: look ground | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Harnessimp: goto 7122 | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: look wall | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: goto 7200 | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: look door | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Harnessimp: goto 7202 | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: look skull | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: goto 7203 | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: look skull | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: goto 7204 | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1516 | Harnessimp: look skull | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Harnessimp: goto 7205 | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1519 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1520 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Harnessimp: look skull | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: goto 7206 | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Harnessimp: look bones | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Harnessimp: goto 7207 | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1529 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1531 | Harnessimp: look skull | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Harnessimp: goto 7208 | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1535 | Harnessimp: goto 7215 | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Harnessimp: goto 7217 | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | Harnessimp: look hole | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Harnessimp: look water | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Harnessimp: goto 7222 | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Harnessimp: look slimy | 1 (prompt) / 1 (prompt) |  | same |
| 1545 | Harnessimp: goto 7231 | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Harnessimp: look debris | 1 (prompt) / 1 (prompt) |  | same |
| 1548 | Harnessimp: goto 7280 | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1550 | Harnessimp: look triangle | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Harnessimp: look altar | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Harnessimp: goto 7281 | 1 (prompt) / 1 (prompt) |  | same |
| 1553 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1554 | Harnessimp: look walls | 1 (prompt) / 1 (prompt) |  | same |
| 1555 | Harnessimp: look red | 1 (prompt) / 1 (prompt) |  | same |
| 1556 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 1557 | Harnessimp: goto 7282 | 1 (prompt) / 1 (prompt) |  | same |
| 1558 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1559 | Harnessimp: look shadow | 1 (prompt) / 1 (prompt) |  | same |
| 1560 | Harnessimp: goto 7283 | 1 (prompt) / 1 (prompt) |  | same |
| 1561 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1562 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1563 | Harnessimp: goto 7284 | 1 (prompt) / 1 (prompt) |  | same |
| 1564 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1565 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1566 | Harnessimp: look skeletons | 1 (prompt) / 1 (prompt) |  | same |
| 1567 | Harnessimp: goto 7285 | 1 (prompt) / 1 (prompt) |  | same |
| 1568 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1569 | Harnessimp: look big | 1 (prompt) / 1 (prompt) |  | same |
| 1570 | Harnessimp: look skeletons | 1 (prompt) / 1 (prompt) |  | same |
| 1571 | Harnessimp: goto 7301 | 1 (prompt) / 1 (prompt) |  | same |
| 1572 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1573 | Harnessimp: look stairs | 1 (prompt) / 1 (prompt) |  | same |
| 1574 | Harnessimp: look torch | 1 (prompt) / 1 (prompt) |  | same |
| 1575 | Harnessimp: look portcullis | 1 (prompt) / 1 (prompt) |  | same |
| 1576 | Harnessimp: goto 7400 | 1 (prompt) / 1 (prompt) |  | same |
| 1577 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1578 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1579 | Harnessimp: goto 7403 | 1 (prompt) / 1 (prompt) |  | same |
| 1580 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1581 | Harnessimp: look worms | 1 (prompt) / 1 (prompt) |  | same |
| 1582 | Harnessimp: look mud | 1 (prompt) / 1 (prompt) |  | same |
| 1583 | Harnessimp: goto 7404 | 1 (prompt) / 1 (prompt) |  | same |
| 1584 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1585 | Harnessimp: look flat | 1 (prompt) / 1 (prompt) |  | same |
| 1586 | Harnessimp: goto 7405 | 1 (prompt) / 1 (prompt) |  | same |
| 1587 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1588 | Harnessimp: look crystal | 1 (prompt) / 1 (prompt) |  | same |
| 1589 | Harnessimp: look socket | 1 (prompt) / 1 (prompt) |  | same |
| 1590 | Harnessimp: goto 7410 | 1 (prompt) / 1 (prompt) |  | same |
| 1591 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1592 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 1593 | Harnessimp: goto 7411 | 1 (prompt) / 1 (prompt) |  | same |
| 1594 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1595 | Harnessimp: look stalagmite | 1 (prompt) / 1 (prompt) |  | same |
| 1596 | Harnessimp: goto 7415 | 1 (prompt) / 1 (prompt) |  | same |
| 1597 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1598 | Harnessimp: look primitive | 1 (prompt) / 1 (prompt) |  | same |
| 1599 | Harnessimp: goto 7417 | 1 (prompt) / 1 (prompt) |  | same |
| 1600 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1601 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 1602 | Harnessimp: goto 7418 | 1 (prompt) / 1 (prompt) |  | same |
| 1603 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1604 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1605 | Harnessimp: goto 7419 | 1 (prompt) / 1 (prompt) |  | same |
| 1606 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1607 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1608 | Harnessimp: goto 7420 | 1 (prompt) / 1 (prompt) |  | same |
| 1609 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1610 | Harnessimp: look dragon | 1 (prompt) / 1 (prompt) |  | same |
| 1611 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 1612 | Harnessimp: look table | 1 (prompt) / 1 (prompt) |  | same |
| 1613 | Harnessimp: goto 7424 | 1 (prompt) / 1 (prompt) |  | same |
| 1614 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1615 | Harnessimp: look blue | 1 (prompt) / 1 (prompt) |  | same |
| 1616 | Harnessimp: look red | 1 (prompt) / 1 (prompt) |  | same |
| 1617 | Harnessimp: look green | 1 (prompt) / 1 (prompt) |  | same |
| 1618 | Harnessimp: look head | 1 (prompt) / 1 (prompt) |  | same |
| 1619 | Harnessimp: goto 7426 | 1 (prompt) / 1 (prompt) |  | same |
| 1620 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1621 | Harnessimp: look footprints | 1 (prompt) / 1 (prompt) |  | same |
| 1622 | Harnessimp: goto 7427 | 1 (prompt) / 1 (prompt) |  | same |
| 1623 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1624 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1625 | Harnessimp: goto 7429 | 1 (prompt) / 1 (prompt) |  | same |
| 1626 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1627 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1628 | Harnessimp: goto 7430 | 1 (prompt) / 1 (prompt) |  | same |
| 1629 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1630 | Harnessimp: look breeze | 1 (prompt) / 1 (prompt) |  | same |
| 1631 | Harnessimp: goto 7431 | 1 (prompt) / 1 (prompt) |  | same |
| 1632 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1633 | Harnessimp: look glitter | 1 (prompt) / 1 (prompt) |  | same |
| 1634 | Harnessimp: goto 7432 | 1 (prompt) / 1 (prompt) |  | same |
| 1635 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1636 | Harnessimp: look down | 1 (prompt) / 1 (prompt) |  | same |
| 1637 | Harnessimp: goto 7433 | 1 (prompt) / 1 (prompt) |  | same |
| 1638 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1639 | Harnessimp: look grey | 1 (prompt) / 1 (prompt) |  | same |
| 1640 | Harnessimp: goto 7435 | 1 (prompt) / 1 (prompt) |  | same |
| 1641 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1642 | Harnessimp: look bones | 1 (prompt) / 1 (prompt) |  | same |
| 1643 | Harnessimp: goto 7438 | 1 (prompt) / 1 (prompt) |  | same |
| 1644 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1645 | Harnessimp: look hole | 1 (prompt) / 1 (prompt) |  | same |
| 1646 | Harnessimp: goto 7439 | 1 (prompt) / 1 (prompt) |  | same |
| 1647 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1648 | Harnessimp: look hay | 1 (prompt) / 1 (prompt) |  | same |
| 1649 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16514 / 16514 | same |
| 1650 | Harnessimp: rngseed 9042 | 1 (prompt) / 1 (prompt) |  | same |
| 1651 | Harnessimp: goto 7901 | 1 (prompt) / 1 (prompt) |  | same |
| 1652 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1653 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 1654 | Harnessimp: look runes | 1 (prompt) / 1 (prompt) |  | same |
| 1655 | Harnessimp: goto 7902 | 1 (prompt) / 1 (prompt) |  | same |
| 1656 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1657 | Harnessimp: look river | 1 (prompt) / 1 (prompt) |  | same |
| 1658 | Harnessimp: look out | 1 (prompt) / 1 (prompt) |  | same |
| 1659 | Harnessimp: look window | 1 (prompt) / 1 (prompt) |  | same |
| 1660 | Harnessimp: look chairs | 1 (prompt) / 1 (prompt) |  | same |
| 1661 | Harnessimp: look midgaard | 1 (prompt) / 1 (prompt) |  | same |
| 1662 | Harnessimp: look globe | 1 (prompt) / 1 (prompt) |  | same |
| 1663 | Harnessimp: goto 7905 | 1 (prompt) / 1 (prompt) |  | same |
| 1664 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1665 | Harnessimp: look chair | 1 (prompt) / 1 (prompt) |  | same |
| 1666 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 889 / 889 | same |
| 1667 | Harnessimp: rngseed 9045 | 1 (prompt) / 1 (prompt) |  | same |
| 1668 | Harnessimp: goto 3701 | 1 (prompt) / 1 (prompt) |  | same |
| 1669 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1670 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1671 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1672 | Harnessimp: goto 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 1673 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1674 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1675 | Harnessimp: goto 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 1676 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1677 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1678 | Harnessimp: goto 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 1679 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1680 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1681 | Harnessimp: goto 3705 | 1 (prompt) / 1 (prompt) |  | same |
| 1682 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1683 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1684 | Harnessimp: goto 3707 | 1 (prompt) / 1 (prompt) |  | same |
| 1685 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1686 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1687 | Harnessimp: goto 3708 | 1 (prompt) / 1 (prompt) |  | same |
| 1688 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1689 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1690 | Harnessimp: goto 3709 | 1 (prompt) / 1 (prompt) |  | same |
| 1691 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1692 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1693 | Harnessimp: goto 3710 | 1 (prompt) / 1 (prompt) |  | same |
| 1694 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1695 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1696 | Harnessimp: goto 3711 | 1 (prompt) / 1 (prompt) |  | same |
| 1697 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1698 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1699 | Harnessimp: goto 3712 | 1 (prompt) / 1 (prompt) |  | same |
| 1700 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1701 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1702 | Harnessimp: goto 3713 | 1 (prompt) / 1 (prompt) |  | same |
| 1703 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1704 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1705 | Harnessimp: goto 3714 | 1 (prompt) / 1 (prompt) |  | same |
| 1706 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1707 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1708 | Harnessimp: goto 3715 | 1 (prompt) / 1 (prompt) |  | same |
| 1709 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1710 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1711 | Harnessimp: goto 3716 | 1 (prompt) / 1 (prompt) |  | same |
| 1712 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1713 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1714 | Harnessimp: goto 3717 | 1 (prompt) / 1 (prompt) |  | same |
| 1715 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1716 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1717 | Harnessimp: goto 3718 | 1 (prompt) / 1 (prompt) |  | same |
| 1718 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1719 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1720 | Harnessimp: goto 3719 | 1 (prompt) / 1 (prompt) |  | same |
| 1721 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1722 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1723 | Harnessimp: goto 3721 | 1 (prompt) / 1 (prompt) |  | same |
| 1724 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1725 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1726 | Harnessimp: goto 3734 | 1 (prompt) / 1 (prompt) |  | same |
| 1727 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1728 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1729 | Harnessimp: goto 3757 | 1 (prompt) / 1 (prompt) |  | same |
| 1730 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1731 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1732 | Harnessimp: goto 3758 | 1 (prompt) / 1 (prompt) |  | same |
| 1733 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1734 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1735 | Harnessimp: goto 3759 | 1 (prompt) / 1 (prompt) |  | same |
| 1736 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1737 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1738 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3604 / 3604 | same |
| 1739 | Harnessimp: rngseed 9046 | 1 (prompt) / 1 (prompt) |  | same |
| 1740 | Harnessimp: goto 109 | 1 (prompt) / 1 (prompt) |  | same |
| 1741 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1742 | Harnessimp: look smurfy | 1 (prompt) / 1 (prompt) |  | same |
| 1743 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1744 | Harnessimp: rngseed 9048 | 1 (prompt) / 1 (prompt) |  | same |
| 1745 | Harnessimp: goto 10401 | 1 (prompt) / 1 (prompt) |  | same |
| 1746 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1747 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1748 | Harnessimp: goto 10404 | 1 (prompt) / 1 (prompt) |  | same |
| 1749 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1750 | Harnessimp: look gates | 1 (prompt) / 1 (prompt) |  | same |
| 1751 | Harnessimp: goto 10405 | 1 (prompt) / 1 (prompt) |  | same |
| 1752 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1753 | Harnessimp: look gates | 1 (prompt) / 1 (prompt) |  | same |
| 1754 | Harnessimp: goto 10423 | 1 (prompt) / 1 (prompt) |  | same |
| 1755 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1756 | Harnessimp: look dispenser | 1 (prompt) / 1 (prompt) |  | same |
| 1757 | Harnessimp: goto 10424 | 1 (prompt) / 1 (prompt) |  | same |
| 1758 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1759 | Harnessimp: look dispenser | 1 (prompt) / 1 (prompt) |  | same |
| 1760 | Harnessimp: goto 10495 | 1 (prompt) / 1 (prompt) |  | same |
| 1761 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1762 | Harnessimp: look poster | 1 (prompt) / 1 (prompt) |  | same |
| 1763 | Harnessimp: goto 10500 | 1 (prompt) / 1 (prompt) |  | same |
| 1764 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1765 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 1766 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 948 / 948 | same |
| 1767 | Harnessimp: rngseed 9049 | 1 (prompt) / 1 (prompt) |  | same |
| 1768 | Harnessimp: goto 2801 | 1 (prompt) / 1 (prompt) |  | same |
| 1769 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1770 | Harnessimp: look plaque | 1 (prompt) / 1 (prompt) |  | same |
| 1771 | Harnessimp: goto 2802 | 1 (prompt) / 1 (prompt) |  | same |
| 1772 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1773 | Harnessimp: look Half-eaten | 1 (prompt) / 1 (prompt) |  | same |
| 1774 | Harnessimp: goto 2804 | 1 (prompt) / 1 (prompt) |  | same |
| 1775 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1776 | Harnessimp: look arm | 1 (prompt) / 1 (prompt) |  | same |
| 1777 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 933 / 933 | same |
| 1778 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 301.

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

### Step 10: `Harnessimp: remove banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a war banner.

<<20>>
```

</details>

### Step 11: `Harnessimp: remove vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue vest.

<<20>>
```

</details>

### Step 12: `Harnessimp: remove sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue sword.

<<20>>
```

</details>

### Step 13: `Harnessimp: remove shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You stop using a sub issue shield.

<<20>>
```

</details>

### Step 14: `Harnessimp: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.
You drop a sub issue shield.
A sub issue shield dissolves into smoke.
You drop a sub issue sword.
A sub issue sword dissolves into smoke.
You drop a sub issue vest.
A sub issue vest dissolves into smoke.
You drop a war banner.

<<20>>
```

</details>

### Step 15: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 16: `Harnessimp: rngseed 9000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: goto 1206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Walking on the Moon [Room 1206]
  The proud and lonely silence of Mare Imbrium surrounds you, as you gaze upon
the sterile splendor of the moon.  All around is the velvet curtain of night,
studded with a thousand gleaming jewels.  Below you hangs the beautiful
fields of Earth, looking fragile and far away, but full of hope.  A sense of
wistful regret touches you, as you think about what might have been, and what
will be.

<<20>>
```

</details>

### Step 18: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 19: `Harnessimp: look crater`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small shipping tag is pinned to the ground with a worn hunting knife.
Upon it is a dedication to Robert Anson Heinlein, the father of the future.

<<20>>
```

</details>

### Step 20: `Harnessimp: goto 1207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Satin Memorial Reading Room [Room 1207]
  Half read books lie everywhere: Yeats, Tennyson, Chandler, Barrie;
a battered paperback de Laclos; a dusty leather-bound Donne.  A
damp novel perches precariously on the edge of a large bathtub.
As your eyes travel beyond the steam rising to the air toward the
rose-brambled balcony railing, you notice a well-creased printout
of a poem sitting on a the velvet cushions of a rosewood chair
that has been set so as to see the stark black mountains
from one angle, or the wine-dark sea from another.

<<20>>
```

</details>

### Step 21: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 22: `Harnessimp: look rose-brambled`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Climbing white roses have swarmed over the original marble to obscure
it almost completely.  The air is sweet not with roses, though,
but with Satin's sandalwood perfume.

<<20>>
```

</details>

### Step 23: `Harnessimp: look rosewood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks comfortable, and the cushions are ivory velvet.

<<20>>
```

</details>

### Step 24: `Harnessimp: look stark`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The ocean is constantly smashing up against the cliffs and rending
huge slabs from it.  The beach is scarcely a beach at all, more a
collection of rough flakes varying in size from a small car to a
small fist.  As the water comes up over the rocks and ebbs back
down, it filters through the spaces and makes an unnerving rattling
sound.

<<20>>
```

</details>

### Step 25: `Harnessimp: look print`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This page has been read over so many times that you can barely discern
the words, and in fact with much poring only the following becomes
clear:
        'I know that I am studly - Heck, I'm sexy, cute and cuddly
         And I know that I'm extremely modest too.'

<<20>>
```

</details>

### Step 26: `Harnessimp: look yeats`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
The page it is flipped open to reads:

A sudden blow: the great wings beating still
Above the staggering girl, her thighs carressed
By the dark webs, her nape caught in his bill,
he holds her helpless breast upon his breast.
How can those terrified vague fingers push
The feathered glory from her loosening thighs?
And how can body, laid in that white rush,
But feel that strange heart beating where it lies?
A shudder in the loins engenders there
The broken wall, the burning roof and tower
And Agammemnon dead.  Being so caught up,
So mastered by this brute blood of the air,
Did she put on his knowledge with his power
Before his indifferent beak could let her drop?

<<20>>
```

</details>

### Step 27: `Harnessimp: look chandler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
She has just started the Lady in the Lake:

Gillerain Regal, the Champagne of Perfumes.  It was definitely
the stuff to get.  One drop of that in the hollow of your
throat and the matched pink pearls started falling off you like
summer rain.

<<20>>
```

</details>

### Step 28: `Harnessimp: look barrie`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text
A copy of Peter Pan is opened near the end:

What sort of form was Hook showing?  Misguided man though he
was, we may be glad, without sympathising with him, that in
the end he stayed true to the traditions of his race.  The
other boys were flying about him now, flouting, scornful; and
as he staggered about the deck striking at them impotently, his
mind was no longer with them; it was slouching in the playing
fields of long ago, or being sent up for good, or watching
the wall-game from a famous wall.  And his shoes were right,
and his waistcoat was right, and his tie was right, and his
socks were right.

James Hook, thou not wholly unheroic figure, farewell.

<<20>>
```

</details>

### Step 29: `Harnessimp: look tennyson`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
.       "My mariners
         Souls that have toiled, and wrought, and thought with me -
         The ever with a frolic welcome took
         The thunder and the sunshine, and opposed
         Free hearts, free foreheads - you and I are old;
         Old age hath yet his honour and the toil
         Death closes all; but something ere the end,
         Some work of noble note, may yet be done,
         Not unbecoming of men that strove with the gods.
         The lights begin to twinkle from the rocks;
         The long day wanes; the slow moon climbs; the deep
         Moans round with many voices."

<<20>>
```

</details>

### Step 30: `Harnessimp: look battered`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
.       'One is very soon bored of everything, my angel; it is a law
        of nature.  It is not my fault.
        If, that is to say, that I am bored with an adventure that has
        claimed my attentions for four mortal months, it is not my fault.
        If, that is to say, my love is equal to your virtue - and that
        is certainly saying a great deal - it is not surprising that
        one should come to the end at the same time as the other.  It
        is not my fault.
        A woman that I love madly now insists that I give you up for
        her.  It is not my fault.
        I quite realize that this is the perfect opportunity to accuse
        me of perjury: but if, where nature has gifted men with no
        more than constancy, she has given women obstinacy, it is
        not my fault.
        Believe this, you should take another lover, even as I take
        another mistress.  This is good, very good advice: if you
        find it bad, it is not my fault.
        Good-bye, my angel.  I took you with pleasure, I leave you
        without regret.  I shall come back perhaps.  Such is life.
        It is not my fault.

<<20>>
```

</details>

### Step 31: `Harnessimp: look dusty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
.       `Cruel and sudden, hast thou since
        Purpled thy nail in blood of innocence?
        Wherein could this flea guilty be,
        Except in the drop it sucked from thee?
        Yet thou trimph'st and say'st that thou
        Find'st not thyself, nor me the weaker now;
          'Tis true, then learn how false fears be:
          Just so much honour when thou yield'st to me
          Will waste as this flea's death took life from thee.'

<<20>>
```

</details>

### Step 32: `Harnessimp: goto 1209`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Archmage's Workroom [Room 1209]
  This well-lit room is absolutely filled with clutter -- enchanting gear,
reagents, spell components, ancient tomes, scrolls, braziers, exotic incense
and countless other tools of the magical trade, all jumbled together with
seemingly no attention paid to organization.  You have no doubts that Alander
can find whatever he needs without delay, however.  A heavy oak door stands
barred to the south, to discourage idle visitors, and Alander's quarters
are east.

<<20>>
```

</details>

### Step 33: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 34: `Harnessimp: look tools`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's all worth a fortune, but you'd better not touch it.  Alander keeps
inventory and holds grudges.

<<20>>
```

</details>

### Step 35: `Harnessimp: look clutter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You notice Jimmy Hoffa's ring.

<<20>>
```

</details>

### Step 36: `Harnessimp: goto 1210`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Office [Room 1210]
  The first thing you notice about this office is the floor; it
is a black & white checkerboard pattern, with 8 squares to a side.  The
south wall is a HUGE picture window that produces a magnificent view of
the land.  In front of the window is a large desk.  Completely covering
the east wall is a bookshelf, that is crammed full.  In the northwest
corner, you notice a statue.

<<20>>
```

</details>

### Step 37: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 38: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This desk is much larger than anyone could possibly need.  At one end you
notice a large, disorderly mass of papers; it must be all his immortal
paperwork.  At the other end is a magnificent wooden inlaid board with
handcrafted ebony and hardwood pieces.

<<20>>
```

</details>

### Step 39: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You recognize this as a statue of Robert James Fischer, one of the most
creative, if not eccentric, players of all time.  The inscription on the
base reads, "I like the moment when I crush a man's ego."

<<20>>
```

</details>

### Step 40: `Harnessimp: look bookshelf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the most amazing collection of chess books you have ever seen.
Everything from Damiano's manuscripts, to a complete collection of the
Encyclopedia of Chess Openings, to the latest Imformants are all here.

<<20>>
```

</details>

### Step 41: `Harnessimp: goto 1211`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Arena of Judgement [Room 1211]
  The scene lain before you is one that gives you the feeling of being placed
under a higher authority.  The jury is out.  A statue of Pontius Pilate is
in the aft of the Arena.  Staring balefully, the statue faces a distant
hillside where many aged crosses still stand.  The Arena is set in a wide
pit-like field of trampled bloodstained grass, and is guarded by high walls
of veinous marble.  A bloodstone seat awaits the true paragon of Romanity.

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

### Step 43: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A statue of Pontius Pilate is here.  On it's face is the expression of some
age old contemplation.  Standing at the statues bronzy feet is a Blood red
shield that glimmers like a pool of blood.

<<20>>
```

</details>

### Step 44: `Harnessimp: goto 1212`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Realm of the Dead [Room 1212]
  You are standing on an immense, grey stone floor that stretches as far as you
can see in all directions.  Rough winds plunging from the dark, starless sky
tear savagely at your fragile body.

<<20>>
```

</details>

### Step 45: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 46: `Harnessimp: look sky`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Cold winds plunge ceaselessly at you from the dark, cloudless sky.

<<20>>
```

</details>

### Step 47: `Harnessimp: look floor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The stone floor is the same shade of grey as the sky and is completely plain
and unscratched.  It is probably too hard for anything to leave as much as a
scratch on it.

<<20>>
```

</details>

### Step 48: `Harnessimp: goto 1218`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Valhalla [Room 1218]
  You are standing in the halls of Valhalla.  Tapestries of the gods line
the walls.  A statue of Odin is here.  The halls continue to the east and
west, and there are doors to the north and south of you.  There is some
sort of exit above you, but you do not know where it leads...

<<20>>
```

</details>

### Step 49: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 50: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The statue of Odin has been exquisitely crafted.  It is of white marble
with black and gold veins.  It looks to be of magical origin.

<<20>>
```

</details>

### Step 51: `Harnessimp: goto 1220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Rainbow Bridge [Room 1220]
  You have reached the center of the Rainbow Bridge.  Clouds and mist swirl
around your feet.  The view from here is incredible.  It is little wonder
that the heavens were saved for the gods personal pleasures.

<<20>>
```

</details>

### Step 52: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 53: `Harnessimp: look clouds`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The clouds are beautiful.  There are shades of gray, pink and purple swirled
into the blue sky.

<<20>>
```

</details>

### Step 54: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 40, port 40.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 55: `Harnessimp: rngseed 9003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 56: `Harnessimp: goto 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Temple Of Mota [Room 3001]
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

### Step 57: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 58: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This entire world has been integrated, modified, debugged, and enhanced by
Hatchet, Kahn, and Furey of MERC Industries to be run by any MERC Mud.
1992 December 17
ROM enhancements by Alander.

<<20>>
```

</details>

### Step 59: `Harnessimp: goto 3003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cleric's Bar [Room 3003]
  The bar is one of the finest in the land, lucky it is members only.  Fine
furniture is set all around the room.  A small sign is hanging on the wall.
     A neon-lit juke box sits in the corner of the bar.
A waiter who seems to have reached contact with God.

<<20>>
```

</details>

### Step 60: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 61: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The sign reads:
Free instructions provided by the waiter:

   Buy  - Buy something (drinkable) from the waiter.
   List - The waiter will show you all the different drinks and
          specialties, and tell the price of each.

<<20>>
```

</details>

### Step 62: `Harnessimp: goto 3007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Grunting Boar [Room 3007]
  You are standing in the bar.  The bar is set against the northern wall, old
archaic writing, carvings and symbols cover its top.  A fireplace is built into
the western wall, and through the southeastern windows you can see the temple
square.  This place makes you feel like home.
A small sign with big letters is fastened to the bar.
     A neon-lit juke box sits in the corner of the bar.
A singing, happy drunk wanders around, singing about Moria.
A bartender watches you calmly, while he skillfully mixes a drink.

<<20>>
```

</details>

### Step 63: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 64: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Although it is very hard to understand, you think it looks a lot like beer,
poems about beer, and small beer-mugs.

<<20>>
```

</details>

### Step 65: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The sign reads:
Free instructions provided by the Grunting Boar Inn.

   Buy  - Buy something (drinkable) from the bartender.
   List - The bartender will show you all the different drinks and
          specialties, and tell the price of each.

<<20>>
```

</details>

### Step 66: `Harnessimp: goto 3009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Bakery [Room 3009]
  You are standing inside the small bakery.  A sweet scent of Danish and
fine bread fills the room.  The bread and Danish are arranged in fine order
on the shelves, and seem to be of the finest quality.
A small sign is on the counter.
The baker looks at you calmly, wiping flour from his face with one hand.

<<20>>
```

</details>

### Step 67: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Free instructions provided by the store:

   Buy  - Will buy you some bread or pastry.
   List - The baker will kindly tell you the price and sort of the bread in
          his bakery.

<<20>>
```

</details>

### Step 69: `Harnessimp: look danish`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
You see that this is truly delicious pastry.  Must be made by a Dane from
Denmark (which surely is not the capital of Sweden!).  Former ruler of
Scandinavia, England, Northern Germany, Northern France, Russia, Greenland,
Iceland, Estonia etc. etc.
   The sight of those large, wholesome chokoladeboller makes your mouth water
and your soul sing.


<<20>>
```

</details>

### Step 70: `Harnessimp: goto 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The General Store [Room 3010]
  You are inside the general store.  All sorts of items are stacked on shelves
behind the counter, safely out of your reach.
A small note hangs on the wall.
A grocer stands at the counter, with a slightly impatient look on his face.

<<20>>
```

</details>

### Step 71: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 72: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The note reads:

  List  - Show which various items are in the store.
  Buy   - Buy an item.
  Value - The shopkeeper will (free of charge) tell how much he will
          pay for your item.
  Sell  - Sell an item.

<<20>>
```

</details>

### Step 73: `Harnessimp: goto 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Weapon Shop [Room 3011]
  You are inside the weapon shop.  There is a small note on the counter.
A weaponsmith.

<<20>>
```

</details>

### Step 74: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 75: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The note reads:

  List  - Show which various items are in the store.
  Buy   - Buy an item.
  Value - The shopkeeper will (free of charge) tell how much he will
          pay for your item.
  Sell  - Sell an item.

<<20>>
```

</details>

### Step 76: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Market Square [Room 3014]
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A cityguard stands here.

<<20>>
```

</details>

### Step 77: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 78: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
What you see is the Midgaard Worm, stretching around the Palace of Midgaard.

<<20>>
```

</details>

### Step 79: `Harnessimp: goto 3020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Armoury [Room 3020]
  The armoury with all kinds of armours on the walls and in the window.  You
see helmets, shields and chain mails.  To the north is the main street.
On the wall is a small note.
An armourer stands here.

<<20>>
```

</details>

### Step 80: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 81: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
You can use these commands for trading:

  value <item>     To get the price of an item in your possession.
  sell <item>      To sell something.
  buy <item>       To buy something (provided that the shop has it in store).
  list             Gives you a listing of the shop's inventory.

        WE DON'T GIVE CREDIT; WE DON'T EXPECT TO RECEIVE CREDIT!
                             NO HAGGLING

<<20>>
```

</details>

### Step 82: `Harnessimp: goto 3026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Dark Alley [Room 3026]
  The dark alley, to the west is the common square and to the south is the
Guild of Thieves.  Grebe's Tavern, the famous sailor's dive, is north.
The alley continues east.
An alley cat hisses at you.
A vagabond is here, looking for victims.

<<20>>
```

</details>

### Step 83: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 84: `Harnessimp: look guild`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is the thieves guild, don't enter if you care about your health or money.

<<20>>
```

</details>

### Step 85: `Harnessimp: goto 3028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Thieves Bar [Room 3028]
  The bar of the thieves.  Once upon a time this place was beautifully
furnished, but now it seems almost empty.  To the south is the yard, and to
the west is the entrance hall.
   (Maybe the furniture has been stolen?!)
     A neon-lit juke box sits in the corner of the bar.
A waiter who knows where all his customers keep their money.

<<20>>
```

</details>

### Step 86: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 87: `Harnessimp: look furniture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
As you look at the furniture, the chair you sit on disappears.

<<20>>
```

</details>

### Step 88: `Harnessimp: goto 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Pet Shop [Room 3031]
  The Pet Shop is a small crowded store, full of cages and animals of
various sorts and sizes.  There is a sign on the wall.
A pet shop boy is here, humming gently.

<<20>>
```

</details>

### Step 89: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 90: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
The sign reads:

  Use 'List' to see the available pets.
  Use 'Buy <pet> <name>' to buy yourself a pet and name it.

  You can use 'order <pet> <instructions>' to order your pets around.
  If you abuse your pet, it will no longer regard you as its master.
  If you have several pets you may use 'order all <instructions>'

 Regards,

   The Shopkeeper

<<20>>
```

</details>

### Step 91: `Harnessimp: goto 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Magic Shop [Room 3033]
  You are in a small room that smells of rare chemicals and spices.
Dividing the room in two is a large desk, and on the wall behind it are
numerous shelves crammed with jars, bottles, books and scrolls of all
sorts and sizes.
A wizard walks around behind the counter, talking to himself.

<<20>>
```

</details>

### Step 92: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 93: `Harnessimp: look scrolls`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Each scroll is stored in a leather tube that protects it from moist.

<<20>>
```

</details>

### Step 94: `Harnessimp: look books`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Most of them appear to be very old and dusty.

<<20>>
```

</details>

### Step 95: `Harnessimp: look jars`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Some of them are transparent enabling you to see that some contain colored
powders while others contain body parts of various animals.

<<20>>
```

</details>

### Step 96: `Harnessimp: goto 3034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Jeweller's Shop [Room 3034]
  You are in a small, beautifully furnished room.  The warm light emanating
from the small oil lamps on the walls is reflected in the hard, polished
surface of the big mahogany desk that stands in the centre of the room.
A small sign with golden letters stands on the desk.
The jeweller is standing behind the desk.

<<20>>
```

</details>

### Step 97: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 98: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The golden letters say :-

    Use 'list' to see what is in store,
        'buy <item>' to buy an item,
        'sell <item>' to sell an item and
        'value <item>' to make the jeweller evaluate an item.

<<20>>
```

</details>

### Step 99: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Your face is reflected in its surface.

<<20>>
```

</details>

### Step 100: `Harnessimp: look oil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
They are made from polished gold and looks as if they are securely fastened
to the smooth stone walls.

<<20>>
```

</details>

### Step 101: `Harnessimp: goto 3035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Leather Shop [Room 3035]
  An acrid smell fills this large room.  Along the walls are numerous
shelves containing all sorts of animal hide and in the crackling fireplace
hangs a big iron pot with boiling water.  In the middle of the room is a
large oak table.
A wooden sign is hanging above the fireplace.
The leather worker is sitting by the table, sewing a leather cap.

<<20>>
```

</details>

### Step 102: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 103: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The wooden sign says :-

    Use 'list' to see what is in store,
        'buy <item>' to buy an item,
        'sell <item>' to sell an item and
        'value <item>' to make the leather worker evaluate an item.

<<20>>
```

</details>

### Step 104: `Harnessimp: look pot`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Several large pieces of leather hide are boiling in the iron pot.

<<20>>
```

</details>

### Step 105: `Harnessimp: look table`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is made from solid oak but appears to be very used.  Its surface is
covered in marks and scratches.  A large burning candle stands directly on
the table surface, tallow flowing down its sides.

<<20>>
```

</details>

### Step 106: `Harnessimp: look fireplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a rather large fireplace made from heavy granite rocks.

<<20>>
```

</details>

### Step 107: `Harnessimp: goto 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Inside the West Gate of Midgaard [Room 3040]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  Main Street leads
east and Wall Road leads both north and south from here.
A cityguard is here, guarding the gate.
A cityguard is here, guarding the gate.

<<20>>
```

</details>

### Step 108: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 109: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 110: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 111: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 112: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 113: `Harnessimp: goto 3041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the East Gate of Midgaard [Room 3041]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  Main Street leads
west from here.  Wall road crosses the street, heading north and south along
the city wall.
A beastly fido is here.
A cityguard is here, guarding the gate.
A cityguard is here, guarding the gate.

<<20>>
```

</details>

### Step 114: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 115: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 116: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 117: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 118: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 119: `Harnessimp: goto 3042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Wall Road [Room 3042]
  You are walking next to the western city wall.  The road continues further
south and the city gate is just north of here.

<<20>>
```

</details>

### Step 120: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 121: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 122: `Harnessimp: goto 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Wall Road [Room 3043]
  You are walking next to the western city wall.  Wall Road continues further
north and south.  A small, poor alley leads east.
Some letters have been written on the wall here.

<<20>>
```

</details>

### Step 123: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 124: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 125: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It says 'Who watches the watchmen?'

<<20>>
```

</details>

### Step 126: `Harnessimp: goto 3047`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Wall Road [Room 3047]
  You are standing on the road next to the western city wall which
continues north.  South of here is a bridge across the river.  To the east,
you see an odd looking building painted bright orange with purple trim...
it must be the Mob Factory!

<<20>>
```

</details>

### Step 127: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 128: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 129: `Harnessimp: goto 3051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
On the Bridge [Room 3051]
  You are standing on the stone bridge crosses the river.  The bridge is
built out from the western city wall and the river flows west through an
opening in the wall ten feet below the bridge.

<<20>>
```

</details>

### Step 130: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 131: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 132: `Harnessimp: look opening`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You cannot really see it from here as it is somewhere beneath your feet.

<<20>>
```

</details>

### Step 133: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar, just like the wall.

<<20>>
```

</details>

### Step 134: `Harnessimp: goto 3052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside the West Gate of Midgaard [Room 3052]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  To the west you
can see the edge of a big forest. A small dusty trail leads north along the
wall.

<<20>>
```

</details>

### Step 135: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 136: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 137: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 138: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 139: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 140: `Harnessimp: goto 3053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Outside the East Gate of Midgaard [Room 3053]
  You are by two small towers that have been built into the city wall and
connected with a footbridge across the heavy wooden gate.  To the east the
plains stretch out in the distance. To the north a small dusty trail follow
the city wall.

<<20>>
```

</details>

### Step 141: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 142: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 143: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 144: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 145: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 146: `Harnessimp: goto 3054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
By the Temple Altar [Room 3054]
  You are by the temple altar in the northern end of the Temple of Mota.
A huge altar made from white polished marble is standing in front of you and
behind it is a ten foot tall sitting statue of Odin, the King of the Gods.
The back of the altar opens into a a beautiful atrium, above which can be
seen a rainbow.
     A pit for sacrifices is in front of the altar.
(White Aura) A healer is here, selling spells.

<<20>>
```

</details>

### Step 147: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 148: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The statue represents the Great God Mota, holding a staff.  He has long, grey
hair and beard and a kindly look on his face.  His staff is topped by a painted
cube, the 6 faces of which represent the 6 aspects of his power.

<<20>>
```

</details>

### Step 149: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Even though the altar is more than ten feet long it appears to be made from a
single block of white virgin marble.

<<20>>
```

</details>

### Step 150: `Harnessimp: goto 3104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Northeast end of Concourse [Room 3104]
  You are at the Concourse.  The city wall is just east and Austral Square,
home of Kate's Diner, is west.  Looking across the river you see an old
warehouse.  A strong stone bridge crosses the river to the north, where the
concourse becomes wall road.  The Concourse continues south along the wall.

<<20>>
```

</details>

### Step 151: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 152: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 153: `Harnessimp: goto 3111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Park Road [Room 3111]
  The road continues north and south.  A building is just west of here, you
notice a sign on the door.  The park entrance is to the east.
A cityguard stands here.
A cityguard stands here.

<<20>>
```

</details>

### Step 154: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 155: `Harnessimp: look building`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sign on the door says:-

                 Cityguard Head Quarters

<<20>>
```

</details>

### Step 156: `Harnessimp: goto 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Road Crossing [Room 3120]
  You are in the middle of the road cross.  Roads lead in all directions.
A huge black iron chain as thick as a tree trunk is fastened into the ground
at the centre of the road cross.  Its other end leads directly upwards towards
the sky.
A road sign is here.
The town crier is here, weeping quietly.
A cityguard stands here.

<<20>>
```

</details>

### Step 157: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 158: `Harnessimp: look chain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The the chain reaches the clouds high above you.  It must take some really
powerful magic to hold such a chain in place.

<<20>>
```

</details>

### Step 159: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The sign points in all directions:

   North - Emerald Avenue.
   East  - Park Road.
   South - Emerald Avenue.
   West  - Park Road.

Someone has added the following with red paint:

   Up    - Redferne's Flying Citadel.

<<20>>
```

</details>

### Step 160: `Harnessimp: goto 3124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Elm Street [Room 3124]
  You near the end of Elm Street.  An old elm tree grows here.  A heavy
iron grating is south, surrounding the city's graveyard.  You can see a sign
hanging on the grate.  The concourse joins Elm Street to the east, and the
street ends to the north near a run-down neighborhood.

<<20>>
```

</details>

### Step 161: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 162: `Harnessimp: look elm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The fresh young leaves of the elm tree wave gently in the wind.

<<20>>
```

</details>

### Step 163: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The sign says :-

                          Graveyard of Midgaard

    Many brave adventurers have found their final resting place here.
          Please show respect and do not desecrate their tombs.

<<20>>
```

</details>

### Step 164: `Harnessimp: look grate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Looks heavy.  A small sign is hanging on it.

<<20>>
```

</details>

### Step 165: `Harnessimp: goto 3138`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Mayor's Office [Room 3138]
  You are in the not very big office of the Mayor of Midgaard.  A large and
polished but completely empty desk is standing in front of an armchair that
looks so comfortable that it most of all resembles a bed with the head end
raised slightly.
(Invis) (Hide) A cityguard is here, guarding the mayor.
(Invis) (Hide) A cityguard is here, guarding the mayor.
(Invis) (Hide) A cityguard is here, guarding the mayor.
(Invis) (Hide) A cityguard is here, guarding the mayor.
The mayor is here.  He shakes your hand.

<<20>>
```

</details>

### Step 166: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 167: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This chair is really a masterpiece.  A chair where one can sit as comfortably
as in a bed.  All lecture halls should be equipped with these things.

<<20>>
```

</details>

### Step 168: `Harnessimp: goto 3142`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Captain's Office [Room 3142]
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

### Step 169: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 170: `Harnessimp: look arms`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Although a bit dusty the Coat of Arms is an excellent piece of work.

<<20>>
```

</details>

### Step 171: `Harnessimp: goto 3143`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Jail [Room 3143]
  You are in a dark and humid jail.  The dark stone walls are hard and cold
to the touch.  A heavy steel door is to the north.

<<20>>
```

</details>

### Step 172: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 173: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The walls are marked with lots of scratches.  Some of them spell sentences
like "JAIL IS BETTER THAN SQL" and "BIGFOOTDAMOOSE IS ALIVE".

<<20>>
```

</details>

### Step 174: `Harnessimp: goto 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Kate's Diner [Room 3150]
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

<<20>>
```

</details>

### Step 175: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 176: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You can see a rickety bridge to your northwest, leading back into
Central Midgaard.  A rustic dock connects the Diner with the Midgaard
River, and a boat or two floats lazily past.  Across the river you can see
the Levee and the Guild of Thieves, but they seem very far away from all
of this...

<<20>>
```

</details>

### Step 177: `Harnessimp: goto 3160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
Melancholy's Maps [Room 3160]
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

<<20>>
```

</details>

### Step 178: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 179: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You peer out the window and see a cityguard beating up an old lady.

<<20>>
```

</details>

### Step 180: `Harnessimp: look bookcase`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see many cartographer journals and topographical studies.  You also see
quite a few tomes written by someone named "Anson MacDonald".

<<20>>
```

</details>

### Step 181: `Harnessimp: goto 3161`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Melancholy's Room [Room 3161]
  A faint smell of incense teases your nose as you enter this room.  You
step onto a soft bearskin rug and look around.  A simple bed lies against
the far wall.  At the foot of it is a sturdy, ironbound chest, most likely
full of Melancholy's trappings from her adventuring days.  On a small table
under a window to the east is a vase with a single white rose.  Other than
that, the room is quite bare.

<<20>>
```

</details>

### Step 182: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 183: `Harnessimp: look chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This chest is firmly locked, and the device by which it opens is beyond your
reckoning.

<<20>>
```

</details>

### Step 184: `Harnessimp: goto 3170`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Temple Of Stupid [Room 3170]
  As you enter the abandoned warehouse your eyes blink violently to
adjust to the almost total darkness.  You wonder where the windows are
as you step into a mud puddle in the middle of the floor.  As your eyes
adjust, you realize that there are mud puddles all around the room, and
this is some weird version of windows.  In a flash of revelation, you
realize that you've entered the Temple of Stupid.

<<20>>
```

</details>

### Step 185: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 186: `Harnessimp: look puddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The puddles on the floor are filthy and exude a foul stench.

<<20>>
```

</details>

### Step 187: `Harnessimp: goto 3200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the Bridge [Room 3200]
  The arch under the bridge is covered by seaweed for one foot above the
surface of the river.  The water gently flows through an opening in the lower
part of the city wall.

<<20>>
```

</details>

### Step 188: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 189: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  Looks pretty solid.

<<20>>
```

</details>

### Step 190: `Harnessimp: goto 3253`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
On the Bridge [Room 3253]
  You are crossing a strong stone bridge, which spans the Midgaard river.
Below you, the river flows into an opening in the city wall, sealed with
strong metal bars.  North of you is wall road, south of here the concourse
loops around the inside of the city walls.

<<20>>
```

</details>

### Step 191: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 192: `Harnessimp: look opening`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hmm...some of the bars have been ripped out of the wall.  Enough to pass a
good sized raft or canoe, or perhaps even a barge.  You wonder what sort of
beast had the strength to do this.

<<20>>
```

</details>

### Step 193: `Harnessimp: goto 3334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Money Changer's Room [Room 3334]
  A few strategically placed lanterns keep this place well-lit in the
absence of any windows.  The room is surprisingly well appointed with
tapestries hanging on the walls.  You'd wager your life the moneylender's
guards are behind them, as there are none here.  The moneylender himself
works from behind a large desk, no doubt holding a fortune in gold and silver.
A smallish sign hangs on the wall, lettered in common.
Otho the Money Changer sits behind his desk, waiting for your coins.

<<20>>
```

</details>

### Step 194: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 195: `Harnessimp: look tapestries`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You think about peeking behind the tapestries, but think better of it.

<<20>>
```

</details>

### Step 196: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Give me your coins, and I shall change them for you, taking but 1 in 20 for
my fee.  --- Otho the Changer

<<20>>
```

</details>

### Step 197: `Harnessimp: goto 3352`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Grebe's Tavern [Room 3352]
  Dive.  That's all you can say about this place; its a
dive.  You step carefully over the dead and/or drunk sailors
on the floor toward the center of the room.  There's no
decorations on the wall; they've all been ripped down in anger
or for use as weapons at one time or another.  Looking around,
you search vainly for a clean table to sit at, and then give up.
     A neon-lit juke box sits in the corner of the bar.

<<20>>
```

</details>

### Step 198: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 199: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Bare, except for the holes.

<<20>>
```

</details>

### Step 200: `Harnessimp: look table`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You find a table that's relatively vomit-free.

<<20>>
```

</details>

### Step 201: `Harnessimp: goto 3357`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Bar [Room 3357]
  A long mahogany bar is set in the back of the pub.  Mugs line a shelf
behind the bar.  Bottles of strong, nasty looking liquids decorate one
of the lower shelves.  A large cask rests on a table behind the bar.  A
strong but friendly-looking bartender stands next to the cask polishing
glasses.  A couple of the bar maids stand in a corner and throw the most
inviting glances your way.
A sign is on the wall.

<<20>>
```

</details>

### Step 202: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 203: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sign says: Don't forget our dinner menu.

<<20>>
```

</details>

### Step 204: `Harnessimp: goto 3358`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Bar [Room 3358]
  A long mahogany bar is set in the back of the pub.  Mugs line a shelf
behind the bar.  Bottles of strong, nasty looking liquids decorate one
of the lower shelves.  A large cask rests on a table behind the bar.  A
strong but friendly looking bartender stands next to the cask polishing
glasses.  A couple of the bar maids stand in a corner and throw the most
inviting glances your way.

<<20>>
```

</details>

### Step 205: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 206: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sign says: Don't forget our dinner menu.

<<20>>
```

</details>

### Step 207: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 781, port 781.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 208: `Harnessimp: rngseed 9004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 209: `Harnessimp: goto 315`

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

### Step 210: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 211: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The sign says:

  Loyal citizens of Midgaard.  These are the earthly remains of the
  two heretics 'Dim' and 'Gamma' of this world. Having forged them-
  selves to immortality, they called upon themselves the anger of the
  implementators.  Let this be a lesson too all .....

                                    -- the Powers that Be.

<<20>>
```

</details>

### Step 212: `Harnessimp: goto 324`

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

### Step 213: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 214: `Harnessimp: look pine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The all too quiet trees suggest that something roams these woods.

<<20>>
```

</details>

### Step 215: `Harnessimp: look mountains`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mountains seems dark and all most alive, as they contrast against
the sky.

<<20>>
```

</details>

### Step 216: `Harnessimp: goto 326`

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

### Step 217: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 218: `Harnessimp: look pool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The pool is crystal clear, but as you look into it you notice that
you can't see the bottom of it ... it must be pretty deep.

<<20>>
```

</details>

### Step 219: `Harnessimp: goto 331`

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

### Step 220: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 221: `Harnessimp: look fireplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hermit cooks here.

<<20>>
```

</details>

### Step 222: `Harnessimp: goto 335`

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

### Step 223: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 224: `Harnessimp: look markers`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The markers seems like normal stones, but the way they are
arranged makes you think there is something special about them.

<<20>>
```

</details>

### Step 225: `Harnessimp: goto 336`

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

### Step 226: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 227: `Harnessimp: look rock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The rock formations are made of 7 huge, monolith like stones, placed
in a symbolic circle.
You notice it's possible to enter the ring.

<<20>>
```

</details>

### Step 228: `Harnessimp: goto 337`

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

### Step 229: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 230: `Harnessimp: look rock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rock formations are made of seven huge monolith placed in a circle.
You notice it's possible to enter the ring.

<<20>>
```

</details>

### Step 231: `Harnessimp: goto 339`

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

### Step 232: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 233: `Harnessimp: look death`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The pictures are depicting evil rituals.
You see druids pouring blood over herbs on an altar like this one.
There are people calling giant worms into existence with dark spells.

<<20>>
```

</details>

### Step 234: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You move closer to examine the sacrifice altar of G'harne.
The altar is about 3 feet high, 10 feet long and 4 feet wide.
It has engraved pictures of death rituals and horrifying worms.

<<20>>
```

</details>

### Step 235: `Harnessimp: look stones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The stones of G'harne tower fifteen feet over you.
The giant stones are made of a material you haven't seen before.
It resembles black marble, but somehow feels different.

<<20>>
```

</details>

### Step 236: `Harnessimp: goto 340`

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

### Step 237: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 238: `Harnessimp: look meat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You try to examine the substance closer, but must refrain from this
as all you really want to do is puke.
You puke.

<<20>>
```

</details>

### Step 239: `Harnessimp: goto 342`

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

### Step 240: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 241: `Harnessimp: look meat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You try to examine the substance closer, but must refrain from this
as all you really want to do is puke.
You puke.

<<20>>
```

</details>

### Step 242: `Harnessimp: goto 343`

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

### Step 243: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 244: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
BWADR! ...

<<20>>
```

</details>

### Step 245: `Harnessimp: goto 344`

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

### Step 246: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 247: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You puke.

<<20>>
```

</details>

### Step 248: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 154, port 154.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 249: `Harnessimp: rngseed 9005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 250: `Harnessimp: goto 6000`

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

### Step 251: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 252: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The trees are quite tall considering most of them appear to be quite young.
On one of the trees, crude letters forming the word "Haon-Dor" have been
carved into the bark.

<<20>>
```

</details>

### Step 253: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The forest trail winds westwards through the trees.

<<20>>
```

</details>

### Step 254: `Harnessimp: goto 6001`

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

### Step 255: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 256: `Harnessimp: look birds`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Very cute little creatures, they seem to enjoy life.

<<20>>
```

</details>

### Step 257: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The trees here are quite young and fresh.  They seem to accommodate many kinds
of birds, insects and other small animals.

<<20>>
```

</details>

### Step 258: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The forest trail winds east-west through the trees.

<<20>>
```

</details>

### Step 259: `Harnessimp: goto 6002`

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

### Step 260: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 261: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The young, slender trees look beautiful, their fresh, green leaves moving
lightly in the wind.

<<20>>
```

</details>

### Step 262: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The forest trail winds east-west through the trees.

<<20>>
```

</details>

### Step 263: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 264: `Harnessimp: goto 6003`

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

### Step 265: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 266: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dense crowns of the mature trees leave only a fraction of the sky to be
seen through the leaves.

<<20>>
```

</details>

### Step 267: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The forest trail seems almost fragile compared to the massive trunks.

<<20>>
```

</details>

### Step 268: `Harnessimp: goto 6004`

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

### Step 269: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 270: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The crowns of the old trees almost cut out all light.

<<20>>
```

</details>

### Step 271: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The forest trail seems almost fragile compared to the massive trunks.

<<20>>
```

</details>

### Step 272: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 273: `Harnessimp: goto 6005`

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

### Step 274: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 275: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 276: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 277: `Harnessimp: goto 6006`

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

### Step 278: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 279: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 280: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 281: `Harnessimp: goto 6007`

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

### Step 282: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 283: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 284: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 285: `Harnessimp: goto 6008`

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

### Step 286: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 287: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 288: `Harnessimp: look stump`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There are more stumps than logs and some of the stumps are partly covered in
moss.

<<20>>
```

</details>

### Step 289: `Harnessimp: look stake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stakes keep the logs from rolling down.

<<20>>
```

</details>

### Step 290: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 291: `Harnessimp: look log`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Even though the logs have been chopped to shorter pieces, they are quite heavy
as they are fresh and still filled with sap.

<<20>>
```

</details>

### Step 292: `Harnessimp: goto 6009`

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

### Step 293: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 294: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are fairly young, not much more than a hundred years or so.

<<20>>
```

</details>

### Step 295: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The path is probably used by the cabin's inhabitants.

<<20>>
```

</details>

### Step 296: `Harnessimp: look cabin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks simple but comfortable and the slender trees make the whole place seem
pretty idyllic.  It's a cabin built from logs.  Wooden logs, not system logs.

<<20>>
```

</details>

### Step 297: `Harnessimp: goto 6010`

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

### Step 298: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 299: `Harnessimp: look table`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A heavy table that doesn't even appear to rock.

<<20>>
```

</details>

### Step 300: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is made from oak and looks strong and sturdy.

<<20>>
```

</details>

### Step 301: `Harnessimp: look bed`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is definitely not the most comfortable bed you have seen in your life.

<<20>>
```

</details>

### Step 302: `Harnessimp: goto 6011`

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

### Step 303: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 304: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are fairly young, not much more than a hundred years or so.

<<20>>
```

</details>

### Step 305: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 306: `Harnessimp: goto 6012`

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

### Step 308: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 309: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 310: `Harnessimp: goto 6013`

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

### Step 311: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 312: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 313: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 314: `Harnessimp: goto 6014`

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

### Step 315: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 316: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The crowns of the old trees leave the forest in an unreal twilight
illumination.

<<20>>
```

</details>

### Step 317: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 318: `Harnessimp: goto 6015`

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

### Step 319: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 320: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 321: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 322: `Harnessimp: goto 6016`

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

### Step 323: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 324: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 325: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 326: `Harnessimp: goto 6017`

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

### Step 327: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 328: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The crowns of the old trees leave the forest in an unreal twilight
illumination.

<<20>>
```

</details>

### Step 329: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 330: `Harnessimp: goto 6018`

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

### Step 331: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 332: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The tall trees are young and slender, not much more than a hundred years or so.

<<20>>
```

</details>

### Step 333: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 334: `Harnessimp: goto 6019`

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

### Step 335: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 336: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The crowns of the old trees leave the forest in an unreal twilight
illumination.

<<20>>
```

</details>

### Step 337: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 338: `Harnessimp: goto 6020`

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

### Step 339: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 340: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees are mostly old beeches and oaks.

<<20>>
```

</details>

### Step 341: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 342: `Harnessimp: goto 6021`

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

### Step 343: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 344: `Harnessimp: look cave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The irregular opening is eight feet wide and six feet tall.  An acrid smell
emanates from within.

<<20>>
```

</details>

### Step 345: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The crowns of the old trees leave the forest in an unreal twilight
illumination.

<<20>>
```

</details>

### Step 346: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 347: `Harnessimp: goto 6022`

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

### Step 348: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 349: `Harnessimp: look air`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Kind of transparent, but quite noticeable nevertheless.

<<20>>
```

</details>

### Step 350: `Harnessimp: look cave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Quite uninteresting.

<<20>>
```

</details>

### Step 351: `Harnessimp: look debris`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It consists mostly of gnawed bones mixed with small pieces of torn fur.

<<20>>
```

</details>

### Step 352: `Harnessimp: goto 6023`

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

### Step 353: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 354: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees form a close thicket.

<<20>>
```

</details>

### Step 355: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The narrow path is probably used by the animals living in the forest.

<<20>>
```

</details>

### Step 356: `Harnessimp: look grass`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The tall grass makes a nice hiding place for animals.

<<20>>
```

</details>

### Step 357: `Harnessimp: goto 6100`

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

### Step 358: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 359: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 360: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 361: `Harnessimp: goto 6101`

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

### Step 362: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 363: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 364: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 365: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 366: `Harnessimp: goto 6102`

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

### Step 367: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 368: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 369: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 370: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 371: `Harnessimp: goto 6103`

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

### Step 372: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 373: `Harnessimp: look trees`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 374: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 375: `Harnessimp: goto 6104`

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

### Step 376: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 377: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 378: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 379: `Harnessimp: goto 6105`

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

### Step 380: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 381: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 382: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 383: `Harnessimp: goto 6106`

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

### Step 384: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 385: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 386: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 387: `Harnessimp: goto 6107`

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

### Step 388: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 389: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 390: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 391: `Harnessimp: goto 6108`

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

### Step 392: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 393: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 394: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 395: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 396: `Harnessimp: goto 6109`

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

### Step 397: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 398: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 399: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 400: `Harnessimp: goto 6110`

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

### Step 401: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 402: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Some of the trunks to the west are covered in a thin, almost transparent
substance.  It looks like small threads woven carefully together.

<<20>>
```

</details>

### Step 403: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 404: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 405: `Harnessimp: goto 6111`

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

### Step 406: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 407: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 408: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 409: `Harnessimp: goto 6112`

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

### Step 410: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 411: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 412: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 413: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 414: `Harnessimp: goto 6113`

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

### Step 415: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 416: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 417: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 418: `Harnessimp: goto 6114`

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

### Step 419: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 420: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 421: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 422: `Harnessimp: goto 6115`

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

### Step 423: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 424: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 425: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 426: `Harnessimp: goto 6116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6116]
  You are on a narrow path leading through the deep, dark forest.  Giant, grey
trees loom ominously on all sides.  The path continues east and south.
A vicious warg is here, snarling angrily at you.
A vicious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 427: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 428: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 429: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 430: `Harnessimp: goto 6117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A junction in the deep, dark forest [Room 6117]
  You are by a junction where three paths meet.  Ancient, grey trees seem to
observe you silently you from all sides.  Paths lead north, east and west.

<<20>>
```

</details>

### Step 431: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 432: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 433: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 434: `Harnessimp: goto 6118`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6118]
  You are on a narrow path leading through the deep, dark forest.  Ancient,
grey trees loom everywhere.  The path continues south and west.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 435: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 436: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 437: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 438: `Harnessimp: goto 6119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A small path in the deep, dark forest [Room 6119]
  You are on a narrow path leading through the deep, dark forest.  Huge, ancient
trees are on all sides.  The path continues north and south.
     A large toadstool grows nearby.
A large, black wolf is here, glaring hungrily at you.

<<20>>
```

</details>

### Step 439: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 440: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 441: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You feel as if they are watching you.

<<20>>
```

</details>

### Step 442: `Harnessimp: goto 6120`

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

### Step 443: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 444: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 445: `Harnessimp: look bank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient crowns of trees on both banks reach together forming a dense roof
above the dark river.

<<20>>
```

</details>

### Step 446: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The river flows fast and strong.  It is black or looks so in the gloom.

<<20>>
```

</details>

### Step 447: `Harnessimp: goto 6121`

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

### Step 448: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 449: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 450: `Harnessimp: look bank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient crowns of trees on both banks reach together forming a dense roof
above the dark river.

<<20>>
```

</details>

### Step 451: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The river flows fast and strong.  It is black or looks so in the gloom.

<<20>>
```

</details>

### Step 452: `Harnessimp: goto 6122`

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

### Step 453: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 454: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 455: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 456: `Harnessimp: goto 6123`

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

### Step 457: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 458: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 459: `Harnessimp: look bank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient crowns of trees on both banks reach together forming a dense roof
above the dark river.

<<20>>
```

</details>

### Step 460: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The river flows fast and strong.  It is black or looks so in the gloom.

<<20>>
```

</details>

### Step 461: `Harnessimp: goto 6124`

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

### Step 462: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 463: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 464: `Harnessimp: look bank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient crowns of trees on both banks reach together forming a dense roof
above the dark river.

<<20>>
```

</details>

### Step 465: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The river flows fast and strong.  It is black or looks so in the gloom.

<<20>>
```

</details>

### Step 466: `Harnessimp: goto 6125`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A small path on the river bank in the deep, dark forest [Room 6125]
  You are on a narrow path leading through the deep, dark forest.  Ancient grey
trees loom everywhere.  To the south you smell marsh gas.  The path continues
north and east.
     A long, grey branch rests heavily on the ground.
A ferocious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 467: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 468: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 469: `Harnessimp: look bank`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient crowns of trees on both banks reach together forming a dense roof
above the dark river.

<<20>>
```

</details>

### Step 470: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The river flows fast and strong.  It is black or looks so in the gloom.

<<20>>
```

</details>

### Step 471: `Harnessimp: goto 6126`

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

### Step 472: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 473: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 474: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems fragile and unsafe compared to the enormous trunks that loom
around it.

<<20>>
```

</details>

### Step 475: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 476: `Harnessimp: goto 6127`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A narrow trail through the deep, dark forest [Room 6127]
  You are on a dusty trail winding its way between huge, ancient trees
standing close on all sides.  The trail leads east and south.
A ferocious warg is here, snarling angrily at you.

<<20>>
```

</details>

### Step 477: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 478: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 479: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 480: `Harnessimp: goto 6128`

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

### Step 481: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 482: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 483: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 484: `Harnessimp: goto 6129`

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

### Step 485: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 486: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These ancient trees must have been here for many, many years.  It is impossible
to catch even a glimpse of anything above the lowest branches.

<<20>>
```

</details>

### Step 487: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 488: `Harnessimp: goto 6130`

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

### Step 489: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 490: `Harnessimp: look substance`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sticky substance is hanging like ropes between the ancient trees, crossing
the path just out of reach.  It might be possible to climb one of the sticky
trunks.

<<20>>
```

</details>

### Step 491: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 492: `Harnessimp: goto 6132`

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

### Step 493: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 494: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The spider web stretches out to the west.  It looks as if it is possible to
walk on it.

<<20>>
```

</details>

### Step 495: `Harnessimp: goto 6133`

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

### Step 496: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 497: `Harnessimp: look cave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It covers a ground area corresponding to an irregular circle with a diameter of
about 20 feet and is nearly 10 feet tall.  It looks very old.

<<20>>
```

</details>

### Step 498: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The immense spider web moves softly.

<<20>>
```

</details>

### Step 499: `Harnessimp: goto 6134`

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

### Step 500: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 501: `Harnessimp: look cocoon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cocoons are burst open as if something inside really wanted to get out.
They are at the size of a human head.

<<20>>
```

</details>

### Step 502: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sticky walls are covered with open cocoons.

<<20>>
```

</details>

### Step 503: `Harnessimp: goto 6135`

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

### Step 504: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 505: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 506: `Harnessimp: goto 6136`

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

### Step 507: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 508: `Harnessimp: look trail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dark and dusty trail seems fragile compared to the massive trunks, and in
some places, giant grey roots have broken up through its surface.

<<20>>
```

</details>

### Step 509: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The trees standing on the sides of the path have scratch marks on them.

<<20>>
```

</details>

### Step 510: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
To the east the ancient grey giants have many marks as if something with huge
claws has been tearing at them in rage.

<<20>>
```

</details>

### Step 511: `Harnessimp: goto 6137`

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

### Step 512: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 513: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 514: `Harnessimp: goto 6142`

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

### Step 515: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 516: `Harnessimp: look cave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The disgusting smell of a large reptile emanates from the cave opening.

<<20>>
```

</details>

### Step 517: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient grey giants have many marks as if something with huge claws has
been tearing at them in rage.

<<20>>
```

</details>

### Step 518: `Harnessimp: goto 6143`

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

### Step 519: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 520: `Harnessimp: look bone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Most of the bones on the floor appear to be of human origin.

<<20>>
```

</details>

### Step 521: `Harnessimp: goto 6144`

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

### Step 522: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 523: `Harnessimp: look path`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The path seems all too frail.  One of the giant roots could probably crush it
in a single blow.

<<20>>
```

</details>

### Step 524: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ancient grey giants seem to observe you silently.

<<20>>
```

</details>

### Step 525: `Harnessimp: look substance`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The substance reminds you of giant threads covered with glue.  If it had not
been for the size you could have sworn it was part of a spider web.

<<20>>
```

</details>

### Step 526: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1610, port 1610.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 527: `Harnessimp: rngseed 9007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 528: `Harnessimp: goto 6200`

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

### Step 529: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 530: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The immense spider web moves softly.

<<20>>
```

</details>

### Step 531: `Harnessimp: goto 6201`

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

### Step 532: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 533: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The immense spider web moves softly.

<<20>>
```

</details>

### Step 534: `Harnessimp: goto 6202`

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

### Step 535: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 536: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The immense spider web moves softly.

<<20>>
```

</details>

### Step 537: `Harnessimp: goto 6203`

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

### Step 538: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 539: `Harnessimp: look web`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The immense spider web moves softly.

<<20>>
```

</details>

### Step 540: `Harnessimp: goto 6367`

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

### Step 541: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 542: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
An ordinary chair, well used, glued to the ground by spiderweb.

<<20>>
```

</details>

### Step 543: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 544: `Harnessimp: rngseed 9008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 545: `Harnessimp: goto 7700`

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

### Step 546: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 547: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow softly glows with beams of light, in colours that defie
description.

<<20>>
```

</details>

### Step 548: `Harnessimp: goto 7701`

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

### Step 549: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 550: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow softly glows with beams of light, in colours that defie
description.

<<20>>
```

</details>

### Step 551: `Harnessimp: goto 7702`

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

### Step 552: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 553: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow softly glows with beams of light, in colours that
defie description.

<<20>>
```

</details>

### Step 554: `Harnessimp: goto 7703`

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

### Step 555: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 556: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow brightly glows with beams of light, in colours that defie any
description.

<<20>>
```

</details>

### Step 557: `Harnessimp: goto 7704`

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

### Step 558: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 559: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The colors of the rainbow seem to converge into a glowing bridge that leads
to a massive white gate.

<<20>>
```

</details>

### Step 560: `Harnessimp: look motes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The star-like motes dance before your eyes.  They are incredibly beautiful yet
intangible -- your hand passes right through them.

<<20>>
```

</details>

### Step 561: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow brilliantly glows with beams of blinding light, in colours that
sweep together and merge before your eyes.

<<20>>
```

</details>

### Step 562: `Harnessimp: goto 7705`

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

### Step 563: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 564: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The gate towers tens of feet above your heads.  Beyond it is a field of utter
blackness, from which the motes of light seem to issue forth.

<<20>>
```

</details>

### Step 565: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The bridge glows with an unearthly light.

<<20>>
```

</details>

### Step 566: `Harnessimp: look motes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The star-like motes dance before your eyes.  They are incredibly beautiful yet
intangible -- your hand passes right through them.

<<20>>
```

</details>

### Step 567: `Harnessimp: look rainbow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rainbow seems to be forming directly from the light of the bridge.  It
drops out of sight below you.

<<20>>
```

</details>

### Step 568: `Harnessimp: goto 7706`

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

### Step 569: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 570: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The plaque reads:

Let this gate stand to protect mortal man for all time against the perils of
the outer planes of existence and the creatures fair and foul that dwell within.

(The Astral Plane and Githyanki Keep were written by Andersen.)

<<20>>
```

</details>

### Step 571: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a huge, glowing gate wrought from an incredibly hard translucent
material.  Each of the intricately carved bars of this mighty gate are about
as thick as a man's wrist, rising from the floor to a height of forty feet.
A plaque is inset into the wall next to one side of the gate.

<<20>>
```

</details>

### Step 572: `Harnessimp: goto 7707`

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

### Step 573: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 574: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
>From here the pearly-coloured gate seems very small and insubstantial.  Through
its bars you can see the Astral Guardian, protecting your world from the perils
of this plane of existence.

<<20>>
```

</details>

### Step 575: `Harnessimp: goto 7750`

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

### Step 576: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 577: `Harnessimp: look steel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from a set of rusting steel plates set deep into the stone.

<<20>>
```

</details>

### Step 578: `Harnessimp: goto 7751`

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

### Step 579: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 580: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from a set of iron plates set deep into the stone.

<<20>>
```

</details>

### Step 581: `Harnessimp: look steel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from a set of rusting steel plates set deep into the stone.

<<20>>
```

</details>

### Step 582: `Harnessimp: goto 7752`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A grey road [Room 7752]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road turns to the north, ending to the east at an iron door.

<<20>>
```

</details>

### Step 583: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 584: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from a set of iron plates set deep into the stone.

<<20>>
```

</details>

### Step 585: `Harnessimp: goto 7753`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A grey road [Room 7753]
  The ground beneath your feet is a uniformly grey cobblestone.  A dull red
sun hangs in an orange sky above your head; you hear none of the sounds you
would commonly associate with a normal city.
   The cobblestone road continues to the north and south.  Doors to the east
and west lead into stone buildings.
A gish laughs as flame leaps from his hands towards your face.

<<20>>
```

</details>

### Step 586: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 587: `Harnessimp: look iron`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is fashioned from many iron plates and set deep into the stone wall.

<<20>>
```

</details>

### Step 588: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 589: `Harnessimp: goto 7755`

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

### Step 590: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 591: `Harnessimp: look doors`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The doors are formed from a silvery substance that feels very hard yet almost
slippery to the touch.  They are covered in images in bas-relief, depicting
scenes of combat between humans and strange tentacle-mouthed humanoids.

<<20>>
```

</details>

### Step 592: `Harnessimp: goto 7756`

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

### Step 593: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 594: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 595: `Harnessimp: goto 7757`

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

### Step 596: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 597: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 598: `Harnessimp: goto 7758`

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

### Step 599: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 600: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from many hammered iron plates, set deep into the stone wall.

<<20>>
```

</details>

### Step 601: `Harnessimp: goto 7760`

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

### Step 602: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 603: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from many hammered iron plates, set deep into the stone wall.

<<20>>
```

</details>

### Step 604: `Harnessimp: goto 7761`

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

### Step 605: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 606: `Harnessimp: look iron`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from a set of iron plates set deep into the stone.

<<20>>
```

</details>

### Step 607: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 608: `Harnessimp: goto 7762`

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

### Step 609: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 610: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 611: `Harnessimp: goto 7763`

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

### Step 612: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 613: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 614: `Harnessimp: goto 7764`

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

### Step 615: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 616: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 617: `Harnessimp: goto 7765`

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

### Step 618: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 619: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from many hammered iron plates, set deep into the stone wall.

<<20>>
```

</details>

### Step 620: `Harnessimp: goto 7766`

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

### Step 622: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The entire furnace is glowing white-hot to the touch.
The furnace door looks too hot to even attempt to open.

<<20>>
```

</details>

### Step 623: `Harnessimp: goto 7767`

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

### Step 624: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 625: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is made from many hammered iron plates, set deep into the stone wall.

<<20>>
```

</details>

### Step 626: `Harnessimp: goto 7769`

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

### Step 627: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 628: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is fashioned from many iron plates and set deep into the stone wall.

<<20>>
```

</details>

### Step 629: `Harnessimp: goto 7770`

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

### Step 630: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 631: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cell door is wooden and about 4' high, with a slot in the bottom to pass
food underneath to the prisoner.

<<20>>
```

</details>

### Step 632: `Harnessimp: goto 7771`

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

### Step 633: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 634: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cell door is wooden and about 4' high, with a slot in the bottom to pass
food underneath to the prisoner.

<<20>>
```

</details>

### Step 635: `Harnessimp: goto 7772`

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

### Step 636: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 637: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cell door is wooden and about 4' high, with a slot in the bottom to pass
food underneath to the prisoner.

<<20>>
```

</details>

### Step 638: `Harnessimp: goto 7773`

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

### Step 639: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 640: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is thick, made from a knotted and twisted greyish wood.

<<20>>
```

</details>

### Step 641: `Harnessimp: goto 7774`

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

### Step 642: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 643: `Harnessimp: look doors`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The doors are formed from a silvery substance that feels very hard yet almost
slippery to the touch.  They are covered in images in bas-relief, depicting
scenes of combat between humans and strange tentacle-mouthed humanoids.

<<20>>
```

</details>

### Step 644: `Harnessimp: look weapons`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Massive pole arms, spears, mighty swords, all kinds of death-dealing devices.

<<20>>
```

</details>

### Step 645: `Harnessimp: look armor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The suits of armor are very intricately and ornately fashioned splint mail.

<<20>>
```

</details>

### Step 646: `Harnessimp: goto 7775`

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

### Step 647: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 648: `Harnessimp: look arch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The archway is shrouded in a strange black mist that obscures your vision.

<<20>>
```

</details>

### Step 649: `Harnessimp: look weapons`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Massive pole arms, spears, mighty swords, all kinds of death-dealing devices.

<<20>>
```

</details>

### Step 650: `Harnessimp: look armor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The suits of armor are very intricately and ornately fashioned splint mail.

<<20>>
```

</details>

### Step 651: `Harnessimp: goto 7776`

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

### Step 652: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 653: `Harnessimp: look arch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The archway is shrouded in a strange black mist that obscures your vision.

<<20>>
```

</details>

### Step 654: `Harnessimp: goto 7777`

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

### Step 655: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 656: `Harnessimp: look hole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The holes have passed countless amounts of blood down below the altar.

<<20>>
```

</details>

### Step 657: `Harnessimp: look blood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stains of blood run down off the altar towards your feet, oozing quietly.

<<20>>
```

</details>

### Step 658: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The altar is a huge sacrificial altar covered in bloodstains.

<<20>>
```

</details>

### Step 659: `Harnessimp: goto 7778`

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

### Step 660: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 661: `Harnessimp: look field`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The field pulses and feeds on the blood dripping from above.

A tangible wave of hatred washes over you, striking fear into your very soul.

<<20>>
```

</details>

### Step 662: `Harnessimp: look blood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The blood drips from above your head and falls through the field...

<<20>>
```

</details>

### Step 663: `Harnessimp: rngstat`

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

### Step 664: `Harnessimp: rngseed 9009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9009.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 665: `Harnessimp: goto 9203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Mountainside Tombs [Room 9203]
  There are a few stone heaps here and there, the tombs of those who did not
last the arduous journey up the mountain.  Curiously you notice a few
uncovered bodies which don't seem to have died of exhaustion.  The path curves
east around the mountain.
A vendor is willing to sell you elixirs.
A mountain climber is making the same trek that you are.

<<20>>
```

</details>

### Step 666: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 667: `Harnessimp: look bodies`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look as if their necks have been broken and their flesh, chewed.

<<20>>
```

</details>

### Step 668: `Harnessimp: look heaps`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You are sure glad that YOU aren't under one of those piles!
Many of the tombstones have the same name on them, 'Raff'.  He must come
here a lot.

<<20>>
```

</details>

### Step 669: `Harnessimp: goto 9227`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Earth Chamber [Room 9227]
  This is the abode of the Earth Ruler.  He decides about earthquakes,
landslides, and avalanches.  The Earth Ruler sits upon a huge marble throne
carved into the wall.
A dust cloud blowing by makes you sneeze.
A small rock.
A small rock.
(White Aura) The Ruler of the earth elementals.

<<20>>
```

</details>

### Step 670: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 671: `Harnessimp: look marble`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ruler notices your stare, and doesn't like it one bit!  The whole
earth seems to shake with his emotion.

<<20>>
```

</details>

### Step 672: `Harnessimp: goto 9258`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Floating in Air [Room 9258]
  You look down and see the ground 100 feet below you.  The wind whispering
in your ear seems to reassure you that this is fine. There is a portal
hanging in midair here. It is to the east.  You can float south or west
if you'd like.
A small eddie current swirls junk around here.

<<20>>
```

</details>

### Step 673: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 674: `Harnessimp: look portal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Through the portal you see a tunnel.

<<20>>
```

</details>

### Step 675: `Harnessimp: goto 9259`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Windy Tunnel [Room 9259]
  A tunnel leads east.  To the west you can enter a portal. The wind in
this tunnel is quite fierce, it seems as if it's forced.
A dust cloud blowing by makes you sneeze.
A small eddie current swirls junk around here.

<<20>>
```

</details>

### Step 676: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 677: `Harnessimp: look portal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Through the portal you see nothing but sky.

<<20>>
```

</details>

### Step 678: `Harnessimp: goto 9260`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Air Chamber [Room 9260]
  Tiny tornadoes come and go and dance along the ground here.  At the back
of the chamber you notice a huge throne made of swirling clouds.
A tunnel leads west.
A small eddie current swirls junk around here.
A small eddie current swirls junk around here.
A large elemental.
(White Aura) The Ruler of the air elementals.

<<20>>
```

</details>

### Step 679: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 680: `Harnessimp: look throne`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Although the cloud throne appears solid enough to sit on, I wouldn't try
it if I were you!

<<20>>
```

</details>

### Step 681: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 229, port 229.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 682: `Harnessimp: rngseed 9010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9010.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 683: `Harnessimp: goto 2002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North/south tunnel [Room 2002]
  This part of the catacombs looked roughly hewn and man-made. There is
a large cross painted on the floor of the tunnel.To the south it seems
maybe a bit lighter for some odd reason.  To the north a ray of light
comes in from a hole in the ceiling.
A spelunker knows his way around these tunnels.

<<20>>
```

</details>

### Step 684: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 685: `Harnessimp: look cross`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The cross is a Templar's cross. It seems to have had a fresh coat of
paint recently.
<<20>>
```

</details>

### Step 686: `Harnessimp: goto 2013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Administration room [Room 2013]
  The elders gather here to discuss training strategies and count their
loot.  You notice papers which look like important secret documents
lying around. An escape passage leads west.

<<20>>
```

</details>

### Step 687: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 688: `Harnessimp: look papers`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It seems that the loot comes from raids on the towns in the surrounding
areas above ground.  From the documents it seems that the pages and
trainees are kidnapped from the villages too!

<<20>>
```

</details>

### Step 689: `Harnessimp: goto 2018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
High officer's room [Room 2018]
  First thing you notice in this room is the pleasant aroma of cedar.  All
the paneling in the room is made of fine cedar.  A painting of an
elegant knight hangs on the wall.
A templar officer keeps an eye on things here.

<<20>>
```

</details>

### Step 690: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 691: `Harnessimp: look painting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Something oddly familiar about the knight.  He carries a glowing sword
with a silvery blade.

<<20>>
```

</details>

### Step 692: `Harnessimp: goto 2043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Waterfall of mist [Room 2043]
  River of hot mist pour down in a cascade from a hole in the cavern.  It
falls like water down from the heights like a waterfall and creates
beautiful swirls.  It causes a hot wind to flow west.
(Translucent) (White Aura) Some mist swirls about you here ... it seems ALIVE!
(Translucent) (White Aura) Some mist swirls about you here ... it seems ALIVE!
(Translucent) (White Aura) Some mist swirls about you here ... it seems ALIVE!

<<20>>
```

</details>

### Step 693: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 694: `Harnessimp: look hole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hole is much too high up for you to reach.

<<20>>
```

</details>

### Step 695: `Harnessimp: goto 2046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Curators place [Room 2046]
  The undertaker, the historian and the curator used to be here. Now they
too have joined the legions of the undead.  From the looks of the place
they seem to have starved to death.  Rickety stairs head down into a
sort of basement.

<<20>>
```

</details>

### Step 696: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 697: `Harnessimp: look stairs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Surprisingly the stairs look sturdy enough.

<<20>>
```

</details>

### Step 698: `Harnessimp: rngstat`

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

### Step 699: `Harnessimp: rngseed 9011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 700: `Harnessimp: goto 3405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Inside the Chapel [Room 3405]
  You are in a small, dark chapel.  The dark brown glass in the tiny windows
do not let much light through.  A few rows of worn wooden benches stand here.
     A pewter candlestick is standing here.
(White Aura) A priest of God stands here solemnly speaking words of praise.

<<20>>
```

</details>

### Step 701: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 702: `Harnessimp: look benches`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The benches are not of the comfortable kind.

<<20>>
```

</details>

### Step 703: `Harnessimp: look glass`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The windows must be meant to be dark.  At least they are completely clean.

<<20>>
```

</details>

### Step 704: `Harnessimp: goto 3409`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The Acolyte's Bedroom [Room 3409]
  This is why you were not welcomed at the entrance by the tomb's faithful
servants ... blood and gore is ankle deep in here.
Oh NO! the door shut behind you!  It's a trap!
A bloodied corpse of an acolyte is lying here ...
A bloodied corpse of an acolyte is lying here ...
A bloodied corpse of an acolyte is lying here ...
A ghoul is here staring at you hungrily.
An undead zombie sits here munching on something ...
An undead zombie sits here munching on something ...
An undead zombie sits here munching on something ...

<<20>>
```

</details>

### Step 705: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 706: `Harnessimp: look corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Mauled and torn apart ... throats were ripped out and guts spilled on the
floor ... you slip and land, planting yourself firmly in the slick wetness
and splattering yourself with offal.

<<20>>
```

</details>

### Step 707: `Harnessimp: goto 3412`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Grand Hall of Kings [Room 3412]
  You are at the west end of the Grand Hall of Kings.  There is a doorway to the
south with something strange written above it.  Also on the floor are dried
blood stains, but their color seems a little wrong.

<<20>>
```

</details>

### Step 708: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 709: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Above the door is some strange writing!  It is worn with age, but it refers
to an ancient ruler named 'Shohan'.

<<20>>
```

</details>

### Step 710: `Harnessimp: look stain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
That's odd ... they seem a little GREEN.

<<20>>
```

</details>

### Step 711: `Harnessimp: goto 3414`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Tomb of Shohan [Room 3414]
  Once beautiful, this place has been turned into a slaughterhouse by the hands
of evil beings ... even more blood and dead, rotting flesh.  This place looks
like the feeding grounds of beasts and monsters.  The overturned sarcophagus
of the once powerful King Shohan lies here.  A door leads to the north and a
doorway has been hewn to the east.
An undead zombie sits here munching on something ...
An undead zombie sits here munching on something ...
An undead zombie sits here munching on something ...
An undead zombie sits here munching on something ...

<<20>>
```

</details>

### Step 712: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 713: `Harnessimp: look coffin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Now destroyed ... there is writing on it: 'All hail the new king; we serve
the Roch'tar, the Undying One!  Those who decline his worship shall be
slaughtered!'

<<20>>
```

</details>

### Step 714: `Harnessimp: goto 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Entrance to the Lower Chambers [Room 3416]
  You can tell that this area wasn't a part of the original construction.
The walls have been hewn by a mighty force look as though they were CLAWED.
The passage slopes upward here and also continues to the north.

<<20>>
```

</details>

### Step 715: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 716: `Harnessimp: look walls`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Something BIG must have done this job!  There are traces of BLOOD in the
claw marks.

<<20>>
```

</details>

### Step 717: `Harnessimp: goto 3418`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Shrine of Cristis [Room 3418]
  Different than the rest, this place has not been desecrated.  An altar still
stands here and the walls show scenes from the life of Cristis the Kind,
a ruler of the outlying regions west of Midgaard.  There is a stone staircase
leading down.  The Ghost of Cristis the Kind stands here.
A rock slug is slowly creeping along, leaving a slime trail behind it.

<<20>>
```

</details>

### Step 718: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 719: `Harnessimp: look ghost`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text
His rest has been disturbed by evil creatures who have invaded his domain
and grave.  He holds up a parchment for you to read:

     Hello stranger and last hope for Midgaard and this tomb!
   This is a plea for aid by a man long since dead from this Earth.
     The forces of evil have taken control of this tomb and the
   Kings of old need your aid to free us and deliver us to peace
   once again.  I think that I alone have been able to appear and
   communicate with the mortal world.
     Roch'tar, the reincarnate Vampire, now rules these tombs.
   You must find and defeat him and his minions!
     May God bless you on your Quest!

<<20>>
```

</details>

### Step 720: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It stands 2 feet high with the remnants of candle-wax on top.  There is
an inscription on the side:  'Praise the almighty Cristis the bringer of
good and justice to the world.  He who fought the evilest finally is at
peace.  May the Gods remember him forever ...'

<<20>>
```

</details>

### Step 721: `Harnessimp: goto 3421`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Entrance Chamber to the Grand Hall of Kings [Room 3421]
  Whoever built this place must have been very rich indeed!  Though you did
enter through a rather small door this place has enough room to hold several
score of people.  The floor has a beautifully woven carpet, and the walls are
covered in finely crafted tapestries. You can tell that these things must have
been worth much but they have not lasted well throughout the ages.  Massive
doors lead off to the south and a large stone staircase leads up.

<<20>>
```

</details>

### Step 722: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 723: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
'Beware here all of man, because past here lies only death.'

    Insho'rkthon brsskra-lehsn Roch'tar

Beneath, there are two criss-crossing scratchmarks in an X formation that
look like someone (or something) raked their claws across the wood.

<<20>>
```

</details>

### Step 724: `Harnessimp: look oak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
They're HUGE!  They are at least 12 feet tall and about 10 feet wide.
If not for one thing they would be perfectly preserved.  There appears
to be some letters crudely scratched into the wood.

<<20>>
```

</details>

### Step 725: `Harnessimp: look staircase`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Though quite cracked they do look very stable.

<<20>>
```

</details>

### Step 726: `Harnessimp: look tapestry`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The tapestries were woven into beautiful and exciting scenes of battles
long ago.  One on the left your shows the historic battle between Jubal the
Benevolent and Hroth Kragen's forces that eventually Jubal's army won (of
course).

<<20>>
```

</details>

### Step 727: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's rather small and looks quite heavy but maybe with some kind of leverage
you could move it.  It has a queerly shaped hole that looks big enough
for an equally queerly shaped pole to fit inside.  If only you had it!

<<20>>
```

</details>

### Step 728: `Harnessimp: goto 3448`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Lower Chambers and Tombs of the Undead [Room 3448]
  This room has been totally hollowed out and smoothed, and a pit has been
drilled in the center of the floor.  There are extensive gruesome paintings
of beasts and monsters terrorizing the countryside; vampires sucking the
blood of beasts and humans alike.
A half-decomposed body is lying in the corner here.

<<20>>
```

</details>

### Step 729: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 730: `Harnessimp: look painting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There is a tiny painting of a vault in this mural ... and it seems to be a
reflected picture of the vault ... the word in tiny print is 'rathcor'.

<<20>>
```

</details>

### Step 731: `Harnessimp: goto 3465`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Gilded Hallway [Room 3465]
  Wow!  Although this hallway is quite filthy and dusty, it is noticeably
different than the rest of the catacombs ... but you don't feel safe yet.
The walls faintly show ancient detailed etchings in gold and silver of
ancient rituals ... not all of which seem pleasant.  The hallway continues
north into the catacombs and further south as long as you can see.
(Hide) A nightgaunt is standing here

<<20>>
```

</details>

### Step 732: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 733: `Harnessimp: look etchings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Beautiful yet disturbing, they urge you to move onward.

<<20>>
```

</details>

### Step 734: `Harnessimp: goto 3466`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Gilded Hallway [Room 3466]
  Ancient etchings and writing in intricate gold and silver designs fill these
walls.  You are tempted to linger and examine them closely.  Your light source
flickers off the walls showing you exits north and south.
A Mi-Go is crawling here.

<<20>>
```

</details>

### Step 735: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 736: `Harnessimp: look etchings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Beautiful yet disturbing, they urge you to move onward.

<<20>>
```

</details>

### Step 737: `Harnessimp: goto 3467`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Gilded Hallway [Room 3467]
  Ancient etchings and writing in intricate gold and silver designs fill these
walls.  You are tempted to linger and examine them closely.  Your light source
flickers off the walls showing you exits north and south.

<<20>>
```

</details>

### Step 738: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 739: `Harnessimp: look etchings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Beautiful yet disturbing, they urge you to move onward.

<<20>>
```

</details>

### Step 740: `Harnessimp: goto 3468`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Gilded Hallway [Room 3468]
  Ancient etchings and writing in intricate gold and silver designs fill these
walls.  You are tempted to linger and examine them closely.  Your light source
flickers off the walls showing you exits north and south.
(Hide) The spectral wife of the etcher is very faintly floating here.
The mad etcher is sitting here babbling to himself and working on the wall.

<<20>>
```

</details>

### Step 741: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 742: `Harnessimp: look etchings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Beautiful yet disturbing, they urge you to move onward.

<<20>>
```

</details>

### Step 743: `Harnessimp: goto 3469`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Gilded Hallway [Room 3469]
  Ancient etchings and writing in intricate gold and silver designs fill these
walls.  You are tempted to linger and examine them closely.  Your light source
flickers off the walls showing you exits north.

<<20>>
```

</details>

### Step 744: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 745: `Harnessimp: look etchings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Beautiful yet disturbing, they urge you to move onward.

<<20>>
```

</details>

### Step 746: `Harnessimp: goto 3470`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A Secret Passageway [Room 3470]
  A secret passage!  You wonder where it may lead!

<<20>>
```

</details>

### Step 747: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 748: `Harnessimp: look east`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door closed on you so softly that you didn't even notice!

<<20>>
```

</details>

### Step 749: `Harnessimp: rngstat`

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

### Step 750: `Harnessimp: rngseed 9012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 751: `Harnessimp: goto 6601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Dwarven Drop Off [Room 6601]
  This is where the dwarven mommies and daddies come to drop off their
annoying little brats.  You have the urge to leave.  There is a sign here.

<<20>>
```

</details>

### Step 752: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 753: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is an area for newbies, so have fun.  -- Sandman

<<20>>
```

</details>

### Step 754: `Harnessimp: goto 6624`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
End of the Mini-Maze [Room 6624]
  You stand at the end of your journey.  There is a big sign here and you had
better read it!
An armed guard stands here looking lost.

<<20>>
```

</details>

### Step 755: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 756: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
If you are not level 6 or above, then don't go south!!!!  It is a dangerous
area, but congrats for getting this far - Sandman

<<20>>
```

</details>

### Step 757: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 332, port 332.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 758: `Harnessimp: rngseed 9013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9013.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 759: `Harnessimp: goto 2201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Tower Gates [Room 2201]
  You are at the entrance to a tall tower.  Lightning flashes periodically and
it is raining.  You think it might be a good idea to turn back into the grove.
A dragon hatchling is here, chewing on a bone.

<<20>>
```

</details>

### Step 760: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 761: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The gate is tall and secure.  Whoever built it values privacy.

<<20>>
```

</details>

### Step 762: `Harnessimp: goto 2202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Foyer [Room 2202]
  This is the entrance to the Tower.  The hallway continues to the north,
leading towards a staircase.  You notice a grim painting on the wall,  and
quickly look away.
A dragon hatchling is here, chewing on a bone.

<<20>>
```

</details>

### Step 763: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 764: `Harnessimp: look painting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This painting depicts the grisly death of a foolish human.  You hope you do
not share his fate.

<<20>>
```

</details>

### Step 765: `Harnessimp: goto 2204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Hallway [Room 2204]
  You trudge down the hallway.  You notice doors to the east and west.
The Draconian is standing here.
The Draconian is standing here.
The Draconian is standing here.

<<20>>
```

</details>

### Step 766: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 767: `Harnessimp: look inscription`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It says "STORAGE"

<<20>>
```

</details>

### Step 768: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sign says "NURSERY" in bold letters.

<<20>>
```

</details>

### Step 769: `Harnessimp: goto 2206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Storage Room [Room 2206]
  This room is covered with dust, it looks as if no one has been here in ages.
A dragon hatchling is here, chewing on a bone.

<<20>>
```

</details>

### Step 770: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 771: `Harnessimp: look dust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
As you look closely at the dust, you notice the outline of a trapdoor!

<<20>>
```

</details>

### Step 772: `Harnessimp: goto 2207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
End of the Hallway [Room 2207]
  You have finally reached the end of the hallway.  A huge staircase leads up.
You see a sign at the base of the staircase.
A Human slave is here, hard at work.
A dragon hatchling is here, chewing on a bone.

<<20>>
```

</details>

### Step 773: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 774: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The sign reads:
    This area is kind of tough.  You probably shouldn't go up these stairs
    alone if you are under 18th level, or at all if you under 14th level.
    Have fun! -- Wench

<<20>>
```

</details>

### Step 775: `Harnessimp: goto 2222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Crypt Ends [Room 2222]
  You have come to the end of the Crypt.  It seems deserted.  There is a
strange coffin lying against the wall.
The lord of this crypt is here.

<<20>>
```

</details>

### Step 776: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 777: `Harnessimp: look coffin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A coffin lies a against the east wall.  It is closed.

<<20>>
```

</details>

### Step 778: `Harnessimp: goto 2229`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Great Hall Ends. [Room 2229]
  You have come to the end of the great hall.  You see before you a huge
golden door, it must be at least twenty feet tall!  It has beautiful etchings
of dragons.  You see a sign on the door.

<<20>>
```

</details>

### Step 779: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 780: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Congratulations on making it this far!  Watch out, it gets a little
    nasty here... :) - Wench

<<20>>
```

</details>

### Step 781: `Harnessimp: goto 2239`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Clearing [Room 2239]
  You stand out in a clearing.  Mountains are all around you.  There is a
well in the middle of the clearing.  Lying against the well is a sign.  A
path leads up the mountain.  The small opening is back to the north.
A dragon hatchling is here, chewing on a bone.

<<20>>
```

</details>

### Step 782: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 783: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The sign reads:
         This is a bottomless pit cleverly disguised as a well.  People have
fallen in and never been heard from again.  Trust me, you don't want to go
down there.
                        The All Powerful Well Keeper

<<20>>
```

</details>

### Step 784: `Harnessimp: look well`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You peer over the side of the well.  It looks VERY, VERY deep.  It appears
to be ENDLESS.

<<20>>
```

</details>

### Step 785: `Harnessimp: goto 2243`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The top of the mountain [Room 2243]
  You are standing at the top of the mountain.  It feels more like the top of
the world.  To your north lies a huge platinum door.  You hear very pronounced
grumbling from behind the doors.  It sounds like something huge and hungry.
But if you don't have the key you don't have to worry because you can't get in.
If you do have the key I would suggest not going in.  Some believe the Five
Headed dragon Tiamat was imprisoned here by the gods.  But who believes in
fairy tales.  Well, if you're scared, you can always go down the mountain.

<<20>>
```

</details>

### Step 786: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 787: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
A huge platinum door separates you from harm
<<20>>
```

</details>

### Step 788: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 664, port 664.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 789: `Harnessimp: rngseed 9014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 790: `Harnessimp: goto 8632`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Large Dance Hall [Room 8632]
  You are inside a large dance hall with a very polished, very slippery wooden
floor.  You see three long lines of dancers, alternating men and women, in
some sort of progressive country dance.  Two fiddlers, a flautist, and a
harpsichord player provide the music.  You hear scattered screams of joy
from the dancers.
You may recall now if you like.
     A white handkerchief is here.

<<20>>
```

</details>

### Step 791: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 792: `Harnessimp: look dancer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The dancers have been here all night and intend to dance until dawn.

<<20>>
```

</details>

### Step 793: `Harnessimp: goto 8636`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Road by a Pond [Room 8636]
  You are passing by a large pond, almost a small lake.  You notice a small
wooden shack by the side of the road.
You may recall now if you like.

<<20>>
```

</details>

### Step 794: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 795: `Harnessimp: look shack`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The shack looks hand-made by an amateur.

<<20>>
```

</details>

### Step 796: `Harnessimp: rngstat`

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

### Step 797: `Harnessimp: rngseed 9015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9015.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 798: `Harnessimp: goto 5100`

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

### Step 799: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 800: `Harnessimp: look hole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A small hole that looks to have been sealed at one time.

<<20>>
```

</details>

### Step 801: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A large adamantite gate with giant spider shaped emblems stands here.

<<20>>
```

</details>

### Step 802: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 341, port 341.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 803: `Harnessimp: rngseed 9016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9016.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 804: `Harnessimp: goto 5254`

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

### Step 805: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 806: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This extension to Thalos, along with the dwarf forest, is made by Hatchet for
any Merc Mud.
copyright 1992

<<20>>
```

</details>

### Step 807: `Harnessimp: goto 5268`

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

### Step 808: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 809: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Something is strange about these skeletons.  Upon further investigation, these
skeletons appear illusionary.

<<20>>
```

</details>

### Step 810: `Harnessimp: goto 5269`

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

### Step 811: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 812: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Something is strange about these skeletons.  Upon further investigation, these
skeletons appear illusionary.

<<20>>
```

</details>

### Step 813: `Harnessimp: look writings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This cave along with the valley and dwarf forest is made by Hatchet for any
Merc Mud.
copyright 1992

<<20>>
```

</details>

### Step 814: `Harnessimp: goto 5270`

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

### Step 815: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 816: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Something is strange about these skeletons.  Upon further investigation, these
skeletons appear illusionary.  In fact, through the skeletons, you see a
secret door!!

<<20>>
```

</details>

### Step 817: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 352, port 352.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 818: `Harnessimp: rngseed 9017`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9017.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 819: `Harnessimp: goto 6506`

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

### Step 820: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 821: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They hang over the road in the most ominous of ways.

<<20>>
```

</details>

### Step 822: `Harnessimp: goto 6522`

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

### Step 823: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 824: `Harnessimp: look poster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
There is a wall poster of a nude Minne Pearl.

<<20>>
```

</details>

### Step 825: `Harnessimp: goto 6526`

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

### Step 826: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 827: `Harnessimp: look floor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
After blowing all the dust off the floor, you notice a trapdoor!

<<20>>
```

</details>

### Step 828: `Harnessimp: rngstat`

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

### Step 829: `Harnessimp: rngseed 9018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 830: `Harnessimp: goto 9141`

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

### Step 831: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 832: `Harnessimp: look picture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The picture is in on the east wall.  It is very complex in detail, and you
almost see people walking around the temple in the picture.

<<20>>
```

</details>

### Step 833: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 410, port 410.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 834: `Harnessimp: rngseed 9021`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9021.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 835: `Harnessimp: goto 1504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Dusty Path [Room 1504]
  You are on a dusty path on the far side of the village.  Houses are to the
north and south, while the path continues east.  There is a sign here.

<<20>>
```

</details>

### Step 836: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 837: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Warning:  The area to the east was written mostly by Vougon
                    (giggle)    - Sandman

<<20>>
```

</details>

### Step 838: `Harnessimp: goto 1517`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Path by a Stream [Room 1517]
  You are on a small path leading north and west, that is surrounded on the
other two sides by a small stream.  The water looks mighty cold.

<<20>>
```

</details>

### Step 839: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 840: `Harnessimp: look stream`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stream is pretty small, but it looks too cold to swim.

<<20>>
```

</details>

### Step 841: `Harnessimp: goto 1518`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Path by a Stream [Room 1518]
  You are on a small east-west path.  The path shows new grass, as if it
has stopped being used sometime in the recent past.  A river is to the south,
and a small hut is to the west.

<<20>>
```

</details>

### Step 842: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 843: `Harnessimp: look hut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hut looks well built, but it seems to have taken some damage.

<<20>>
```

</details>

### Step 844: `Harnessimp: look stream`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stream is pretty small, but it looks too cold to swim.

<<20>>
```

</details>

### Step 845: `Harnessimp: goto 1519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Small Hut [Room 1519]
  The hut is a mess!  Blood has stained the grass walls into a dark rich
crimson color.  Torn clothes and trash lie all around, and you think you
see a skeleton in the corner.
A gnome guard stands here guarding something.

<<20>>
```

</details>

### Step 846: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 847: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The skeleton still has a little flesh clinging to it and it is definitely
humanoid.  The skull has been cracked open, but it is otherwise undamaged,
except by time.

<<20>>
```

</details>

### Step 848: `Harnessimp: goto 1526`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Dusty Path [Room 1526]
  You are on a well traveled path that leads in many directions.  To the north
is a large house, and to the west is a fortress.

<<20>>
```

</details>

### Step 849: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 850: `Harnessimp: look fortress`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The fortress is a large gnome stronghold to defend the city.

<<20>>
```

</details>

### Step 851: `Harnessimp: goto 1538`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Torture Chamber [Room 1538]
  This is a room that was once used to extract lies out of helpless victims.
The machines look unused, but could still work.

<<20>>
```

</details>

### Step 852: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 853: `Harnessimp: look machine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The machine consists of a large rack with winches on each end.  You can
almost feel them pulling your arms out of their sockets.

<<20>>
```

</details>

### Step 854: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 440, port 440.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 855: `Harnessimp: rngseed 9022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 856: `Harnessimp: goto 3606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3606]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  An old tomb is here.
A dusty skeleton lies here.

<<20>>
```

</details>

### Step 857: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 858: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 859: `Harnessimp: goto 3608`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3608]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and west.  An old tomb is here.

<<20>>
```

</details>

### Step 860: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 861: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 862: `Harnessimp: goto 3610`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3610]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads east and south.  An old tomb is here.

<<20>>
```

</details>

### Step 863: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 864: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 865: `Harnessimp: goto 3614`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3614]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads south and west.  An old tomb is here.

<<20>>
```

</details>

### Step 866: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 867: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 868: `Harnessimp: goto 3616`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3616]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and south.  An old tomb is here.

<<20>>
```

</details>

### Step 869: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 870: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 871: `Harnessimp: goto 3618`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3618]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and east.  An old tomb is here.

<<20>>
```

</details>

### Step 872: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 873: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 874: `Harnessimp: goto 3638`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3638]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and west.  An old tomb is here.
A rotting zombie is staggering towards you with outstretched hands.

<<20>>
```

</details>

### Step 875: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 876: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 877: `Harnessimp: goto 3640`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3640]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and south.  An old tomb is here.
A dusty skeleton lies here.

<<20>>
```

</details>

### Step 878: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 879: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 880: `Harnessimp: goto 3642`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3642]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads east and south.  An old tomb is here.

<<20>>
```

</details>

### Step 881: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 882: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 883: `Harnessimp: goto 3644`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3644]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and west.  An old tomb is here.
A rotting zombie is staggering towards you with outstretched hands.

<<20>>
```

</details>

### Step 884: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 885: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 886: `Harnessimp: goto 3646`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3646]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads south and west.  An old tomb is here.

<<20>>
```

</details>

### Step 887: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 888: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 889: `Harnessimp: goto 3648`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3648]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads north and east.  An old tomb is here.

<<20>>
```

</details>

### Step 890: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 891: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 892: `Harnessimp: goto 3650`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Gravel Path on the Graveyard [Room 3650]
  You are on a gravel path winding its way between dark evergreen trees on
the graveyard.  The path leads south and west.  An old tomb is here.

<<20>>
```

</details>

### Step 893: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 894: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a large rectangular slab of dark grey stone that has been placed face
up in the ground.  The name has been erased by the ravages of time.

<<20>>
```

</details>

### Step 895: `Harnessimp: rngstat`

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

### Step 896: `Harnessimp: rngseed 9023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 897: `Harnessimp: goto 8903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A clearing in the woods [Room 8903]
  You are standing in a clearing in the light woods. Somehow, this place
seems powerfully DIFFERENT from the rest of the forest, as if something is
severely strained in the fabric of reality here.  There is a small tablet
on one of the trees.
A small bunny is here, poking from bush to bush.
A small bunny is here, poking from bush to bush.

<<20>>
```

</details>

### Step 898: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 899: `Harnessimp: look tablet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This zone has been populated by Merc.  1993

<<20>>
```

</details>

### Step 900: `Harnessimp: goto 8906`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The holy grove [Room 8906]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of joy and calm seeping through You, as if great
burdens have been lifted from Your shoulders. To the south, You glimpse an open
area through the trees, while paths lead away north and west.
A small snake slithers between the grass.
A deer is here, staring back at you.

<<20>>
```

</details>

### Step 901: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 902: `Harnessimp: look mansion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The mansion is a sprawling, two-story affair with three wings, where the top
of one wing serves as balcony. The walls look as marble would do, if marble
changed color slowly, continuously, through the entire spectrum. There are
large windows all over the house.

<<20>>
```

</details>

### Step 903: `Harnessimp: goto 8907`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 8907]
  You are standing amidst the tall, majestic trees in the southern end of the
holy grove. Paths lead north and east. To the east, You can see a wide, open
field, sloping gently down towards a bright, glittering lake. Somehow, here
you feel an inexplicable happiness, as if the world's troubles no longer
really matter to you.

<<20>>
```

</details>

### Step 904: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 905: `Harnessimp: look mansion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The mansion is a sprawling, two-story affair with three wings, where the top
of one wing serves as balcony. The walls look as marble would do, if marble
changed color slowly, continuously, through the entire spectrum. There are
large windows all over the house.

<<20>>
```

</details>

### Step 906: `Harnessimp: goto 8908`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The sunny field [Room 8908]
  You are standing in the middle of a wide, summery, sunlit field. There is a
fragrance of spring in the air, a sound of summer and a feeling of eternal
Saturday afternoon. To the south is a clear, sparkling lake, and to the north
and west is the holy grove. In the wood's edge, to the east, is a stately man-
sion, shimmering softly through the colors of the rainbow. You feel as if You
could spend the rest of your life here, lying on your back and looking at the
patterns of the clouds as they gently drift across the sky.

<<20>>
```

</details>

### Step 907: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 908: `Harnessimp: look mansion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The mansion is a sprawling, two-story affair with three wings, where the top
of one wing serves as balcony. The walls look as marble would do, if marble
changed color slowly, continuously, through the entire spectrum. There are
large windows all over the house. There is a terrace in front of the house,
next to the low wing, which is almost completely windows.

<<20>>
```

</details>

### Step 909: `Harnessimp: goto 8909`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The croquet lawn [Room 8909]
  You are standing on a immaculately manicured green lawn, the kind you only
get after 200 years of meticulous work. There is a winding stone path leading
from the wood's edge to the north, to the softly shimmering, rainbow-colored
mansion to the south. This place enjoys a perpetual cool, sunny summers after-
noon.

<<20>>
```

</details>

### Step 910: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 911: `Harnessimp: look mansion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The mansion is a sprawling, two-story affair with three wings, where the top
of one wing serves as balcony. The walls look as marble would do, if marble
changed color slowly, continuously, through the entire spectrum. There are
large windows all over the house.

<<20>>
```

</details>

### Step 912: `Harnessimp: goto 8910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foyer [Room 8910]
  You are standing in the foyer of Dragon's mansion. The wide double door to
the croquet lawn is to the north, flanked by large windows. The walls are
panelled in oak and hung with strange paintings.  There is door in the south
wall.

<<20>>
```

</details>

### Step 913: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 914: `Harnessimp: look painting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
They are strange indeed, works of breathtaking precision depicting obviously
impossible motifs, like a sky filled with headless men, all dressed in some
black costume (including hats), or a lady standing, blue from the waist up, or
some pieces of plankwood that seems to be melting away like snow, or a night
sky with a dove-shaped hole of bright day sky in the middle.

<<20>>
```

</details>

### Step 915: `Harnessimp: goto 8918`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The dining hall [Room 8918]
  This is Dragons' dining hall. There is a large long solid oak table,
seating at least 24, with heavy, wooden chairs to match. The oak panel walls
are filled with paintings. There are doors to the north and east, and to the
west there is a wide double door opening out onto the sunlit terrace.
A druid is here in meditation.

<<20>>
```

</details>

### Step 916: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 917: `Harnessimp: look painting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
There are many, many beautiful paintings of famous dragons of history and
literature. There is a big one of Smaug, a group picture of Cuspidorian Toxic
Dragons, a rather fearsome picture of Norse Chaos incarnate, a grainy black-
and-white photograph of Vorgulremik the Steel Dragon, a romantic picture of
Dalvenjah the Mindijaran and Allan the man become dragon. There are three
empty frames labeled 'The Chimerical', 'The Mythical' and 'The Hypothetical',
A panoramic picture of Strabo flying between the worlds dominate one wall,
while a dragons-eye view of Pern (with dragons in the foreground, of course)
fills another. There even are a few rare medieval renditions of the great
beast of the Revelation. Over the head of the table hangs a rather modest
portrait of a silver Dragon, sparkling with blue lightening, looking amused.

<<20>>
```

</details>

### Step 918: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 455, port 455.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 919: `Harnessimp: rngseed 9025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 920: `Harnessimp: goto 1334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A hallway [Room 1334]
  You are in a long hallway leading north and south. The walls emit a
faint magical glow which provides enough light to see by.

<<20>>
```

</details>

### Step 921: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 922: `Harnessimp: look walls`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The walls shed a warm light

<<20>>
```

</details>

### Step 923: `Harnessimp: goto 1336`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A guest bedroom [Room 1336]
  You are in a small guest bedroom. A small cot is in one corner, and a
dusty mirror on one wall, other than that the room looks quite bare, and
unused.
  The only apparent exit leads back west to the hallway.

<<20>>
```

</details>

### Step 924: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 925: `Harnessimp: look mirror`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Why, someone seems to be looking back at you from the other side!

<<20>>
```

</details>

### Step 926: `Harnessimp: goto 1341`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A culdesac [Room 1341]
  You are in a small culdesac. A window to the east is letting in moonlight
and a pleasant breeze. Through it, the surrounding country side can be seen.
  The only apparent exit leads back west to the hallway.

<<20>>
```

</details>

### Step 927: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 928: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Stretching out as far as the eye can see is a canopy of dark tree tops
which can only be the Haon-Dor-Dark Forest. A faint light in the distance
to the northeast marks what is probably the city of midgaard.

<<20>>
```

</details>

### Step 929: `Harnessimp: goto 1477`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The audience chamber [Room 1477]
  You are in a large chamber. Small bolts of energy leap from wall to wall,
crackling with power. The floor is a swirl of indeterminable colors and
patterns ever changing. Bright bursts of color seem to explode into the air
and fade again at random times. All this splendor plays about and draws
attention to a large throne in the center of the room, it seems to be cut
from a single enormous emerald.
(White Aura) The Grand Mistress of Magic is sitting here.
A large calico cat is here

<<20>>
```

</details>

### Step 930: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 931: `Harnessimp: look throne`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The giant emerald is flawless, and must be incredibly valuable.

<<20>>
```

</details>

### Step 932: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 502, port 502.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 933: `Harnessimp: rngseed 9026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 934: `Harnessimp: goto 2129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Yellow Dragon Road [Room 2129]
  There is a barred window to the north.  There appears to be a light
coming from the cracks around it.  The road extends east and west
from here.  Or you can enter "no man's land" south from here.

<<20>>
```

</details>

### Step 935: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 936: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Looking through the window, you see a gang leader plotting the demise of
the ogres.

<<20>>
```

</details>

### Step 937: `Harnessimp: rngstat`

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

### Step 938: `Harnessimp: rngseed 9028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 939: `Harnessimp: goto 2300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The dark woods [Room 2300]
  You are travelling through woods that are as dark as night. The trees above
block all light and wind. The air is stagnant and smells of death and decay.
The lack of sounds and other signs of life make your skin crawl and you feel
very much like turning back and heading for safer areas. The path leads north
into more open lands while it also leads south into the darkness of the forest.
A small sign is posted here.

<<20>>
```

</details>

### Step 940: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 941: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
[]================================[]
     |      BEWARE!      | Hope you   |
     |   Travellers are  | enjoy it!  |
     |  advised to stay  | <------->  |
     |   in groups for   |  Skurge    |
     |      safety.      | Ragnarok   |
    []================================[]

<<20>>
```

</details>

### Step 942: `Harnessimp: goto 2302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The small intersection in the forest [Room 2302]
  The forest path splits here in three directions. Small paths lead to the east,
north, and south. The trees above leave a gap which allows light to fill the
intersection. It is almost as though you are in a circle of light that
provides sanctuary in this land of darkness.
Something has been scrawled in the dirt in blood here.

<<20>>
```

</details>

### Step 943: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 944: `Harnessimp: look blood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
BeWAre tHe SwAmP oGreS......

<<20>>
```

</details>

### Step 945: `Harnessimp: goto 2316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Inside the horrid cave [Room 2316]
  The stench is overwhelming. You can hardly breathe as you enter the cave.
Looking around, you realize that some bizarre and horrible creature uses this
cave as a home. Skeletal remains lie all over. Several half-eaten corpses are
rotting away slowly in the gloomy darkness. In the back of the cave, you see a
large pile of rotting cloth, fur, and plant matter. Light and safety is
towards the west.
A slimy, gross creature is here munching on a corpse.

<<20>>
```

</details>

### Step 946: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 947: `Harnessimp: look pile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to be some sort of nest......

<<20>>
```

</details>

### Step 948: `Harnessimp: goto 2324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Blood Sea Portal [Room 2324]
  You stand on a small pedestal like altar that has been built on the shore
here. Standing here, you can look out across the sea. You can almost imagine
that you see a far away island. Dominating the altar is a small blue portal of
light. It is possible to walk south into the portal. The shore itself extends
to the north, east, and west.
There are small inscriptions on the rock at the base of the portal.

<<20>>
```

</details>

### Step 949: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 950: `Harnessimp: look portal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a swirling blue portal of light. You think you can see glimpses of
something moving on the "other side".

<<20>>
```

</details>

### Step 951: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
"Enter all ye who wish to join the Brotherhood!"

<<20>>
```

</details>

### Step 952: `Harnessimp: goto 2362`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Before the gates of Mahn-Tor [Room 2362]
  You stand at the edge of a high cliff. Directly south, set back off the
cliff's edge, you see a huge pair of gates. These gates appear to be carved
almost completely out of ice. A huge city and keep appear to be on the other
side of these gates. There is also a possibility of climbing down the cliff
face.
A minotaur guard catches you trespassing and attacks!

<<20>>
```

</details>

### Step 953: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 954: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The gates to the city are made almost completely of ice. Looking closely, you
can see intricate carvings in the gates. They appear to be of creatures that
are half man and half bull.

<<20>>
```

</details>

### Step 955: `Harnessimp: goto 2366`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The city streets of Mahn-Tor [Room 2366]
  You trudge through the snow covered streets. The street itself is made of
cobblestones and the footing is quite treacherous. To the south, you see what
appears to be a small tavern. Bright lights shine through the windows. Small
streets also lead north and east.
A small sign hangs outside the tavern.
A minotaur guard catches you trespassing and attacks!

<<20>>
```

</details>

### Step 956: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 957: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
[]=============[]
 |   The Inn   |
 |    of the   |
 |    Broken   |
 |     Horn    |
[]=============[]

<<20>>
```

</details>

### Step 958: `Harnessimp: goto 2367`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Square of Mahn-Tor [Room 2367]
  This appears to be the main square of Mahn-Tor. A huge fountain graces the
center of the square, but the extreme cold has turned it into an ice
sculpture. The water has frozen in arcs through the air. Snow and ice covers
the square and small streets lead east and west. To the north, you see
the gates to the city. You also notice a small store to the south.
A small sign hangs outside the store.
A minotaur warrior is here looking for intruders.
A minotaur citizen is here, hurrying through the icy streets.

<<20>>
```

</details>

### Step 959: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 960: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
[]=========[]
 |  Equip  |
 |   Shop  |
[]=========[]

<<20>>
```

</details>

### Step 961: `Harnessimp: goto 2372`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Gorak's Training Room [Room 2372]
  This room is full of all sorts of weapons and armours. Pieces of old targets
and practice dummies lie all around. The walls are chipped and scored from
weapon blows. This is obviously the room of an avid warrior. A red door leads
east.
(White Aura) Gorak, the Minotaur Master Warrior, is here practicing his skills.

<<20>>
```

</details>

### Step 962: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 963: `Harnessimp: look red`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 964: `Harnessimp: goto 2373`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Darkoth's Dark Study [Room 2373]
  This room is dark. It reeks of death and evil. Arcane symbols and a small
altar fill the room. Blood runs from the altar. It is evident that this room
is used for unholy purposes. A black door leads east.
(White Aura) Darkoth, the minotaur anti-paladin, stands here grinning wickedly.

<<20>>
```

</details>

### Step 965: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 966: `Harnessimp: look black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 967: `Harnessimp: goto 2374`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Tyrgoth's Inner Sanctum [Room 2374]
  Idols to the gods of good fill the room. White furniture and decorations give
the room a holy appearance. It is evident that some being of supreme goodness
lives here. A white door leads east.
(White Aura) Tyrgoth, the minotaur paladin, is here worshipping silently.

<<20>>
```

</details>

### Step 968: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 969: `Harnessimp: look white`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads out to the hall.

<<20>>
```

</details>

### Step 970: `Harnessimp: goto 2383`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Standing before the throne [Room 2383]
  You stand before the throne of Mahn-Tor. This golden throne is so huge that it
takes up almost the entire wall, stretching far above the floor. Sitting upon
it, you feel small and feeble. It is evident that this throne is more of a
decoration than anything else. Only the largest of kings could sit upon it.
The hall leads south and west into other parts of the keep.
The royal minotaur guard considers you an intruder and attacks!

<<20>>
```

</details>

### Step 971: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 972: `Harnessimp: look throne`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The golden throne is huge. It takes up the whole wall.........

<<20>>
```

</details>

### Step 973: `Harnessimp: goto 2385`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The secret hallway [Room 2385]
  You are in a small, torch lit hall. It leads from east to west. A large gold
door is to the west. To the east, you see a heavy stone door.
The elite minotaur guard sees you and attacks!
The elite minotaur guard sees you and attacks!

<<20>>
```

</details>

### Step 974: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 975: `Harnessimp: look huge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A very formidable looking door.

<<20>>
```

</details>

### Step 976: `Harnessimp: look gold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Looks like the back of a secret door of sorts.

<<20>>
```

</details>

### Step 977: `Harnessimp: goto 2386`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Entry to the Royal Chambers [Room 2386]
  You are at the entrance to the royal chambers of the keep. A plush shag rug
covers the stone floor. Large candelabras hang from the ceiling, lighting the
room. A huge fireplace warms the room. Beaded doorways lead south and east. A
huge stone door stands in the west wall.

<<20>>
```

</details>

### Step 978: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 979: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A huge stone door.......

<<20>>
```

</details>

### Step 980: `Harnessimp: goto 2388`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The guarded hall [Room 2388]
  You walk down a torch lit hallway. It has been carved out of pure stone. It is
very quiet in this hall. You notice rows of colored doors on each wall. To
your east, you see a yellow door. To your west, you see a red door. The hall
itself leads south and north.

<<20>>
```

</details>

### Step 981: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 982: `Harnessimp: look yellow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a yellow door. It has the name "Sumaron" written on it.

<<20>>
```

</details>

### Step 983: `Harnessimp: look red`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a red door. It has the name "Gorak" written on it.

<<20>>
```

</details>

### Step 984: `Harnessimp: goto 2389`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The guarded hall [Room 2389]
  You walk down a small, quiet, torch lit hallway. Doors of different colors are
in each wall. To your east, you see a maroon door. To your west, you see a
black door. The hall itself leads north and south.

<<20>>
```

</details>

### Step 985: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 986: `Harnessimp: look maroon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a maroon door here. It has the name "Amyrok" written on it.

<<20>>
```

</details>

### Step 987: `Harnessimp: look black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a black door. It has the name "Darkoth" inscribed on it.

<<20>>
```

</details>

### Step 988: `Harnessimp: goto 2390`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Sumaron's Sanctum [Room 2390]
  You enter a temple of sorts. A small altar is here and relics of many
religions lie around. It is evident that this is the room of a studying cleric.
A yellow door leads west.
(White Aura) Sumaron, master cleric of Mahn-Tor, is here looking holy.

<<20>>
```

</details>

### Step 989: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 990: `Harnessimp: look yellow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 991: `Harnessimp: goto 2391`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Amyrok's Arcane Study [Room 2391]
  This room is full of shelves which hold various spell components. The center
of the room is occupied by a huge pentagram. The entire room smells of smoke
and incense. The room is obviously used extensively by a practicing mage. A
maroon door leads west.
(White Aura) Amyrok, the minotaur archmage, is here chanting arcane spells.

<<20>>
```

</details>

### Step 992: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 993: `Harnessimp: look maroon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 994: `Harnessimp: goto 2392`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The guarded hall [Room 2392]
  You walk down a quiet hall. The stone walls here are wet with moisture.
Colored doors can be seen in the walls here. To your east, you see a green
door. To your west, you see a white door. The hall itself leads north and
south.

<<20>>
```

</details>

### Step 995: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 996: `Harnessimp: look green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a green door here. It has the name "Nasturn" written on it.

<<20>>
```

</details>

### Step 997: `Harnessimp: look white`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a white door here. It has the name "Tyrgoth" inscribed on it.

<<20>>
```

</details>

### Step 998: `Harnessimp: goto 2394`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Nasturn's Humble Abode [Room 2394]
  This room is filled with all types of natural items. Trees and plants have
been lovingly cultivated and grown by hand, in large pots. The room is like an
indoor garden. A green door leads west.
(White Aura) Nasturn, the minotaur druid, is here studying the arts of nature.

<<20>>
```

</details>

### Step 999: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1000: `Harnessimp: look green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 1001: `Harnessimp: goto 2397`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The end of the guarded hall [Room 2397]
  You are at the end of the hall. Colored doors line the walls to the north. To
your west, you see a brown door. To your east, you see a grey door. The hall
itself leads north back along the rows of doors.

<<20>>
```

</details>

### Step 1002: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1003: `Harnessimp: look grey`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a grey door here. It has the name "Dorgar" written on it.

<<20>>
```

</details>

### Step 1004: `Harnessimp: look brown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a brown door here. It has the name "Belrak" written on it.

<<20>>
```

</details>

### Step 1005: `Harnessimp: goto 2398`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Dorgar's Dismal Domicile [Room 2398]
  This room is dirty and unkempt. Odds and ends of different items lie all over.
It is apparent that some type of pack-rat lives here. It appears as though
nothing has ever entered this room and ever left again. A grey door leads west.
(Hide) Dorgar, the minotaur thief, is here hiding in the shadows.

<<20>>
```

</details>

### Step 1006: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1007: `Harnessimp: look grey`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads back to the hall.

<<20>>
```

</details>

### Step 1008: `Harnessimp: goto 2399`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Belrak's Green Room [Room 2399]
  This room is full of green. The furniture and all other items show the color
of nature. The room smells of pine and forest odors. From the items here, it
appears as though a woodsman of some sorts lives here. A brown door leads east.
(White Aura) Belrak, the minotaur ranger, looks unhappy about having visitors.

<<20>>
```

</details>

### Step 1009: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1010: `Harnessimp: look brown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it leads to the hall.

<<20>>
```

</details>

### Step 1011: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3011, port 3011.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1012: `Harnessimp: rngseed 9029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1013: `Harnessimp: goto 8301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Muddy Path [Room 8301]
  This section of the path is slowly being drowned by the nearby swamp to the
south, which is creeping slowly inland.  Several caved-in buildings sprawl
here, torn apart both by battle and the elements.

<<20>>
```

</details>

### Step 1014: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1015: `Harnessimp: look swamp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The swamp to the south even reaches as far as this point ... it makes the
ground and air about you moist and fetid.

<<20>>
```

</details>

### Step 1016: `Harnessimp: goto 8303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Marshy Forest [Room 8303]
  This area is by no means a forest, but for those who dwell in these sparse
trees it is one.  Occasionally you see a whole humanoid form floating face down
in the water, but mostly you only find pieces.  You hear a loud bellow in the
distance.  And feel fear creep into your heart.
An ogre stands here getting ready to beat in your face.
A green troll attempts to get a hold on you.
A swamp troll charges towards you.

<<20>>
```

</details>

### Step 1017: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1018: `Harnessimp: look pieces`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see severed limbs and spongy intestines.

<<20>>
```

</details>

### Step 1019: `Harnessimp: look humanoid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks mangled and shredded.  You see one large gash mark that looks
like it came from the claw of some huge beast.

<<20>>
```

</details>

### Step 1020: `Harnessimp: goto 8305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
An Oozing Bog [Room 8305]
  You stand in an oozing quagmire.  A creaking beat fills the air,
accompanied by groans and soughing of the air.  Several large winged
beasts flap over you and send chilling glares your way.  You feel out
of place, and feel that the occupants of this realm will soon
have you for a feast.
A marsh wolf sniffs the ground has followed your scent.
(Hide) A rather large python rests in a coil here.
(Hide) A monstrous snake slithers towards you, thinking 'breakfast'.
A rather small beast cringes in terror as it notices you.

<<20>>
```

</details>

### Step 1021: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1022: `Harnessimp: look beasts`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a large creature, possibly a demon, flapping heavily above you.

<<20>>
```

</details>

### Step 1023: `Harnessimp: goto 8306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
An Oozing Bog [Room 8306]
  The ground here is soft and oozing.  You feel slimy water seeping into your
boots.  Better stop and check for leeches when you get out of here.
A marsh wolf sniffs the ground has followed your scent.
There is a mean looking gnoll here.
A green troll attempts to get a hold on you.

<<20>>
```

</details>

### Step 1024: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1025: `Harnessimp: look limb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The limb looks like it is attached to a trap door in the ground.

<<20>>
```

</details>

### Step 1026: `Harnessimp: goto 8307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Swamp Thing's Lair [Room 8307]
  A horrible swamp thing resides here.  Mutilated corpses suffuse the air with
the overwhelming stench of putrid flesh.
A marsh giant stomps towards you.
A marsh wolf sniffs the ground has followed your scent.
The Swamp Thing shambles about here.  It seems hungry.
An ogre stands here getting ready to beat in your face.

<<20>>
```

</details>

### Step 1027: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1028: `Harnessimp: look corpses`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You notice a note on one of the corpses reading:  'Best ye forget the temple,
it is not for the likes of you...'

<<20>>
```

</details>

### Step 1029: `Harnessimp: goto 8308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Pool of Quick Sand [Room 8308]
  You stand by a large oozing pool of quick sand.  Luckily only a complete
klutz could not avoid it.  Dancing lights fly about you and one seems to
be taunting you towards the pool.
A marsh wolf sniffs the ground has followed your scent.
A Will-O-Wisp darts hear and there, making fun of you.
A swamp troll charges towards you.

<<20>>
```

</details>

### Step 1030: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1031: `Harnessimp: look quicksand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks deadly to the foolish.

<<20>>
```

</details>

### Step 1032: `Harnessimp: look lights`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
From the stories you have heard, you recognize them as will-o-wisps.

<<20>>
```

</details>

### Step 1033: `Harnessimp: goto 8309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Dark Pool. [Room 8309]
  You stand beside a large dark pond.  The water boils not with heat, but with
motion, as if it is alive.  A creaking beat pulses through the air, leaving
you with a cold sweat and fear in your heart.
A marsh giant stomps towards you.
A marsh wolf sniffs the ground has followed your scent.
A Marsh Hag is here.

<<20>>
```

</details>

### Step 1034: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1035: `Harnessimp: look pond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks ALIVE ...

<<20>>
```

</details>

### Step 1036: `Harnessimp: goto 8310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Gloomy Path Through the Marsh. [Room 8310]
  To the north lies a hill, shrouded in dark clouds, and to the south lies
a huge patch of vegetation.  You sense an evil presence and notice
a beast flying overhead to the south east, towards what looks to be a
huge fortress, half buried in the marsh.
A Death Slaad is standing here distraught.  He seems lost.
A Marsh Hag is here.
A huge hairy beast shambles towards you with death in his eyes.

<<20>>
```

</details>

### Step 1037: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1038: `Harnessimp: look vegetation`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks sentient.

<<20>>
```

</details>

### Step 1039: `Harnessimp: look fortress`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is surrounded by walls nearly 20 meters high.  In a tall tower on the
northeast side, a window glows blue with magical energy.

<<20>>
```

</details>

### Step 1040: `Harnessimp: look beast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks to be a demon of some foul breed.

<<20>>
```

</details>

### Step 1041: `Harnessimp: look clouds`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The clouds look dark and foreboding.

<<20>>
```

</details>

### Step 1042: `Harnessimp: goto 8312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Near Vegetation from Hell. [Room 8312]
  You stand near some of the strangest plant life you have ever seen, a mixture
of tumescent vegetables, evil-smelling fruit trees, and malignant ferns.
(Hide) A heap of garbage shambles towards you.
(Hide) A heap of garbage shambles towards you.

<<20>>
```

</details>

### Step 1043: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1044: `Harnessimp: look plant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look rather violent, and snap at you when you come near.

<<20>>
```

</details>

### Step 1045: `Harnessimp: goto 8313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
By the Monolith. [Room 8313]
  You are standing near a monolith which protrudes some 20 feet from the
marsh into the air.  Its black obsidian surface shines darkly in the
strange, almost unearthly light that enters through the clouds above.
A marsh giant stomps towards you.
A rather small beast cringes in terror as it notices you.
An ogre stands here getting ready to beat in your face.

<<20>>
```

</details>

### Step 1046: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1047: `Harnessimp: look monolith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This huge monolith resembles nothing you have ever seen before.
You have a strong feeling not to go within.

<<20>>
```

</details>

### Step 1048: `Harnessimp: goto 8314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Murky Bog. [Room 8314]
  A murky bog surrounds you.  To the east a black monolith juts forth from the
ground.  Far to the north lies a huge pool of quicksand.  Snarls can be heard
echoing as if from a great distance.

<<20>>
```

</details>

### Step 1049: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1050: `Harnessimp: look monolith`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is a huge obsidian stone block stuck in the marsh.

<<20>>
```

</details>

### Step 1051: `Harnessimp: goto 8316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Southern Lake Side. [Room 8316]
  You are floating on a calm section of blue crystal water.  You feel much more
at ease then you were before in this area.  Then a wave of fear passes over
you.  You are not alone.

<<20>>
```

</details>

### Step 1052: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1053: `Harnessimp: look north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The way to the north seems to be impassable, due to the rough water and
strange wild life.

<<20>>
```

</details>

### Step 1054: `Harnessimp: goto 8317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Beach [Room 8317]
  You are on a sandy shore.  Marsh life creeps across the surface.  To the west
lies an evil fortress.  You see figures walking along the battlements.

<<20>>
```

</details>

### Step 1055: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1056: `Harnessimp: look fortress`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is hewn of black stone and heavily fortified.

<<20>>
```

</details>

### Step 1057: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1819, port 1819.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1058: `Harnessimp: rngseed 9030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1059: `Harnessimp: goto 8016`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Threep Lane [Room 8016]
  Threep Lane continues north and south.  There is a building to the east
with a sign next to the door.

<<20>>
```

</details>

### Step 1060: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1061: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Throt and Gleep's Megger Store est. 2107

<<20>>
```

</details>

### Step 1062: `Harnessimp: goto 8026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Throt & Gleep's Megger Store [Room 8026]
  This place promises to provide everything that the citizens don't need,
with the utmost discourtesy.  Of course, something as crazy as this was
bound to succeed.  There is a door to the north with a slot next to it.
There is also a sign next to the slot.

<<20>>
```

</details>

### Step 1063: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1064: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
To open insert card.

<<20>>
```

</details>

### Step 1065: `Harnessimp: goto 8027`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Stockroom of Throt & Gleep's Megger Store [Room 8027]
  Many useless items stock the shelves of this stockroom.  A door leads
south and large vault door is to the north.
Mr. Gleep is here wanting to know what you want.

<<20>>
```

</details>

### Step 1066: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1067: `Harnessimp: look vault`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This vault seems impervious to breaking.  There is a keyhole in the lock
however.

<<20>>
```

</details>

### Step 1068: `Harnessimp: rngstat`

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

### Step 1069: `Harnessimp: rngseed 9031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1070: `Harnessimp: goto 3505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Trail to Miden'nir [Room 3505]
  You are in a light forest. A path leads south, but the passage to the
east is easy enough. To the west, smoke can be seen rising above the
treetops. The sprawl of Midgaard lies north of here.

<<20>>
```

</details>

### Step 1071: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1072: `Harnessimp: look credits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
+-------------------------------------------------+
| This area originally written for Copper II DIKU |
|   by ?                                          |
| Modifications and alterations for MERCmud DIKU  |
|   by VampLestat                        1 JAN 93 |
+-------------------------------------------------+

<<20>>
```

</details>

### Step 1073: `Harnessimp: goto 3521`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Carnage [Room 3521]
  Here, you see a gruesome sight. Blood is everywhere... on the trees and
soaked into the ground. Two carcasses lie in front of you, seeming to look
up at you. The forest is impassible to the south, but the other directions
look ok.
A monstrous wyvern slowly circles just above your head.
A monstrous wyvern slowly circles just above your head.

<<20>>
```

</details>

### Step 1074: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1075: `Harnessimp: look carcass`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The corpses looked as if they have been pierced by a large, jagged
spear. The damage these people sustained is simply amazing. Worse, the
lips on the bodies are a light shade of blue, hinting at poison in
their systems.

<<20>>
```

</details>

### Step 1076: `Harnessimp: goto 3554`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Small Alcove [Room 3554]
  A small alcove has been carved out here.  There are a bunch of twigs
and leaves thrown into a pile here, probably serving as a bed.

<<20>>
```

</details>

### Step 1077: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1078: `Harnessimp: look twigs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The twigs and leaves have all been piled together as a makeshift bed for
some small humanoid.

<<20>>
```

</details>

### Step 1079: `Harnessimp: goto 3570`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Front of the Inn [Room 3570]
  You are standing on a well-worn path which opens into a clearing.
An old, wooden building is here with smoke billowing from its
chimney. A painted sign is visible on the porch to the west. You
could go north or south around the building or leave this place and
return to the forest.

<<20>>
```

</details>

### Step 1080: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1081: `Harnessimp: look credits`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
+-------------------------------------------------+
| This zone originally written for Copper II DIKU |
|   by ?                                          |
| Modification and alterations for MERCmud DIKU   |
|   by VampLestat                        1 JAN 93 |
+-------------------------------------------------+

<<20>>
```

</details>

### Step 1082: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sign reads:
   The Woodsman

<<20>>
```

</details>

### Step 1083: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 640, port 640.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1084: `Harnessimp: rngseed 9032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1085: `Harnessimp: goto 5300`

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

### Step 1086: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1087: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This zone has been heavily modified by Kahn and Hatchet of MERC Industries
and integrated by Kahn of MERC Industries.
copyright 1993

<<20>>
```

</details>

### Step 1088: `Harnessimp: goto 5371`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The holy grove [Room 5371]
  You are standing amidst the ancient oaks and poplars in the holy grove. You
can feel a strange sensation of joy and calm seeping through You, as if great
burdens have been lifted from Your shoulders. To the south, You glimpse an open
area through the trees, while paths lead away north and west.
A druid is here in meditation.

<<20>>
```

</details>

### Step 1089: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1090: `Harnessimp: look foundation`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foundation looks like it is for a sprawling, two-story affair with three
wings.  On the ground is some building material, marble would do, if marble
changed color slowly, continuously, through the entire spectrum.  There are
also large panes of glass stacked over near one of the corners of the
foundation.

<<20>>
```

</details>

### Step 1091: `Harnessimp: goto 5372`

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

### Step 1092: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1093: `Harnessimp: look foundation`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foundation looks like it is for a sprawling, two-story affair with three
wings.  On the ground is some building material, marble would do, if marble
changed color slowly, continuously, through the entire spectrum.  There are
also large panes of glass stacked over near one of the corners of the
foundation.

<<20>>
```

</details>

### Step 1094: `Harnessimp: goto 5373`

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

### Step 1095: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1096: `Harnessimp: look dome`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foundation looks like it is for a sprawling, two-story affair with three
wings.  On the ground is some building material, marble would do, if marble
changed color slowly, continuously, through the entire spectrum.  There are
also large panes of glass stacked over near one of the corners of the
foundation.

<<20>>
```

</details>

### Step 1097: `Harnessimp: goto 5374`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The croquet lawn [Room 5374]
  You are standing on a immaculately manicured green lawn, the kind you only
get after 200 years of meticulous work. There is a winding stone path leading
from the wood's edge to the north, to the softly shimmering, rainbow-colored
dome covering construction to the south. This place enjoys a perpetual cool,
sunny summers after-noon.
A druidess peers at you.

<<20>>
```

</details>

### Step 1098: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1099: `Harnessimp: look dome`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The foundation looks like it is for a sprawling, two-story affair with three
wings.  On the ground is some building material, marble would do, if marble
changed color slowly, continuously, through the entire spectrum.  There are
also large panes of glass stacked over near one of the corners of the
foundation.

<<20>>
```

</details>

### Step 1100: `Harnessimp: goto 5379`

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

### Step 1101: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1102: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This entire world has been integrated, modified, debugged, and enhanced by
Hatchet, Kahn, and Furey of MERC Industries to be run by any MERC Mud.
1992 December 17

<<20>>
```

</details>

### Step 1103: `Harnessimp: goto 5381`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Market Square [Room 5381]
  You are standing on the market square, the Square of Midgaard.  It seems
that a large, peculiar looking statue is being built here in the middle of
the square.  Roads lead to the north and east, north to the temple square,
east is the main street.
A cityguard stands here.

<<20>>
```

</details>

### Step 1104: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1105: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
What you see is an uncompleted statue of what you think is the Midgaard
mascot.

<<20>>
```

</details>

### Step 1106: `Harnessimp: goto 5384`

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

### Step 1107: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1108: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 1109: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 1110: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 1111: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 1112: `Harnessimp: goto 5385`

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

### Step 1113: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1114: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is built from large grey rocks that have been fastened to each other with
some kind of mortar.  It is far too high to climb.

<<20>>
```

</details>

### Step 1115: `Harnessimp: look tower`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Both of the towers are built from large grey rocks that have been fastened to
each other with some kind of mortar, just like the city wall.

<<20>>
```

</details>

### Step 1116: `Harnessimp: look gate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a set of very big double doors made from hard wood.  They have been
reinforced with large iron bands to make them even more sturdy.  One of the
doors is equipped with a very big lock.

<<20>>
```

</details>

### Step 1117: `Harnessimp: look bridge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is too high up to reach but it looks as if one easily could walk across it
from one tower to the other.

<<20>>
```

</details>

### Step 1118: `Harnessimp: goto 5386`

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

### Step 1119: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1120: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The statue represents the one-eyed Odin sitting on a his throne.  He has
long, grey hair and beard and a strict look on his face.  On top of the
throne, just above his shoulders, his two ravens Hugin and Munin are sitting
and at his feet are his wolves Gere and Freke.

<<20>>
```

</details>

### Step 1121: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Even though the altar is more than ten feet long it appears to be made from a
single block of white virgin marble.

<<20>>
```

</details>

### Step 1122: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2186, port 2186.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1123: `Harnessimp: rngseed 9034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1124: `Harnessimp: goto 4002`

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

### Step 1125: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1126: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
The sign says:

        /---------------------\
        | The Mines of Moria! |
        |                     |
        | Four levels.        |
        |                     |
        | Watch for mages!    |
        |                     |
        \---------------------/
                 | |
                 | |
                 | |
                 | |
                 | |

<<20>>
```

</details>

### Step 1127: `Harnessimp: look bushes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Small crippled bushes desperately trying to grow south.

<<20>>
```

</details>

### Step 1128: `Harnessimp: goto 4010`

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

### Step 1129: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1130: `Harnessimp: look tombstone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The stone is inscribed with the unfortunate player's famous last words:

  "What are you worrying about, it is just a small harmless snake"

<<20>>
```

</details>

### Step 1131: `Harnessimp: goto 4018`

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

### Step 1132: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1133: `Harnessimp: look pile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Some of the bones are human!

<<20>>
```

</details>

### Step 1134: `Harnessimp: goto 4031`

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

### Step 1135: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1136: `Harnessimp: look cave`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Well it doesn't look nice, but it's the only way out.

<<20>>
```

</details>

### Step 1137: `Harnessimp: goto 4160`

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

### Step 1138: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1139: `Harnessimp: look inscription`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
It says:

    Year 631 after the destruction of the dwarven realm.

  We found the sword of the dwarven king, but it was guarded
by a large green dragon. All but two died immediately as the
dragon breathed poison gas; we are also going to die soon.

       Trather and Oralane

<<20>>
```

</details>

### Step 1140: `Harnessimp: rngstat`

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

### Step 1141: `Harnessimp: rngseed 9035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1142: `Harnessimp: goto 9501`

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

### Step 1143: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1144: `Harnessimp: look 1.4.picture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a picture of Loki... at least you think it's Loki.
He seems to be hiding from the camera.

<<20>>
```

</details>

### Step 1145: `Harnessimp: look 1.3.picture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a picture of Hammor on the front porch of the Danjerhaus,
drinking a guinness stout and petting Big Guy the Cat.

<<20>>
```

</details>

### Step 1146: `Harnessimp: look 1.2.picture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a picture of Shark standing behind his desk screaming at a newbie.
Through a window in the back you see a large aquarium. The newbie seems to
be cowering in fear.

<<20>>
```

</details>

### Step 1147: `Harnessimp: look 1.1.1picture`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a picture of Felix here, standing before the arena.
He seems to be doing a body count.

<<20>>
```

</details>

### Step 1148: `Harnessimp: goto 9502`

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

### Step 1149: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1150: `Harnessimp: purge bartender`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1151: `Harnessimp: look bar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The bar looks slightly out of place and you can only assume the powerful
magic of the bartender allows it to revolve.

<<20>>
```

</details>

### Step 1152: `Harnessimp: goto 9506`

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

### Step 1153: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1154: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Before you is a statue of the Mighty Beholder!
A great beast with multiple eyes and wicked... wicked... um.... eyes...
The Mighty Beholder is in Excellent condition.

<<20>>
```

</details>

### Step 1155: `Harnessimp: goto 9526`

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

### Step 1156: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1157: `Harnessimp: look poster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A wealthy man in red robes is smiling at you.  The caption reads:

THE SULTAN REMINDS YOU TO PAY YOUR TAXES!


<<20>>
```

</details>

### Step 1158: `Harnessimp: goto 9528`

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

### Step 1159: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1160: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
NO LOITERING!

(by order of the Sultan of New Thalos)

<<20>>
```

</details>

### Step 1161: `Harnessimp: goto 9542`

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

### Step 1162: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1163: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
==========================================================================
                       THE DUMP OF NEW THALOS


                              -----

  Enter at your own risk.
       -the management

=========================================================================

<<20>>
```

</details>

### Step 1164: `Harnessimp: goto 9569`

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

### Step 1165: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1166: `Harnessimp: look footprint`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Kind of looks like a yeti has been here....  Hmmmm.

<<20>>
```

</details>

### Step 1167: `Harnessimp: goto 9571`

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

### Step 1168: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1169: `Harnessimp: look pothole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Why are you looking in a pothole??????
You poor or something?

<<20>>
```

</details>

### Step 1170: `Harnessimp: goto 9590`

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

### Step 1171: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1172: `Harnessimp: look boulder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A huge boulder stands here. In its center someone has carved out a
perfect round hole.

<<20>>
```

</details>

### Step 1173: `Harnessimp: goto 9591`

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

### Step 1174: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1175: `Harnessimp: look fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Moving closer you see this fire is actually FROZEN in place. The
flames still radiate heat, but are not actually burning. Looking
around you notice a small hole about the size of a piece of charcoal
at the base of the flames.

<<20>>
```

</details>

### Step 1176: `Harnessimp: goto 9592`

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

### Step 1177: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1178: `Harnessimp: look cloud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Peering into the misty cloud the form a huge conch shell seems to fade
in and out. Perhaps this is somehow the entrance to the next challenge

<<20>>
```

</details>

### Step 1179: `Harnessimp: goto 9605`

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

### Step 1180: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1181: `Harnessimp: look statue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Looking up the huge statue you see Loki calmly gazing out across his
lands.  He seems pleased.

<<20>>
```

</details>

### Step 1182: `Harnessimp: goto 9614`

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

### Step 1183: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1184: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to Ahkeem
SELL : sells an item to Akheem for a generous sum
BUY : Akheem's FAVORITE command lets you have an item for his low low price.


<<20>>
```

</details>

### Step 1185: `Harnessimp: goto 9615`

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

### Step 1186: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1187: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to Vera
SELL : sells an item to Vera for a generous sum
BUY : Vera's FAVORITE command lets you have an item for her low low price.

                                        NEWBEE INTRUCTOR COMITEE

<<20>>
```

</details>

### Step 1188: `Harnessimp: goto 9622`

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

### Step 1189: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1190: `Harnessimp: look vat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You think you hear noises from the vat....nah.

<<20>>
```

</details>

### Step 1191: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth
SELL : sells an item to Butch for a generous sum
BUY : Butch's FAVORITE command lets you have an item for his low low price.

                                        NEWBEE INTRUCTOR COMMITEE

<<20>>
```

</details>

### Step 1192: `Harnessimp: goto 9623`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
The Witch's Brew [Room 9623]
  The first thing you notice as you walk into this spacious shop is the
hundreds of candles that line the shelves. The swirling mist that surrounds
your feet makes it seem that you have stepped into a gateway to another
plane. A tall brunette stands behind her cluttered table unaware of
your entrance.  An ornately lettered sign floats above your head.
Elvira stands here mixing a love potion.
A vulture circles above you.

<<20>>
```

</details>

### Step 1193: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1194: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to Elvira
SELL : sells an item to Elvira for a generous sum
BUY : Elvira's FAVORITE command lets you have an item for her low low price.



<<20>>
```

</details>

### Step 1195: `Harnessimp: goto 9624`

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

### Step 1196: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1197: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Welcome to Braheem's.
LIST -Shows you all of my wonderful creations.
VAL  -Shows what an item might be worth to me.
SELL -Allows you to rid yourself of excessive magic items.
BUY  -Allows you to rid youself of excessive cash.

<<20>>
```

</details>

### Step 1198: `Harnessimp: goto 9629`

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

### Step 1199: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1200: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to Abdul
SELL : sells an item to Abdul for a generous sum
BUY : Abdul's FAVORITE command lets you have an item for his low low price.



<<20>>
```

</details>

### Step 1201: `Harnessimp: goto 9636`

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

### Step 1202: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1203: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to Igor
SELL : sells an item to Igor for a generous sum
BUY : Igor's FAVORITE command lets you have an item for his low low price.

                                        NEWBEE INTRUCTOR COMITEE

<<20>>
```

</details>

### Step 1204: `Harnessimp: goto 9637`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ye Old Leather Shoppe [Room 9637]
  You are standing on a thick oriental rug surrounded on all sides by racks
of numerous leather goods. A few women sit on leather cushions sewing in
some detail work on custom ordered jackets.  There is a note on the counter.
Kareem the Dwarven Mercenary stands here.
Stitch, the leather dude reclines in his chair.

<<20>>
```

</details>

### Step 1205: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1206: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth
SELL : sells an item for a generous sum
BUY :  buy an item for an outrageous price.



<<20>>
```

</details>

### Step 1207: `Harnessimp: goto 9638`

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

### Step 1208: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1209: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
BUY :  buy something drinkable.



<<20>>
```

</details>

### Step 1210: `Harnessimp: goto 9642`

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

### Step 1211: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1212: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much an item is worth to the shipwright
SELL : sells an item to the shipwright for a generous sum
BUY : The shipwright's FAVORITE command lets you have an item for his low low pr
ice.



<<20>>
```

</details>

### Step 1213: `Harnessimp: goto 9644`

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

### Step 1214: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1215: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
LIST : gives you a list of items for sale.
VALUE : tells you how much the blacksmith will give you for his merchandise
SELL : sells an item to the blacksmith
BUY : buy an item from the blacksmith for a fair price



<<20>>
```

</details>

### Step 1216: `Harnessimp: goto 9652`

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

### Step 1217: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1218: `Harnessimp: look banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
========================================================================

		H A P P Y   B I R T H D A Y   T O   U S

========================================================================

<<20>>
```

</details>

### Step 1219: `Harnessimp: goto 9664`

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

### Step 1220: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1221: `Harnessimp: look message`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
I hate being a Tanner

<<20>>
```

</details>

### Step 1222: `Harnessimp: goto 9665`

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

### Step 1223: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1224: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Holy Shrine of Allah


                           (remember Allah is a god, I wouldn't attack him)

<<20>>
```

</details>

### Step 1225: `Harnessimp: goto 9676`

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

### Step 1226: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1227: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Looking out this window you can see the grounds of the palace that
seperate the walls of the palace from the building itself.

<<20>>
```

</details>

### Step 1228: `Harnessimp: look mirror`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a the fighting image of some armor clad humanoid wielding a weapon.

<<20>>
```

</details>

### Step 1229: `Harnessimp: goto 9678`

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

### Step 1230: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1231: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (20 lines).

<details><summary>output</summary>

```text
=========================================================================
=========================================================================
||                                                                     ||
||                                                                     ||
||                                                                     ||
||                                                                     ||
||        Welcome to my humble garden. I have created this             ||
||        tiny bit of paradise for the pleasure of my people.          ||
||        Take only pictures... Leave only footprints...               ||
||                                                                     ||
||                                                                     ||
||                                                                     ||
||                                 The Sultan                          ||
||                                                                     ||
||                                                                     ||
||                                                                     ||
=========================================================================
=========================================================================

<<20>>
```

</details>

### Step 1232: `Harnessimp: goto 9679`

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

### Step 1233: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1234: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
ART EXHIBIT
                                of
                            NEW THALOS


                               -management is not responsible for lost items.

<<20>>
```

</details>

### Step 1235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5319, port 5319.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1236: `Harnessimp: rngseed 9036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1237: `Harnessimp: goto 9012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
At the door to the Tower of Nirvana [Room 9012]
  You stand on the plane where a mighty door lies to the west.
The plane also continues north and southward.  There is a large sign on the
door.
A quadrone is here watching for trespassers.

<<20>>
```

</details>

### Step 1238: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1239: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The sign reads:
                     WARNING
Only those brave of heart and high of level should
enter the Tower of Nirvana.

<<20>>
```

</details>

### Step 1240: `Harnessimp: goto 9013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the door to the Tower of Nirvana [Room 9013]
  The plane continue to the north and south, while a mighty door lies to the
east.  There is a sign on the door.
A tridrone is here doing a menial task.

<<20>>
```

</details>

### Step 1241: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1242: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The sign reads:
                  WARNING!
Only those brave of heart and high of level
should attempt to enter the Tower of Nirvana.

<<20>>
```

</details>

### Step 1243: `Harnessimp: rngstat`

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

### Step 1244: `Harnessimp: rngseed 9037`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9037.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1245: `Harnessimp: goto 5577`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Ravan's hideout [Room 5577]
  This place is a small, cosy place where no one disturbs you all
the time. The room has little decoration except for some pictures
on the wall.
You notice that there are no exits from this room.
(White Aura) Ravan's pet dragon is bouncing around here flapping her cute wings.

<<20>>
```

</details>

### Step 1246: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1247: `Harnessimp: look friend`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The list include such prominent names as : God, Lottie, Kurgan,
Ezzard, Mike, Sprocket and Stormbringer.

<<20>>
```

</details>

### Step 1248: `Harnessimp: look foe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
There is only one picture yet... Dim.
It pictures him hanging from a gallow, north of the town.
It has the letters R.I.P. inscripted underneath.

<<20>>
```

</details>

### Step 1249: `Harnessimp: look pictures`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These pictures show the friend's and foe's of Ravan.
They are easy to separate, as most of the foe's have the letters
R.I.P. inscripted underneath them.

<<20>>
```

</details>

### Step 1250: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 891, port 891.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1251: `Harnessimp: rngseed 9038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1252: `Harnessimp: goto 910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Throne Room [Room 910]
  You stop dead in your tracks as you enter this room.  Before you is Zeus,
in all his glory, sitting on a huge golden throne.  You had thought him to be
just a myth, but here he is ... you wonder who else lives in this castle.
(Invis) (White Aura) Zeus sits here on a throne.

<<20>>
```

</details>

### Step 1253: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1254: `Harnessimp: look throne`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge golden throne looks as if it has been here for ages.  As you study it
carefully, you notice that it is not firmly attached to the floor ... perhaps
you could slide it?

<<20>>
```

</details>

### Step 1255: `Harnessimp: rngstat`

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

### Step 1256: `Harnessimp: rngseed 9039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1257: `Harnessimp: goto 8700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Great Eastern Desert [Room 8700]
  A vast desert stretches for miles, the sands constantly shifting around you.
Rising out of the sand to the east you see a mighty pyramid.

<<20>>
```

</details>

### Step 1258: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1259: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The massive pyramid rises out of the sand, a monument to long-dead pharoahs.

<<20>>
```

</details>

### Step 1260: `Harnessimp: goto 8701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
At the Base of the Pyramid [Room 8701]
  The mighty pyramid towers above you out of the hot desert sands, made from
huge blocks of stone that have been coated over with a rough sandy plaster-like
substance.  The face of the pyramid is steep, but you think you might be able
to climb it.

<<20>>
```

</details>

### Step 1261: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1262: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder how anyone could have built such a massive thing out in this heat.

<<20>>
```

</details>

### Step 1263: `Harnessimp: goto 8702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Climbing the Great Pyramid [Room 8702]
  Hot air rises off the sides of the pyramid, and the wind chokes you with a
flurry of sand and dust.  So far you have made it halfway up the side.  The
walls of the pyramid are quite steep.
A small, poisonous asp slithers over your feet.

<<20>>
```

</details>

### Step 1264: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1265: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder how anyone could have built such a massive thing out in this heat.

<<20>>
```

</details>

### Step 1266: `Harnessimp: goto 8703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Climbing the Great Pyramid [Room 8703]
  Hot air rises off the sides of the pyramid, and the wind chokes you with a
flurry of sand and dust.  The walls of the pyramid are quite steep, and you
are having trouble keeping from sliding down into the sands below.
A cobra snake rears up and opens its fearsome hood.

<<20>>
```

</details>

### Step 1267: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1268: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder how anyone could have built such a massive thing out in this heat.

<<20>>
```

</details>

### Step 1269: `Harnessimp: goto 8704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Climbing the Great Pyramid [Room 8704]
  Hot air rises off the sides of the pyramid, and the wind chokes you with a
flurry of sand and dust.  The walls of the pyramid are quite steep, and you
are having trouble keeping from sliding down into the sands below.

<<20>>
```

</details>

### Step 1270: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1271: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder how anyone could have built such a massive thing out in this heat.

<<20>>
```

</details>

### Step 1272: `Harnessimp: goto 8705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Climbing the Great Pyramid [Room 8705]
  Here on the eastern side of the pyramid there is a little more shelter
from the heat and wind.  The stone side is not nearly so slippery smooth
from the ravages of time, and you think you may be able to even reach the
top from here.
A small, poisonous asp slithers over your feet.

<<20>>
```

</details>

### Step 1273: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1274: `Harnessimp: look pyramid`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You wonder how anyone could have built such a massive thing out in this heat.

<<20>>
```

</details>

### Step 1275: `Harnessimp: goto 8706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Apex of the Great Pyramid [Room 8706]
  Bathed in sweat, you have managed to reach the summit of the great pyramid.
The four sides of the pyramid slope sharply down into the hot sands in all four
cardinal directions.
   A plaque has been set into the sandy stones beneath your feet.
A small mongoose slinks along the ground, hunting snakes.

<<20>>
```

</details>

### Step 1276: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1277: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The plaque reads:
This area (Great Pyramid) written by Andersen.

<<20>>
```

</details>

### Step 1278: `Harnessimp: look stones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you look closer you can make out a crack in the center of the stones
beneath your feet.  With some effort you might be able to lift that
section up and get inside!

<<20>>
```

</details>

### Step 1279: `Harnessimp: goto 8708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Ladder [Room 8708]
  You are climbing an ancient ladder that leads down into the depths of
the pyramid.  The air around is thick with layers of dust and a strange
musty smell.  Above you you see tiny beams of light coming through the
stones of the ceiling.

<<20>>
```

</details>

### Step 1280: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1281: `Harnessimp: look stones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you look closer you can make out a crack in the center of the stones
above your head.  With some effort you might be able to lift that
section up and get outside!

<<20>>
```

</details>

### Step 1282: `Harnessimp: goto 8709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Musty Chamber [Room 8709]
  You are standing in a dank, musty chamber just inside the pyramid.
Footprints and other strange marks are set into the dusty floor here.
It would seem that some of the tenants of this monument are still alive.
   Exits lead in all directions.   The door to the west is covered with
inscriptions.
The pyramid watcher protects the tombs from intruders.
The pyramid watcher protects the tombs from intruders.

<<20>>
```

</details>

### Step 1283: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1284: `Harnessimp: look sigils`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You cannot understand the strange glyphs that cover the door, but most of
them seem to depict scenes of fire and massive creatures of apparently
tremendous strength.  You have a feeling that the glyphs are serving as a
warning.

<<20>>
```

</details>

### Step 1285: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The stone door is covered in strange inscriptions and hieroglyphs that warn
you not to proceed any further.

<<20>>
```

</details>

### Step 1286: `Harnessimp: goto 8717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
A Slippery Hole [Room 8717]
  The sides of this hole are slippery-smooth.  You lower yourself in, and
proceed to move downward... when suddenly you lose your purchase!

You fall for what seems like an eternity, and smash into the stones below...

Under the Hole
   You are in a small chamber underneath the slippery hole, far below
the pyramid now.   The floor is strewn with bones.  To the south is a
small rocky crevasse.

<<20>>
```

</details>

### Step 1287: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1288: `Harnessimp: look bones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The bones have whitened and cracked in the dry air, apparently the remains
of adventurers, thieves, and creatures that did not survive the fall.

<<20>>
```

</details>

### Step 1289: `Harnessimp: look u`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hole looks far too slippery to climb back up.

<<20>>
```

</details>

### Step 1290: `Harnessimp: goto 8718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Under the Hole [Room 8718]
  You are in a small chamber underneath the slippery hole, far below
the pyramid now.   The floor is strewn with bones.  To the south is a
small rocky crevasse.

<<20>>
```

</details>

### Step 1291: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1292: `Harnessimp: look bones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The bones have whitened and cracked in the dry air, apparently the remains
of adventurers, thieves, and creatures that did not survive the fall.

<<20>>
```

</details>

### Step 1293: `Harnessimp: look u`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hole looks far too slippery to climb back up.

<<20>>
```

</details>

### Step 1294: `Harnessimp: goto 8719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Rough Crevasse [Room 8719]
  You are now exploring deep within a strange rocky crevasse that plunges
down into the rock on which the pyramid was constructed.  To the south you
see the flickering light of a fire, and the crevasse proceeds downward.

<<20>>
```

</details>

### Step 1295: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1296: `Harnessimp: look rough`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
As you look through the rough terrain, your eyes catch a small glint of light!

<<20>>
```

</details>

### Step 1297: `Harnessimp: goto 8720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Small Fire [Room 8720]
  Here a small fire burns in a nook in the rocks, providing some warmth and
comforting light in the cold, dark, dry air.

Standing here is a strange-looking old man, who stares at you balefully.

<<20>>
```

</details>

### Step 1298: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1299: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The old man looks like he has been trapped down here far too long, and
has begun to lose his mind.  He moves about slowly, cackling to himself.

He turns to you and shouts, 'nope measse!  nope measse!', then turns
back and stares into the fire.

'What a strange person,' you think to yourself.

<<20>>
```

</details>

### Step 1300: `Harnessimp: goto 8722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the Crevasse's End [Room 8722]
  Here the crevasse comes to an abrupt end.  A chilling wind howls
at your face from a black shape to the south, but the light from your
source is too dim to see exactly what it is.

<<20>>
```

</details>

### Step 1301: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1302: `Harnessimp: look tiger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
You are now certain that the wind is the cold breath of some unearthly
giant animal, whose voice rumbles lowly on the breeze, and whose
massive jaws could easily swallow you whole.

You move closer for a better look, when suddenly a pair of eyes flashes.
A cold voice echoes: 'SEEK YE THE DIAMOND... IN THE ROUGH...'

... Then all is silent.

<<20>>
```

</details>

### Step 1303: `Harnessimp: look black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Wind howls about your ears like the roar of a tiger.  As your eyes
adjust to the light the shape to the south almost seems to take the
form of a massive animal head.

<<20>>
```

</details>

### Step 1304: `Harnessimp: goto 8723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
The Vault of the Lamp [Room 8723]
  The jaws of the massive stone tiger part wide to reveal a great vault.
An arched ceiling lies far above your head... and all about you is a low
guttural rumbling noise and a chill wind.

Giant heaps of ancient treasure, gold coins, and valuables surround you
on all sides.
The djinn issues forth from the confines of a small lamp.
A small woven carpet lies under your feet.

<<20>>
```

</details>

### Step 1305: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1306: `Harnessimp: look treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
You reach for some of the tasty goodies, when you hear a loud rumbling
sound and see a bright flash of light...

Then the words: 'TAKE ONLY THE LAMP... TOUCH NOTHING ELSE.'

... All is silent once again.

<<20>>
```

</details>

### Step 1307: `Harnessimp: goto 8726`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Demolished Tomb [Room 8726]
  This tomb has been utterly destroyed by thieves and looters in search of
the treasures of the pharoahs.  Nothing of interest remains in this room,
except a large stone coffin that leans against the western wall.
A sneaky tomb thief moves about in search of treasure.
A small mongoose slinks along the ground, hunting snakes.

<<20>>
```

</details>

### Step 1308: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1309: `Harnessimp: look man`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
As you look closer at the figure sculpted into the stone coffin you notice a
small marking carved into its chest.  It looks like a scarab or small beetle
would fit into the small space, if properly sized.

Hmm.

<<20>>
```

</details>

### Step 1310: `Harnessimp: look coffin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The coffin is sculpted into the form of a man, standing several heads above
you, and clad in the garments of pharoahs.  It has apparently been untouched
by the ravages of time and the activities of looters.  Several markings on the
side indicate spots where unsuccessful attempts were made to open the coffin.

You can't see any way to open it.

<<20>>
```

</details>

### Step 1311: `Harnessimp: goto 8727`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Stairway [Room 8727]
  You stand now at the head of a stairway that goes down into darkness.
The steps and walls are smooth sandy stone, covered with a thick layer
of dust.  Some inscriptions are carved into the wall here.

<<20>>
```

</details>

### Step 1312: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1313: `Harnessimp: look coffin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
On this side the coffin lid is smooth featureless stone.

<<20>>
```

</details>

### Step 1314: `Harnessimp: look inscriptions`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You blow dust away from the inscriptions to read:
'Beware the curse of the mummy.'

<<20>>
```

</details>

### Step 1315: `Harnessimp: goto 8729`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A Stairway [Room 8729]
  You stand now at the base of the uneven stairway.  The walls, floor,
and ceiling of this small landing are covered with strange hieroglyphics.

<<20>>
```

</details>

### Step 1316: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1317: `Harnessimp: look walls`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The hieroglyphics are covered with a thick layer of dust.  You clear the
dust away with your hand, and find that you cannot comprehend them.

<<20>>
```

</details>

### Step 1318: `Harnessimp: goto 8730`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The Ancient Hall [Room 8730]
  Here the air is deathly still, motes of dust thickly obscuring your
vision.  Several stone statues line the walls of the hall, depicting the
gods of an ancient society.  Strange glyphs and sigils cover the walls, a
peculiar pictorial form of written language that you don't understand.
   Some steps lead to a raised dais to the south.

<<20>>
```

</details>

### Step 1319: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1320: `Harnessimp: look writings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You don't understand the meaning of these symbols.

<<20>>
```

</details>

### Step 1321: `Harnessimp: goto 8731`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Raised Dais [Room 8731]
  You are at the southern end of the ancient hall, the dust and darkness
absorbing your light so that you cannot see past the steps of the dais.
A low pedestal rests here.  You see something written into the face of it.

<<20>>
```

</details>

### Step 1322: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1323: `Harnessimp: look pedestal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The writings are covered in sand and worn nearly away by the passage
of time: 'I am Ramses the Damned, once counselor and aide to the mightiest
of pharoahs and queens of this land.  Much time has passed since I last
walked the earth.  Disturb my rest at your peril.'

<<20>>
```

</details>

### Step 1324: `Harnessimp: goto 8735`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Fork in the Tunnel [Room 8735]
  Here the tunnel forks off through a gaping hole down in the
southern wall, continuing onward to the east and west as well.
A sneaky tomb thief moves about in search of treasure.

<<20>>
```

</details>

### Step 1325: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1326: `Harnessimp: look s`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hole is low, at the floor of the southern wall.

<<20>>
```

</details>

### Step 1327: `Harnessimp: goto 8743`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Dead End [Room 8743]
  The dust-covered hallway has come to an abrupt end at a stony,
featureless wall.  Here and there are signs of the recent passage
of others in the dust.
Ali Baba is here, hunting for the pharoah's tomb.

<<20>>
```

</details>

### Step 1328: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1329: `Harnessimp: look cracks`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cracks look like you might be able to pull away some pieces of
the floor, perhaps even fit your body through the space you make.

<<20>>
```

</details>

### Step 1330: `Harnessimp: goto 8744`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Tomb Entrance [Room 8744]
  You are in a small, dark chamber that has stood undisturbed for
many years.  To the north stands a massive stone tomb, which is
covered in hieroglyphics and gold-lined carvings that mark it as the
final resting place of the mighty pharoahs of this land.

<<20>>
```

</details>

### Step 1331: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1332: `Harnessimp: look hieroglyphics`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The markings indicate that this tomb is indeed the tomb of the greatest
pharoahs of the ancient civilization that built this massive pyramid.

<<20>>
```

</details>

### Step 1333: `Harnessimp: look tomb`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tomb looks like it has stood for many years, much like the pyramid
which encloses it.  It is covered in small hieroglyphics.

<<20>>
```

</details>

### Step 1334: `Harnessimp: goto 8745`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Tomb of the Pharoahs [Room 8745]
  Great golden sarcophogai line the walls of this massive tomb.  It has
withstood the passage of time intact, untouched by the hands of thieves
and looters.  The treasures taken by the pharoahs to their graves still
lie before your feet.
     A mighty stone sarcophagus lies in the center of the tomb.
A sandstone column stands here, carved into a feminine figure.

<<20>>
```

</details>

### Step 1335: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1336: `Harnessimp: look treasures`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The treasures are dusty and fragile, but still seem quite valuable.
You decide not to take them out of respect for the ancient dead.

<<20>>
```

</details>

### Step 1337: `Harnessimp: goto 8750`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Golden Crypt [Room 8750]
  You stand inside a small crypt with walls and ceiling made of
golden bricks that obscure the large sandy stones of the pyramid.
Small rugs and tapestries are scattered about the floor here, and
they appear to have been used recently.
A gynosphinx sits here, befuddled by a riddle.
A gynosphinx sits here, befuddled by a riddle.

<<20>>
```

</details>

### Step 1338: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1339: `Harnessimp: look bricks`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The small golden bricks are very smooth and also quite soft.

<<20>>
```

</details>

### Step 1340: `Harnessimp: look rug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rugs and tapestries are very fine and worn with age, their colors
now faded.  They depict scenes of life in an ancient desert city.

<<20>>
```

</details>

### Step 1341: `Harnessimp: goto 8752`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Shining Vault [Room 8752]
  The stones of the pyramid here take on a strange, twinkling quality,
almost seeming to shine with an internal light.  As you look closer you
see tiny glass-like glittery particles within the stones, that reflect
the light from your light source so perfectly that they seem to shine.
A criosphinx calmly watches you.
A criosphinx calmly watches you.

<<20>>
```

</details>

### Step 1342: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1343: `Harnessimp: look particles`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The glassy particles reflect and refract your light source in a myriad
of dazzling colours that dance across your eyes and make you giggle.

<<20>>
```

</details>

### Step 1344: `Harnessimp: goto 8753`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Massive Sand Dune [Room 8753]
  You stand now on a massive sand dune on the southern side of
the pyramid.  At the foot of the sand dune to the north you see a
small hole where the stones of the pyramid have collapsed.  Not
far to the south is a massive roiling sandstorm; the wind from the
storm howls and bites at your face even here.

<<20>>
```

</details>

### Step 1345: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1346: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sand is very white, and very sandy.  There sure is a lot of it.

<<20>>
```

</details>

### Step 1347: `Harnessimp: goto 8754`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Swirling Sandstorm [Room 8754]
  You are caught in the midst of a massive sandstorm.  Howling winds
buffet you from all sides, and the sand tears at your skin, blinding
you and choking you.  You have lost all sense of direction.
A sandman rises up from the desert floor.

<<20>>
```

</details>

### Step 1348: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1349: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sand is about all you CAN see right now.  Unfortunately, it isn't very
interesting sand, only white, dry, and blowing all over the place.

<<20>>
```

</details>

### Step 1350: `Harnessimp: goto 8755`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Swirling Sandstorm [Room 8755]
  You are caught in the midst of a massive sandstorm.  Howling winds
buffet you from all sides, and the sand tears at your skin, blinding
you and choking you.  You have lost all sense of direction.
A sandman rises up from the desert floor.
A sandman rises up from the desert floor.

<<20>>
```

</details>

### Step 1351: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1352: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sand is about all you CAN see right now.  Unfortunately, it isn't very
interesting sand, only white, dry, and blowing all over the place.

<<20>>
```

</details>

### Step 1353: `Harnessimp: goto 8756`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Swirling Sandstorm [Room 8756]
  You are caught in the midst of a massive sandstorm.  Howling winds
buffet you from all sides, and the sand tears at your skin, blinding
you and choking you.  You have lost all sense of direction.

<<20>>
```

</details>

### Step 1354: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1355: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sand is about all you CAN see right now.  Unfortunately, it isn't very
interesting sand, only white, dry, and blowing all over the place.

<<20>>
```

</details>

### Step 1356: `Harnessimp: goto 8757`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Swirling Sandstorm [Room 8757]
  You are caught in the midst of a massive sandstorm.  Howling winds
buffet you from all sides, and the sand tears at your skin, blinding
you and choking you.  You have lost all sense of direction.
A sandman rises up from the desert floor.

<<20>>
```

</details>

### Step 1357: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1358: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Sand is about all you CAN see right now.  Unfortunately, it isn't very
interesting sand, only white, dry, and blowing all over the place.

<<20>>
```

</details>

### Step 1359: `Harnessimp: goto 8758`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
A Massive Sand Dune [Room 8758]
  Somehow you managed to make your way through the howling winds
of the sandstorm, and clamber up on this sand dune.  You can see the
storm to the north of you, and presumably the pyramid is somewhere
beyond it.  Nothing but flat, featureless, open dunes of sand lie in
every other direction.
(White Aura) A mighty sphinx rests here in the sand, dormant now for centuries.
The great sphinx appears to be indestructible!

<<20>>
```

</details>

### Step 1360: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1361: `Harnessimp: look hieroglyphics`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Like most of the ancient hieroglyphics of this land, the symbols are
totally incomprehensible to you.  Perhaps the Sphinx has the answer
to this ancient riddle.

<<20>>
```

</details>

### Step 1362: `Harnessimp: look riddle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A vision forms before your eyes, in glowing hieroglyphic symbols.

<<20>>
```

</details>

### Step 1363: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sand is very white, and very sandy.  There sure is a lot of it.

<<20>>
```

</details>

### Step 1364: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6513, port 6513.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1365: `Harnessimp: rngseed 9040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9040.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1366: `Harnessimp: goto 6901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Quifael's study [Room 6901]
  You are in a small, comfortable study room.  The walls are lined with
bookcases filled with dusty volumes of all sizes.  In the fireplace burns a
crackling fire that makes the room warm and cosy, and in front of an oakwood
reading desk is a large old-fashioned chair.

<<20>>
```

</details>

### Step 1367: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1368: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is big and old-fashioned, but quite comfortable nevertheless.

<<20>>
```

</details>

### Step 1369: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is very massive and but seems worn from many years of use.

<<20>>
```

</details>

### Step 1370: `Harnessimp: look fireplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The fireplace isn't particularly big, but the fire crackles merrily in it.

<<20>>
```

</details>

### Step 1371: `Harnessimp: look bookcase`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Most of the books are heavy, leatherbound and covered in a thin layer of dust.
There are many titles on necromancy, conjuring and other spheres of Magick,
but also some on computer science (although these seem to be VERY dusty
indeed) and a fair collection of horror literature, ranging from Bram Stoker
and H. P. Lovecraft to Anne Rice and Stephen King.

<<20>>
```

</details>

### Step 1372: `Harnessimp: goto 6902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Quifael's laboratory [Room 6902]
  You are in a room filled with shelves containing all sorts of weird equipment.
The walls are lined with numerous shelves and a massive working desk is by
the north wall.  The air smells of rare chemicals and spices.
A virtual ladder leads downwards.
A magical portal is hovering in the air just in front of the east wall.

<<20>>
```

</details>

### Step 1373: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1374: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
On the desk is a peculiar apparatus of glass bottles and globes connected by
small pipelines.  The green liquid inside the apparatus' globes and pipelines
is bubbling steadily.

<<20>>
```

</details>

### Step 1375: `Harnessimp: look shelves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The shelves contain a mass of bottles, jars and boxes of different shapes and
sizes, of which some contain powders and liquids in various colours.  Others
contain dragon's claws, giant's eyes, rabbit's ears and other body parts of
different monsters.

<<20>>
```

</details>

### Step 1376: `Harnessimp: goto 6903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Quifael's virtual balcony [Room 6903]
  You are on a transparent balcony hanging in mid-air.  You notice a faint blue
glow surrounding everything, even yourself, making it seem as transparent as
the balcony itself.  From here, you have a terrific view of the whole Forest
of Haon-Dor.
A transparent bronze plate has been bolted to the balcony railing.
A magical portal is hovering in the air to the west.

<<20>>
```

</details>

### Step 1377: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1378: `Harnessimp: look forest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Through the tree crowns, you see fellow adventurers walking around in the
forest, gathering mushrooms, eating blackberries, committing rabbit genocide
and generally having a good time.

<<20>>
```

</details>

### Step 1379: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
The transparent bronze plate looks quite strange, but the engraved letters are
quite easy to read, nevertheless :-

              Quifael's Virtual Balcony

                   Do not lean out!

  Please do not try to attract the attention of any
      adventurers in the forest, as you are not
         really in existence at the moment.

        (This could possibly mess up Reality,
      and we wouldn't want to do that, would we?)

<<20>>
```

</details>

### Step 1380: `Harnessimp: look balcony`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Quite transparent, but visible anyway, because of the blue glow that surrounds
the whole place.

<<20>>
```

</details>

### Step 1381: `Harnessimp: goto 6904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Quifael's hall [Room 6904]
  You are in sparsely decorated and quite dusty hall.  Old wooden doors lead
north, east and south and to the west is the front door.
An old mirror hangs on the wall.

<<20>>
```

</details>

### Step 1382: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1383: `Harnessimp: look mirror`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see yourself looking back at you.

<<20>>
```

</details>

### Step 1384: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 934, port 934.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1385: `Harnessimp: rngseed 9041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1386: `Harnessimp: goto 7001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The muddy sewer [Room 7001]
  You are standing in mud to your knees. This is not the kind of place
for a picnic. The muddy sewer stretches further into the south.

<<20>>
```

</details>

### Step 1387: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1388: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1389: `Harnessimp: goto 7002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The muddy sewer junction [Room 7002]
  The muddy sewer stretches into the dark to the south. It looks as if
no person has ever sat his foot here before. It's too muddy for that
anyway. The sewer leads north, south and east from here.

<<20>>
```

</details>

### Step 1390: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1391: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1392: `Harnessimp: goto 7003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The mudhole [Room 7003]
  You stand in mud all the way up to your thighs and it's not too
comfortable since you are used to a somewhat different environment.
The sewer leads to the north of here. In the middle you can just make
out an enormous drainpipe leading down.

<<20>>
```

</details>

### Step 1393: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1394: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1395: `Harnessimp: goto 7005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The muddy sewer [Room 7005]
  You are standing in the middle of a bend of the sewer pipe. It is very
dark around here and the mud is sticking to your legs, not very pleasant.
The pipe leads east and south from here.

<<20>>
```

</details>

### Step 1396: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1397: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1398: `Harnessimp: goto 7006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The muddy sewer [Room 7006]
  You are standing in something that reminds you very much of porridge, this
has the advantage that it's not hot, it's rather cold actually. The pipe
bends to the north and east.

<<20>>
```

</details>

### Step 1399: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1400: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1401: `Harnessimp: goto 7007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The muddy sewer bend [Room 7007]
  This isn't your idea of a place to stay too long. You're in up to your
knees in something that resembles mud, but you're not quite sure. The
bend in which you stand leads west and south.

<<20>>
```

</details>

### Step 1402: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1403: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1404: `Harnessimp: goto 7008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A muddy intersection [Room 7008]
  You have both your feet safely stuck in mud. It isn't the mud that's wrong
it's the smell, the sounds, the total darkness that surrounds you. Everything
here is so depressing. The pipe leads on with a trail of thick mud to the
north, east and south.

<<20>>
```

</details>

### Step 1405: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1406: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1407: `Harnessimp: goto 7009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Sewer Junction [Room 7009]
  You stand in the middle of a huge junction of sewer pipes right under
what you'd think was an air shaft. The sewer pipes lead to the north,
south, east and west. It look quite impossible to force your way up.

<<20>>
```

</details>

### Step 1408: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1409: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1410: `Harnessimp: goto 7011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The muddy sewer pipe [Room 7011]
  You have entered a kind of tube intersection that leads south, west and east.
Your legs are covered in mud up to the knees. REAL yucky!

<<20>>
```

</details>

### Step 1411: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1412: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1413: `Harnessimp: goto 7012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The bend in the Muddy sewer [Room 7012]
  This is not your idea of a holiday. You stand in mud up to your knees.
It's absolutely inconceivable how all this mud could have been placed
here. The pipe leads to the west and south.

<<20>>
```

</details>

### Step 1414: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1415: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1416: `Harnessimp: goto 7013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A MUDDY intersection [Room 7013]
  You wouldn't want to know the true feeling of standing in this mud up to
your hips. >BWAADR<. All that fills your mind right now is the dream of
a hot bath. This is NOT very clean mud you know, remember you're in the
sewer! The pipes leads north, south and east.

<<20>>
```

</details>

### Step 1417: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1418: `Harnessimp: look sediment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's NOT the kind of matter that would concern you too much, normally, but
as you are in the middle of it, it just might become your main concern.
REAL YUCKY!

<<20>>
```

</details>

### Step 1419: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1420: `Harnessimp: goto 7014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Muddy sewer [Room 7014]
  You stand in a bend of the pipe system of the sewer with mud up to your
thighs. Contemplating a higher level of existence here would be utterly
inappropriate, as the smell would keep any intelligent creature from even
thinking of anything but getting away from this foul end of the WORLD.
The bend goes from north to west.

<<20>>
```

</details>

### Step 1421: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1422: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1423: `Harnessimp: goto 7015`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The old well [Room 7015]
  You are standing by an old and worn well from before this century. The sewer
leads to the east from here and the well leads down into darkness. Metal
bars implanted in the side of the well lead down as a ladder.

<<20>>
```

</details>

### Step 1424: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1425: `Harnessimp: look bars`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These look like they're pretty slippery, and not very safe, but perhaps safe
enough for you to climb down, WITH both hands on them.

<<20>>
```

</details>

### Step 1426: `Harnessimp: goto 7026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A junction [Room 7026]
  This one seems interesting, a big difference from all the other junctions.
It seems cleaner than the rest of them. Weird. Something that looks like
an air shaft leads upwards, but it looks far too slippery to climb.
The pipes lead to the south, west and north.

<<20>>
```

</details>

### Step 1427: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1428: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's dark as tar and looks like something out of a toilet, on top of THAT
the smell is absolutely OVERWHELMING.

<<20>>
```

</details>

### Step 1429: `Harnessimp: goto 7030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Quadruple Junction Under the Dump [Room 7030]
  You are standing in something that reminds you of an entry to an ant hive.
There are enormous concrete pipes leading north, south, east and west.
There's also a metal ladder built into the concrete wall leading up through
a layer of garbage.

<<20>>
```

</details>

### Step 1430: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1431: `Harnessimp: look ladder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It looks as if it's made of stainless steel, and it would very well function
as a club of considerable power, but alas ... You can't take at all since
it's firmly set into the concrete wall.

<<20>>
```

</details>

### Step 1432: `Harnessimp: goto 7041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Shaft [Room 7041]
  You are standing by the edge of a deep, dark shaft leading down. A single
ladder is your tool to work your way down if you so wish. The sewer pipe
leads south from here.
The small fierce-looking bat is hanging from the ceiling.

<<20>>
```

</details>

### Step 1433: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1434: `Harnessimp: look ladder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Firmly set into the wall of the shaft it's impossible to even rock, is your
estimate.

<<20>>
```

</details>

### Step 1435: `Harnessimp: goto 7050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The small room [Room 7050]
  The only thing in this room of interest is a chair, and that's tight to the
rock floor. A doorway leads south and another leads east into darkness.
The small hairy spider.

<<20>>
```

</details>

### Step 1436: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1437: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This chair is made of marble, but the fact that it is worn and attached to the
floor makes you think twice about taking it along with you.

<<20>>
```

</details>

### Step 1438: `Harnessimp: goto 7055`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Edge of The Water Sewer [Room 7055]
  You stand in a room where half of the floor is covered in water. The water
leads east and a doorway leads west.

<<20>>
```

</details>

### Step 1439: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1440: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1441: `Harnessimp: goto 7060`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The dark passageway [Room 7060]
  You can't see anything but the ground where you put your feet. The
passageway seems to continue west and north. To the east there's water
covering the floor and that leads through an arched entry to a watery
sewer.

<<20>>
```

</details>

### Step 1442: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1443: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1444: `Harnessimp: goto 7061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery Sewer Bend [Room 7061]
  You can't see anything but the water you're in up to your hips. The sewer
seems to bend and lead south and west.

<<20>>
```

</details>

### Step 1445: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1446: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1447: `Harnessimp: goto 7062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer [Room 7062]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead south and north.

<<20>>
```

</details>

### Step 1448: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1449: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1450: `Harnessimp: goto 7063`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer [Room 7063]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead south and north.

<<20>>
```

</details>

### Step 1451: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1452: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1453: `Harnessimp: goto 7064`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery Sewer Junction [Room 7064]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead into a junction going south, north and east.

<<20>>
```

</details>

### Step 1454: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1455: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1456: `Harnessimp: goto 7065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer [Room 7065]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead south and north.

<<20>>
```

</details>

### Step 1457: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1458: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1459: `Harnessimp: goto 7066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer junction [Room 7066]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead into a junction that goes north, south and east.

<<20>>
```

</details>

### Step 1460: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1461: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1462: `Harnessimp: goto 7067`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer [Room 7067]
  You can't see anything but the water you're in up to your hips. The sewer
seems to lead south and north.

<<20>>
```

</details>

### Step 1463: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1464: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1465: `Harnessimp: goto 7068`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Watery sewer bend [Room 7068]
  You can't see anything but the water you're in up to your hips. The sewer
seems to bend and lead west and north.

<<20>>
```

</details>

### Step 1466: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1467: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1468: `Harnessimp: goto 7069`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A ledge by the dark pool [Room 7069]
  You can't see much here but the echo tells you that there's quite a drop
down. You can just make out a huge dark pool out there in the darkness,
mostly because of the trickling of water. The water from the sewer actually
washes over this ledge and makes it quite slippery. From here it drops,
like a waterfall, into the pool far down.

<<20>>
```

</details>

### Step 1469: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1470: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1471: `Harnessimp: goto 7070`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A ledge by the dark pool [Room 7070]
  You can't see much here but the echo tells you that there's quite a drop
down. You can just make out a huge dark pool out there in the darkness,
mostly because of the trickling of water. The water from the sewer actually
washes over this ledge and makes it quite slippery. From here it drops,
like a waterfall, into the pool far down. Under you there is a small fissure
in the rock. It seems big enough to contain a few people.

<<20>>
```

</details>

### Step 1472: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1473: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks dark and murky, and emanates a foul stench.

<<20>>
```

</details>

### Step 1474: `Harnessimp: goto 7101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Under the mudhole [Room 7101]
  You stand in a small room with a great big opening in the ceiling. From this
opening there's mud dripping down in large lumps. >YUCK<. You can smell the
foul stench of the slimy sediment as you try not to get covered by the
falling sludge. To the east there is an entryway leading out from here and
it seems absolutely impossible to force the muddy descent.
The snake slithers towards you.

<<20>>
```

</details>

### Step 1475: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1476: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You never saw such disgusting matter before, it nearly makes you puke.

<<20>>
```

</details>

### Step 1477: `Harnessimp: goto 7102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Under the Dark Pit [Room 7102]
  Nice place you found yourself. You stand in the middle of a room with only
two exits, Up and East. A tall ladder is left here so that you can climb
up through the Pit without the use of a rope.
The huge hungry-looking sewer rat sits here.
The snake slithers towards you.

<<20>>
```

</details>

### Step 1478: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1479: `Harnessimp: look ladder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is funny enough a wooden ladder and, after closer inspection, you
discover it is magically held towards the wall! You can't, even with your
greatest effort, rock it at ALL!

<<20>>
```

</details>

### Step 1480: `Harnessimp: goto 7103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A muddy bend in the sewer system [Room 7103]
  You are standing in what looks like a bend in the pipe system of the
sewer. The 'floor' is covered completely by mud! This includes covering
your legs up to your knees as well. The pipe leads west and south.
A horrifying mudmonster is slowly evolving from the mud ...
A horrifying mudmonster is slowly evolving from the mud ...

<<20>>
```

</details>

### Step 1481: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1482: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You never saw such disgusting matter before, it nearly makes you puke.

<<20>>
```

</details>

### Step 1483: `Harnessimp: goto 7105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Down the old well [Room 7105]
  You are dangling on the slippery sides of the old well leading down and up.
The only secure point here is the metal bars that are cemented into the
sides, the ones that you cling frantically to so that you don't fall. Who
knows how deep this well is?

<<20>>
```

</details>

### Step 1484: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1485: `Harnessimp: look bars`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These look like they're pretty slippery, and not very safe.  You'd better
not go down any further.

<<20>>
```

</details>

### Step 1486: `Harnessimp: goto 7111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The southwestern corner of the ledge [Room 7111]
  This seems like a ledge that is a little broader than the one just to the
north of here. The ledge seems to lead around some sort of Abyss of total
darkness. The ledge seems to have an odd-looking edge here.

<<20>>
```

</details>

### Step 1487: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1488: `Harnessimp: look rock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks as if it can be opened in a door-like fashion. Maybe this will lead
the way down.

<<20>>
```

</details>

### Step 1489: `Harnessimp: look step`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small rock sticks out right under it, otherwise the way is DOWN, DOWN, and
SPLAT!!!

<<20>>
```

</details>

### Step 1490: `Harnessimp: look edge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is truly a weird piece of craftsmanship in your eyes. The edge seems to
form a step leading down, but WHAT a STEP DOWN. The Abyss opens down there
leading to seemingly total destruction.

<<20>>
```

</details>

### Step 1491: `Harnessimp: goto 7116`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The northeastern corner of the ledge [Room 7116]
  You stand, swaying out from the ledge, with only a couple of inches of safe,
solid ledge under your feet. The ledge continues to the west and leads south
from here into darkness.

<<20>>
```

</details>

### Step 1492: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1493: `Harnessimp: look soil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You can just make out the outline of a trapdoor here in the soil. The earth
is probably there to conceal a secret entrance. This looks as if it leads down
into the seemingly solid rock face of the ledge.

<<20>>
```

</details>

### Step 1494: `Harnessimp: look ground`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The ground here seems a little different from all the other ledges along the
Abyss. There's a kind of soft soil on this ledge, maybe you should look
carefully at this. It seems to be of some interest.

<<20>>
```

</details>

### Step 1495: `Harnessimp: goto 7122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Under the pit [Room 7122]
  You stand in a completely dark cavern leading west. The wall looks weird here.
The giant maggot crawls toward you.

<<20>>
```

</details>

### Step 1496: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1497: `Harnessimp: look wall`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
There is a crack here that looks like it has been made recently.

<<20>>
```

</details>

### Step 1498: `Harnessimp: goto 7200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Treasury [Room 7200]
  You are in a small but well equipped treasury.  You can see some writing on
the wall.  The ceiling has a funny glow, which enables you to see.  You can
get back into the inner lair through the stone door which is east.
     A neon blue potion stands on the floor.

<<20>>
```

</details>

### Step 1499: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1500: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You read the number '666'.

<<20>>
```

</details>

### Step 1501: `Harnessimp: look door`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is a heavy black stone door it looks very solid.

<<20>>
```

</details>

### Step 1502: `Harnessimp: goto 7202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Lair [Room 7202]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce. To the north
are a wooden door.

<<20>>
```

</details>

### Step 1503: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1504: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1505: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1506: `Harnessimp: look skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On all the skulls you notice that there is a three inch hole in the
forehead. All the bones are broken and old.

<<20>>
```

</details>

### Step 1507: `Harnessimp: goto 7203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Lair [Room 7203]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce.
The senior mindflayer walks around here, looking for something useful.

<<20>>
```

</details>

### Step 1508: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1509: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1510: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1511: `Harnessimp: look skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On all the skulls you notice that there is a three inch hole in the
forehead. All the bones are broken and old.

<<20>>
```

</details>

### Step 1512: `Harnessimp: goto 7204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The Lair [Room 7204]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce.

<<20>>
```

</details>

### Step 1513: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1514: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1515: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1516: `Harnessimp: look skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On all the skulls you notice that there is a three inch hole in the
forehead. All the bones are broken and old.

<<20>>
```

</details>

### Step 1517: `Harnessimp: goto 7205`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Lair [Room 7205]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce.
The junior mindflayer is here, watching you carefully from the corner.

<<20>>
```

</details>

### Step 1518: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1519: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1520: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1521: `Harnessimp: look skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On all the skulls you notice that there is a three inch hole in the
forehead. All the bones are broken and old.

<<20>>
```

</details>

### Step 1522: `Harnessimp: goto 7206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The lair. [Room 7206]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce.
     A strange white skull lies on the floor looking at you.

<<20>>
```

</details>

### Step 1523: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1524: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1525: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1526: `Harnessimp: look bones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
All the bones are broken and old.

<<20>>
```

</details>

### Step 1527: `Harnessimp: goto 7207`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The lair. [Room 7207]
  On the floor you see a lot of human decay, like bones and skulls. You also
see a lot of slime. On the wall is a torch sitting in its sconce.
The junior mindflayer is here, watching you carefully from the corner.

<<20>>
```

</details>

### Step 1528: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1529: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The torch is bolted to the sconce and the sconce to the wall.

<<20>>
```

</details>

### Step 1530: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1531: `Harnessimp: look skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On all the skulls you notice that there is a three inch hole in the
forehead. All the bones are broken and old.

<<20>>
```

</details>

### Step 1532: `Harnessimp: goto 7208`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The lair entrance. [Room 7208]
  You are in a dry part of the sewer. To the north is a wooden door, you
can see some slime at the lower part of the door. You also see some skulls
and some broken bones.

<<20>>
```

</details>

### Step 1533: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1534: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The slime is slimy and uninteresting.

<<20>>
```

</details>

### Step 1535: `Harnessimp: goto 7215`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The half-wet drain. [Room 7215]
  You are in a sewer drain where the floor is covered with water. To the north
it looks more dry, south however the drain runs down into some water.
An ugly wererat is here, looking at you with a strange flick in his eyes.

<<20>>
```

</details>

### Step 1536: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1537: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The water is dirty but it looks like you would be able to swim in it.

<<20>>
```

</details>

### Step 1538: `Harnessimp: goto 7217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The half-dry drain. [Room 7217]
  You are in a half-dry sewer drain. To the north the drain runs a little bit
downwards into some water to the east you can see a small hole. To the west
you see another drain.
An ugly wererat is here, looking at you with a strange flick in his eyes.

<<20>>
```

</details>

### Step 1539: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1540: `Harnessimp: look hole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Through the hole you can just make out a very small room.

<<20>>
```

</details>

### Step 1541: `Harnessimp: look water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The water is dirty but it looks like you would be able to swim in it.

<<20>>
```

</details>

### Step 1542: `Harnessimp: goto 7222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sewer drain. [Room 7222]
  You are in a drain, with some slimy water on the floor.

<<20>>
```

</details>

### Step 1543: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1544: `Harnessimp: look slimy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The water floats to the east from here.

<<20>>
```

</details>

### Step 1545: `Harnessimp: goto 7231`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The strange sewer [Room 7231]
  You are in an ordinary sewer except for a lot of scratches on the sewer wall,
ad a lot of debris on the floor.

<<20>>
```

</details>

### Step 1546: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1547: `Harnessimp: look debris`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a lot of organic decay on the floor.

<<20>>
```

</details>

### Step 1548: `Harnessimp: goto 7280`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The entrance. [Room 7280]
  You are in a very dark room. You notice that some faces are
staring at you from inside the walls. In the middle of the room
there is a small altar. To the north there is a small round
door.
A horrifying mudmonster is slowly evolving from the mud ...

<<20>>
```

</details>

### Step 1549: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1550: `Harnessimp: look triangle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The triangle is filled with small symbols in a language you have
never seen before.

<<20>>
```

</details>

### Step 1551: `Harnessimp: look altar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This altar are very special. Faces are smiling from it. There
is a triangle in top of it.

<<20>>
```

</details>

### Step 1552: `Harnessimp: goto 7281`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The corridor. [Room 7281]
  The corridor is glowing oppressively in a red hue. You can hear wailing
through an open black hole to the east. To the south there is a round door.
A horrifying mudmonster is slowly evolving from the mud ...
A horrifying mudmonster is slowly evolving from the mud ...

<<20>>
```

</details>

### Step 1553: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1554: `Harnessimp: look walls`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The walls look alive.

<<20>>
```

</details>

### Step 1555: `Harnessimp: look red`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The red light glows from the walls.

<<20>>
```

</details>

### Step 1556: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The door is completely round without a keyhole.

<<20>>
```

</details>

### Step 1557: `Harnessimp: goto 7282`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Realm of lost souls [Room 7282]
  You are standing in nothing. All around you there are stars.
Sometimes a shadow flies closely by you, wailing very loudly.
To the north there is a small bright hole. To the west there is
a small red hole.

<<20>>
```

</details>

### Step 1558: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1559: `Harnessimp: look shadow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The shadow looks like a man in great pain.

<<20>>
```

</details>

### Step 1560: `Harnessimp: goto 7283`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The T-crossing [Room 7283]
  You are in a small hallway. There are doors to the east and to
the west. To the south there are a black hole. There is writing
in the wall. Wails can be heard from the south.

<<20>>
```

</details>

### Step 1561: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1562: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The writing says 'The one to the east, belongs to the beast.
To the west you will surely END your quest!'.

<<20>>
```

</details>

### Step 1563: `Harnessimp: goto 7284`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The firedeath [Room 7284]
  This room is very hot. There are flames surrounding you.  You can
see no exits at all!  Skeletons are lying all over the floor.

<<20>>
```

</details>

### Step 1564: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1565: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The writing says 'A pray to the GODS will not be heard, though
the only exit is death..... Mother, I love you'.

<<20>>
```

</details>

### Step 1566: `Harnessimp: look skeletons`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The skeletons looks like they had suffered the death of hunger.
One of them looks like he has written something at the wall.

<<20>>
```

</details>

### Step 1567: `Harnessimp: goto 7285`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The tortureroom. [Room 7285]
  You are standing in a middle of a square room. Along the walls skeletons
are hanging in rusty chains. In the middle of the room there is a big metal
box, covered with dust. To the south you can just make out a small exit.
The huge hungry-looking sewer rat sits here.

<<20>>
```

</details>

### Step 1568: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1569: `Harnessimp: look big`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The metal box is covered with dust. You notice that is once has been
filled with coal, as you see some of them.

<<20>>
```

</details>

### Step 1570: `Harnessimp: look skeletons`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
When you look at the skeletons, you can see that they once had been in great
pain. They are hanging in their arms, and some of them has been killed
with a sharp instrument.

<<20>>
```

</details>

### Step 1571: `Harnessimp: goto 7301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The Entrance to the Realm of silence [Room 7301]
  This is an utterly silent place. As you look around you see that there
hasn't been a living thing in a long time. The dust lies here in a thick
layer on the floor and on the furniture. On the wall hangs a bleak and
worn tapestry. A winding stone staircase leads up into darkness. On the
wall to the west you can see a huge torch stuck into the solid rock.
A large portcullis blocks your way to the north.

<<20>>
```

</details>

### Step 1572: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1573: `Harnessimp: look stairs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This looks as if it has been standing here for at least 12 centuries. It's
Very worn and cracks in the surface mingle with the cores of mineral that
penetrates the rock from which these steps are chiselled.

<<20>>
```

</details>

### Step 1574: `Harnessimp: look torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This VERY old torch looks as if it has burned for ages, yet no traces of
the searing flame can be seen on it!

<<20>>
```

</details>

### Step 1575: `Harnessimp: look portcullis`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This seems like an exceptionally heavy gate, made of thick iron.

<<20>>
```

</details>

### Step 1576: `Harnessimp: goto 7400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cave entrance [Room 7400]
  You are standing in the cave entrance. It is very dark
down here. There is writing at the wall. There is an exit
to the north. A stairway leads up.

<<20>>
```

</details>

### Step 1577: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1578: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The writing says 'BEWARE adventurer!'

<<20>>
```

</details>

### Step 1579: `Harnessimp: goto 7403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Cave T-cross [Room 7403]
  You are standing in a mud-like substance. The smell here is
awful, it is rotten. To the west you can see some light.
A horrifying mudmonster is slowly evolving from the mud ...

<<20>>
```

</details>

### Step 1580: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1581: `Harnessimp: look worms`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The worms are purple. They do not look edible.

<<20>>
```

</details>

### Step 1582: `Harnessimp: look mud`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
When you examine the mud, you notice small worms crawling
around.

<<20>>
```

</details>

### Step 1583: `Harnessimp: goto 7404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Cave turning-point [Room 7404]
  The mud are getting deeper. You are wondering, 'Would
it be an idea to leave, before I disappear?'. To the
south you notice a flat round stone are blocking the
way. To the west you can see mud.

<<20>>
```

</details>

### Step 1584: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1585: `Harnessimp: look flat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The stone looks very uninteresting. BUT as you are
about to turn away, you see a lightstribe coming
through a small hole. Conclusion: The stone is movable.

<<20>>
```

</details>

### Step 1586: `Harnessimp: goto 7405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The secret room [Room 7405]
  There is dust all over the place. It looks like nobody
has been here for ages. In the middle of the room you see
a socket with a crystal globe. The globe glows with a
pulsing light. To the north you see a stone door. To the
south you see a grey block.

<<20>>
```

</details>

### Step 1587: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1588: `Harnessimp: look crystal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The crystal globe is glowing with a pulsing light. It
looks like there is smoke inside it.

<<20>>
```

</details>

### Step 1589: `Harnessimp: look socket`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The socket looks like the work of a dwarf. It is VERY beautiful.

<<20>>
```

</details>

### Step 1590: `Harnessimp: goto 7410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The small room [Room 7410]
  As you look around you notice a small statue. There are
exits to the west and to the east.

<<20>>
```

</details>

### Step 1591: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1592: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is a statue of a imp, pointing to the west. The imp
looks like a man with horns and a tail.

<<20>>
```

</details>

### Step 1593: `Harnessimp: goto 7411`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The stalagmite cave [Room 7411]
  You are standing in a stalagmite cave. Water is dripping
from the walls. It is very cold in here.

<<20>>
```

</details>

### Step 1594: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1595: `Harnessimp: look stalagmite`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stalagmites are very tall, and looks very beautiful.

<<20>>
```

</details>

### Step 1596: `Harnessimp: goto 7415`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The blind end room [Room 7415]
  This room is obviously a blind end. To the north you see
a primitive picture.

<<20>>
```

</details>

### Step 1597: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1598: `Harnessimp: look primitive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see some persons dancing around a huge sun. The
sun is about 7 feet in diameter, which shows the size
of the picture.

<<20>>
```

</details>

### Step 1599: `Harnessimp: goto 7417`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The square lair [Room 7417]
  You are standing in the south-east part of the lair. You can
see a skeleton lying at the wall.

<<20>>
```

</details>

### Step 1600: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1601: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks like a adventurer who wasn't lucky. You better
watch out-

<<20>>
```

</details>

### Step 1602: `Harnessimp: goto 7418`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The square lair [Room 7418]
  You are standing in the north-east part of the lair. You see
a sign at the wall

<<20>>
```

</details>

### Step 1603: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1604: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sign says 'Gods of War I call you, my sword is by my side,
               I seek a light free from all false pride'
                       Reyemle Grug.....

<<20>>
```

</details>

### Step 1605: `Harnessimp: goto 7419`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The square lair [Room 7419]
  You are standing in the north-west part of the lair. Here's
another sign. There are a exit from the lair to the north.
Jones 'Cruncher' the ettin is standing here glaring at you.

<<20>>
```

</details>

### Step 1606: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1607: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sign says 'I'm wandering around in a everlasting tale,
               seeking the light to regain my pride
                           Corama...

<<20>>
```

</details>

### Step 1608: `Harnessimp: goto 7420`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The lair end [Room 7420]
  You can see a table in front of you. It's very dusty.
Around the table five skeletons are siting. Exits are
north and east.

<<20>>
```

</details>

### Step 1609: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1610: `Harnessimp: look dragon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
it looks like a silver dragon. It is nailed onto the table.
The dragon sits on a red dragon that looks dead. But the
eyes of the red dragon is glowing pulsating red. You feel
drained.

<<20>>
```

</details>

### Step 1611: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You can see that they have been killed in some sort of way. Not
by sword or club.

<<20>>
```

</details>

### Step 1612: `Harnessimp: look table`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the table there is dust, in the center there is a small statue of a
Dragon sleeping.

<<20>>
```

</details>

### Step 1613: `Harnessimp: goto 7424`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Circular hall. [Room 7424]
  You are standing in round hall. To the north, east and south you
can see a stone head hanging on the walls.
Herald 'Mouse-Killer' the ettin is standing here looking confused at you.

<<20>>
```

</details>

### Step 1614: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1615: `Harnessimp: look blue`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This looks like a good dragon

<<20>>
```

</details>

### Step 1616: `Harnessimp: look red`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This looks like a neutral dragon

<<20>>
```

</details>

### Step 1617: `Harnessimp: look green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This looks like a evil dragon

<<20>>
```

</details>

### Step 1618: `Harnessimp: look head`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
When you study the faces of the heads you see that it
is faces of dragons. The face to the north is red, the
face to the east is green and the face to the south is
blue.

<<20>>
```

</details>

### Step 1619: `Harnessimp: goto 7426`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The crossing [Room 7426]
  You are standing in a crossing of hallways. You can leave this place
in every direction, except up and down. In the dust you notice strange
footprints.

<<20>>
```

</details>

### Step 1620: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1621: `Harnessimp: look footprints`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You have never seen this kind of footprints before!

<<20>>
```

</details>

### Step 1622: `Harnessimp: goto 7427`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The L-shaped room [Room 7427]
  You are standing in a L-shaped room. You can hear noises from the long
tunnel to the east. You can feel fear! A sign is hanging on the wall.

<<20>>
```

</details>

### Step 1623: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1624: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The sign says 'DANGER!!'.

<<20>>
```

</details>

### Step 1625: `Harnessimp: goto 7429`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The burned room [Room 7429]
  You are in a room, which once had been quite burned.
There is writing on the wall.
The chreffn are crawling here, looking around with their yellow eyes.

<<20>>
```

</details>

### Step 1626: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1627: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The writing says 'DANGER!!!'

<<20>>
```

</details>

### Step 1628: `Harnessimp: goto 7430`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wind tunnel [Room 7430]
  You are standing in a tunnel. Above you, you can feel
a breeze.

<<20>>
```

</details>

### Step 1629: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1630: `Harnessimp: look breeze`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The breeze comes from a hole above you. NO way to get up
there.

<<20>>
```

</details>

### Step 1631: `Harnessimp: goto 7431`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The glittering room [Room 7431]
  This room are all bright. In the walls you can see some
silver. Exits are: West, east and south.

<<20>>
```

</details>

### Step 1632: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1633: `Harnessimp: look glitter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The glittering silver looks like it is INSIDE the walls.

<<20>>
```

</details>

### Step 1634: `Harnessimp: goto 7432`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The secret passageroom [Room 7432]
  You have entered a tiny room. There WAS an exit down, and an
exit to the west.

<<20>>
```

</details>

### Step 1635: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1636: `Harnessimp: look down`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A sign is blocking the way. It says 'we have closed an entrance to DEATH'

<<20>>
```

</details>

### Step 1637: `Harnessimp: goto 7433`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
End of long tunnel [Room 7433]
  You are at a end of a long tunnel. Right in front of you,
you can see a grey mass. To the east you can see a tremendous
long tunnel, but you know that, you has just been there.

<<20>>
```

</details>

### Step 1638: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1639: `Harnessimp: look grey`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The mass is nothing but a mass, but it is quite suspicious!

<<20>>
```

</details>

### Step 1640: `Harnessimp: goto 7435`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Dark tunnel [Room 7435]
  You are standing in a dark tunnel. It continues to the north
and to the south. Bones are spread on the floor
The guardian naga looks kindly at you.

<<20>>
```

</details>

### Step 1641: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1642: `Harnessimp: look bones`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
it looks like bones of a human.

<<20>>
```

</details>

### Step 1643: `Harnessimp: goto 7438`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
South-eastern part of basilisks cave [Room 7438]
  There are a very small hole in wall, from where the smoke
are coming from. Otherwise it is pitch dark. Exits are north
and west.

<<20>>
```

</details>

### Step 1644: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1645: `Harnessimp: look hole`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's a small hole. About 1 feet in diameter.

<<20>>
```

</details>

### Step 1646: `Harnessimp: goto 7439`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North-western part of basilisks cave [Room 7439]
  You can see some hay spread on the floor. The smell is awful here,
and it makes you feel sick.  The basilisk sleeps here.
Watch out ... Maybe it is not far away.
     A backpack stands upright here.
The scaled basilisk crawls towards you slowly.

<<20>>
```

</details>

### Step 1647: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1648: `Harnessimp: look hay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The hay is very dirty. The smell of it makes you feel sick.

<<20>>
```

</details>

### Step 1649: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16514, port 16514.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1650: `Harnessimp: rngseed 9042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1651: `Harnessimp: goto 7901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Southern end of the hall [Room 7901]
  You are standing in a vast hall that is dimly lit, but wherefrom the
light comes, is a mystery. The walls seem to radiate warmth and give
the pleasant feeling of being welcome here. A large portrait is hanging
on one of the walls. A large wooden staircase leads up into the tower.
To the east there is a high passage away from the hall. This ends
shortly after by a tall oak door. The enormous hall extends further
north from here. To the south you can see a huge, and VERY heavy-
looking iron-wrought door. It looks like this is the only exit from
this magnificent old house. To the west you can see a large ashen door.

<<20>>
```

</details>

### Step 1652: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1653: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They read "LIBRARY".

<<20>>
```

</details>

### Step 1654: `Harnessimp: look runes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These runes are utterly strange to you, but you are in luck today: Under
the runes you can just make out a sentence in Common. It goes : " Stay out,
if you treasure your life. That is if you are mortal.".

<<20>>
```

</details>

### Step 1655: `Harnessimp: goto 7902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Redferne's Library [Room 7902]
  This is truly a magnificent place! Books and scrolls lie together on every
shelf. A large globe, with the map of the Mud-world upon it, stands in the
dimly lit north-western corner of the room. Two large and comfortable-
looking leather arm-chairs adorn the center of the library together with
a huge oak desk. Dim light radiates from an enormous crystal chandelier
hanging down from the ceiling approximately 10 feet off the floor. To the
east there is a great old ashen door. A large glass window is set in the
west wall.

<<20>>
```

</details>

### Step 1656: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1657: `Harnessimp: look river`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a large and winding river cut through the landscape, starting at an
enormous inland lake, it seeps through Midgaard and finally ends up in the
Grand Sea on the West-coast of the land.

<<20>>
```

</details>

### Step 1658: `Harnessimp: look out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The clouds muster and form the ground on which this entire building is set.
Through the thinnest of the clouds you can just make out MIDGAARD with all
it's magnificent activity.

<<20>>
```

</details>

### Step 1659: `Harnessimp: look window`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These windows are really BIG! They reach from about 20 inches above the
floor to approximately 10 inches under the ceiling. If you try and
"look out", you might see what might lie beyond these windows.

<<20>>
```

</details>

### Step 1660: `Harnessimp: look chairs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These two chair are exactly alike one another. They look incredibly
comfortable. They're both made from old leather, and yet they seem so worn
that they can be nothing but a perfect place for a long needed rest.

<<20>>
```

</details>

### Step 1661: `Harnessimp: look midgaard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a small speck with woods on the west from it, plains to the east
from it and mountains to the north from it. To the south from it you can
see a thin trail lead to a large castle. Finally you notice a rather large
river pour in from the east and go through Midgaard in the middle.

<<20>>
```

</details>

### Step 1662: `Harnessimp: look globe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see a large world map stretch out on the enormous globe. It has towns
drawn in every spot available for such. In the middle of the map you can
spot a large town with the name 'MIDGAARD' written over it. The rest is
mountains, woods, plains and water.

<<20>>
```

</details>

### Step 1663: `Harnessimp: goto 7905`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Sitting room of Naris [Room 7905]
  You are standing in the middle of a really comfortable place. The walls are
decorated with paintings of smiling Kings and Queens. The most attractive
picture is one of a Prince in shiny armour. By one of the walls there is an
old arm-chair. The only exit is through the aspenwood door to the east.

<<20>>
```

</details>

### Step 1664: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1665: `Harnessimp: look chair`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is truly a wonderful relic of the past. In it is a large cushion.

<<20>>
```

</details>

### Step 1666: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 889, port 889.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1667: `Harnessimp: rngseed 9045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9045.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1668: `Harnessimp: goto 3701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3701]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The exits are west and south.  A small plaque is on the
wall.
(White Aura) An acolyte of Zump welcomes you to mud school.

<<20>>
```

</details>

### Step 1669: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1670: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Equipment check time!  Type 'EQUIPMENT' to see your current equipment.  Right
now, you have just a vest, a shield, and a weapon.  As you go through Mud
School you will acquire a complete set of equipment.

To pick up items on the ground as you see them, type 'GET item'.
To wear a piece of armor, type 'WEAR item'.
To hold a light source, type 'HOLD item'.
To wield a weapon, type 'WIELD weapon'.
To wear, hold, and wield everything you have, type 'WEAR ALL'.
To stop using a piece of equipment, type 'REMOVE item'.
Finally, to see the items in your inventory, type 'INVENTORY'.

When you are ready to continue, go west.

<<20>>
```

</details>

### Step 1671: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This zone (Mud School) is created by Hatchet for any Merc Mud.
Copyright 1992, 1993.

<<20>>
```

</details>

### Step 1672: `Harnessimp: goto 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Center Room [Room 3702]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  Exits lead in ALL directions.

<<20>>
```

</details>

### Step 1673: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1674: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
This is the direction practicing room.  The directions you can go in any
room are: north, south, east, west, up, or down.  Of course, not all rooms
have all exits available.

To see the obvious exits in a room, type 'EXITS'.

Sometimes doors are closed, or locked, or secret.  Then you have to notice
clues in the room description, or try going into that direction and seeing
if you bump into a door.

Try going into each direction from here.  When you are done, go NORTH.

<<20>>
```

</details>

### Step 1675: `Harnessimp: goto 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3703]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  Exits lead north and south.

<<20>>
```

</details>

### Step 1676: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1677: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Since you are here, let us have another lesson.  You can see the statistics on
yourself by typing 'SCORE'.  Do that right now.  At higher levels, 'SCORE'
gives you more information.

<<20>>
```

</details>

### Step 1678: `Harnessimp: goto 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3704]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The only exit is east.

<<20>>
```

</details>

### Step 1679: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1680: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Just go east to the central room.

<<20>>
```

</details>

### Step 1681: `Harnessimp: goto 3705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3705]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The only exit is north.

<<20>>
```

</details>

### Step 1682: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1683: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Just go north to the central room.

<<20>>
```

</details>

### Step 1684: `Harnessimp: goto 3707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3707]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The only exit is up.

<<20>>
```

</details>

### Step 1685: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1686: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Just go up to the central room.

<<20>>
```

</details>

### Step 1687: `Harnessimp: goto 3708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3708]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The only exit is down.

<<20>>
```

</details>

### Step 1688: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1689: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Just go down to the central room.

<<20>>
```

</details>

### Step 1690: `Harnessimp: goto 3709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3709]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  Exits reach west and down.

<<20>>
```

</details>

### Step 1691: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1692: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (18 lines).

<details><summary>output</summary>

```text
Welcome to combat training.

The first lesson is knowing whom to fight.  Use the command 'CONSIDER' to
consider killing a monster.  Avoid fighting monsters that will kill you
easily.

The second lesson is running away.  There is a monster in the room down.
He is too strong for you to kill, but he won't kill you.  So go 'DOWN' from
here, then 'CONSIDER' him, then 'KILL' him.  After a while, type 'FLEE' to
escape from him.

You can also set your character to flee automatically with the 'WIMPY' command.
Type 'HELP WIMPY' to find out more about 'WIMPY'.

After you flee, you will be back in this room.  When you are ready to go on
to the next station, go 'WEST'.

<<20>>
```

</details>

### Step 1693: `Harnessimp: goto 3710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Blob Cage [Room 3710]
  You are in a smelly cage.  Strangely, the walls are still clean!
You see a sign here.  The only exit is up.
The blob is here, waiting to eat you up.

<<20>>
```

</details>

### Step 1694: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1695: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Remember, don't fight the blob to the finish!  Just type 'KILL BLOB', then
when you are fighting, type 'FLEE', until you flee and are out of here.

<<20>>
```

</details>

### Step 1696: `Harnessimp: goto 3711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3711]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.

<<20>>
```

</details>

### Step 1697: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1698: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Welcome to the next station.  Here, you will actually fight real monsters,
without fleeing!  Kill every mob, since they hold some equipment you need.
To start, go down.

<<20>>
```

</details>

### Step 1699: `Harnessimp: goto 3712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Cage Room [Room 3712]
  You are in the cage room.  All around are 4 cages.  Light fluoresces off the
ceiling in soft white tones.  Of course, there is a big sign on the wall.
Exits lead into the cardinal directions plus down.
(White Aura) An adept of the mighty goddess Satin is here, contemplating your progress.

<<20>>
```

</details>

### Step 1700: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1701: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text
Welcome to the cage room.  The adepts of mud school have captured some
monsters for you to kill.  In the four cages are four monsters of various
types.  Kill them all!

After you kill each monster, get all of the equipment from their corpses
with the command 'GET ALL CORPSE'.  You can then use the command 'WEAR ALL'
to wear your newly won equipment.

When you are done with the corpse, 'SACRIFICE CORPSE' to give it to your God.
God will reward you for this.

Between combat, you may need to rest or sleep to regenerate hit points.
You can 'REST' to regenerate hit points, or you can 'SLEEP'.  'SLEEP' will
refresh you faster than 'REST', but you will be less aware of your
surroundings.

<<20>>
```

</details>

### Step 1702: `Harnessimp: goto 3713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Cage [Room 3713]
  You are in a cage.  Blood and gore are everywhere.  The keepers must be lax
in the upkeep here!  There is a sign on the wall.  The only exit is south.
There is an aggressive monster leashed here.

<<20>>
```

</details>

### Step 1703: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1704: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There is an aggressive monster in this room.  Kill him and get out of here
fast!  Remember to loot and sacrifice the corpse.

<<20>>
```

</details>

### Step 1705: `Harnessimp: goto 3714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Cage [Room 3714]
  You are in a cage.  Blood and gore are everywhere.  The keepers must be lax
in the upkeep here!  There is a sign on the wall.  The only exit is east.
There is a wimpy aggressive monster leashed here.

<<20>>
```

</details>

### Step 1706: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1707: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There is a wimpy, aggressive monster in this room.  Kill him and get out of
here fast!  Remember to loot and sacrifice the corpse.

<<20>>
```

</details>

### Step 1708: `Harnessimp: goto 3715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Cage [Room 3715]
  You are in a cage.  Blood and gore are everywhere.  The keepers must be lax
in the upkeep here!  There is a sign on the wall.  The only exit is north.
There is a wimpy monster leashed here.

<<20>>
```

</details>

### Step 1709: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1710: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There is a wimpy monster in this room.  Kill him and get out of here fast!
Remember to loot and sacrifice the corpse.

<<20>>
```

</details>

### Step 1711: `Harnessimp: goto 3716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Cage [Room 3716]
  You are in a cage.  Blood and gore are everywhere.  The keepers must be lax
in the upkeep here!  There is a sign on the wall.  The only exit is west.
There is a monster leashed here.

<<20>>
```

</details>

### Step 1712: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1713: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
There is a monster in this room.  Kill him and get out of here fast!
Remember to loot and sacrifice the corpse.

<<20>>
```

</details>

### Step 1714: `Harnessimp: goto 3717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3717]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  Find your own exit here.

<<20>>
```

</details>

### Step 1715: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1716: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
By now, you must be hungry and thirsty.  Time to buy groceries!
To the south is a store.  Inside the store, you can use these commands:

    BUY    Buy an item
    LIST   List what is for sale

After buying some food and drink, you can 'EAT' and 'DRINK' it.

After that, find the next exit yourself.

<<20>>
```

</details>

### Step 1717: `Harnessimp: goto 3718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The Store in Mud School [Room 3718]
  You are in a cramped room.  Stacked neatly on shelves everywhere are items
and packages.  Light fluoresces off the ceiling in soft white tones.  Of
course, there is a sign on the wall.  The only exit is north.
(White Aura) An adept of Selene is here, grinning and selling you things.

<<20>>
```

</details>

### Step 1718: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1719: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The sign reads:

   Buy   - Buy something from the storekeeper.
   List  - The storekeeper will tell you what's for sale.
   Value - The storekeeper will tell you how much he will give to you for
           that item.
   Sell  - Sell that item to the storekeeper.

<<20>>
```

</details>

### Step 1720: `Harnessimp: goto 3719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3719]
  You are in a square white room.  The walls are all blank, with no windows.
Light fluoresces off the ceiling in soft white tones.  Of course, there is a
sign on the wall.  The exits are north and west, with a door to the east.

<<20>>
```

</details>

### Step 1721: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1722: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
North of you is a dark room.  I hope you still have the lantern!  If not,
you have to back to the store and buy one.

In the room is a monster with a key that you need.  After killing the
monster and getting the key, come back here, UNLOCK EAST, OPEN EAST,
and continue east.

<<20>>
```

</details>

### Step 1723: `Harnessimp: goto 3721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The End of Mud School! [Room 3721]
  This is a very bright room, with a marble pedestal in the center.  Behind
the pedestal stands a person cloaked in Silver.  Tapestries flow from every
wall, and you feel very happy to be here right now.  There is a big sign here.
The only exit is on the other side of the gate north of you.
(White Aura) An adept of Alander is here, smiling at you.
The hideous diploma beast is here, holding your graduation present!

<<20>>
```

</details>

### Step 1724: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1725: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
You have graduated from Mud School!  Take your diploma...if you can.
Go 'NORTH' from here to visit our arena.  There are plenty of low-level
monsters, but DON'T attack other players.

If you want to go directly back to the temple at any time, type 'RECALL'.

Don't forget to type save to protect your character.  You won't be saved after
quitting until you reach level 2, so also type save before you type quit.

If you need more help during the game, type 'HELP'.  If you see something
wrong or have comments, use 'BUG', 'IDEA', or 'TYPO' to report them.

May your visit here be ... mercenary.

<<20>>
```

</details>

### Step 1726: `Harnessimp: goto 3734`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Center of Arena [Room 3734]
  You are in the Arena.  Remember, if you wish to get out of this Arena, just
go up.  Ceilings can barely be seen in this huge Arena.  You feel as if you are
being watched by some divine being.  There is a BIG SIGN here.
A rabbit is bouncing around here.

<<20>>
```

</details>

### Step 1727: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1728: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Those with high bravery or low senses of cautiousness might wish to go below
to the Dungeon.  However, know that there are aggressive monsters down there,
and there is no quick escape back out of here when you are in the dungeon.

<<20>>
```

</details>

### Step 1729: `Harnessimp: goto 3757`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
A Room in Mud School [Room 3757]
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).

<<20>>
```

</details>

### Step 1730: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1731: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
To find out your attributes, type 'score'.  You can improve your attributes
in Furey's Training Room to the west.  You can practice your skills and spells
in Zump's Guild Room to the east.  You can continue through mud school by
going north.

If you are a new character, you should go 'WEST' from here, train your
abilities, and then come back here and go 'NORTH'.

<<20>>
```

</details>

### Step 1732: `Harnessimp: goto 3758`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Furey's Training Room [Room 3758]
  You are in Furey's Training Room.  Around you are all sorts of physical
and mental training tools.  The whole room is filled with magic, holiness,
and sweat.  There is a sign on the wall.
(White Aura) An adept of Furey is here, training young students.

<<20>>
```

</details>

### Step 1733: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1734: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Welcome to Furey's Training Room.  Here you can train your attributes.  To
train an attribute, you need enough practices.  To find out how many practice
sessions you have, type 'train' while you are in this room.  To train for a
specific attribute, type 'train <attr>' where attr is the first 3 letters of
the attribute you want increased.  Type 'help train' for more information.

<<20>>
```

</details>

### Step 1735: `Harnessimp: goto 3759`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Zump's Guild Room [Room 3759]
  You are in a room filled with weapons, books, and many combat dummies, some
cut and stabbed many times, others burnt to a crisp.  The room is filled with
sweat and an aura of magic.  There is a sign on the wall.
(White Aura) The priest of Circe is ready to help you practice.

<<20>>
```

</details>

### Step 1736: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1737: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Welcome to Zump's Guild Room.  Here you will learn your skills and spells.
To find out what skills and spells you can practice and how many practice
sessions you have, type 'practice'.  To practice the specific skill, type
'practice <skill>', where 'skill' is the skill or spell you wish to practice.
Practicing increases the amount you know of that skill or spell, up to a
certain maximum.  When you have practiced all you wish to practice, go west.

<<20>>
```

</details>

### Step 1738: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3604, port 3604.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1739: `Harnessimp: rngseed 9046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9046.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1740: `Harnessimp: goto 109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Smurfy Road [Room 109]
  A smurfy well lies here in the middle of Smurfy Road.  A fence separates
the smurfs from harm to the north.  A berry patch is to the east.  Smurfy
Road continues to to the south and west.
     A small smurfy well is here.
A smurf is singing and walking along.

<<20>>
```

</details>

### Step 1741: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1742: `Harnessimp: look smurfy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small well is here.  Just the right size if you're a smurf.  But big
enough for you to get some water from.  I'm sure the smurfs wont mind.

<<20>>
```

</details>

### Step 1743: `Harnessimp: rngstat`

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

### Step 1744: `Harnessimp: rngseed 9048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9048.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1745: `Harnessimp: goto 10401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Stone Archway [Room 10401]
  This is a ancient stone archway. Various faces of demons and other grim
pictures are painted onto it. Stone gargoyles and demons glare down at
you from atop the arch.
There is a bronze plaque above the archway.

<<20>>
```

</details>

### Step 1746: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1747: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
***************
Descent to Hell
***************

You just GO TO HELL!!!!
*chuckle*

Made for levels 30-50

Brought to you by Strahd

<<20>>
```

</details>

### Step 1748: `Harnessimp: goto 10404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Landing [Room 10404]
  This landing has been scorched as if a large brushfire had swept through it.
Bits of ash and burnt vegetation cover everything.  The walls and floor are
flawlessly smooth, and the ceiling is covered with carved faces and ancient
symbols and runes.
Large, black iron gates tower over you to the west.
You see a large gateway to the west.

<<20>>
```

</details>

### Step 1749: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1750: `Harnessimp: look gates`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These black iron gates are covered with grotesque faces and other
creatures in various poses and acts of violence and lust. The gates
make your blood run cold...

<<20>>
```

</details>

### Step 1751: `Harnessimp: goto 10405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Gateway to Hell [Room 10405]
  You stand next to the very gateway of Hell. You are surrounded by
the sounds of torture and pain. Screams pierce the air and rattle your
nerves. Displays of the treats of Hell are in all directions.
A large black iron gates tower over you to the east.
A Guardian of Hell stands here, keeping you the Hell out.
A Guardian of Hell stands here, keeping you the Hell out.

<<20>>
```

</details>

### Step 1752: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1753: `Harnessimp: look gates`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These black iron gates are covered with grotesque faces and other
creatures in various poses and acts of violence and lust. The gates
seem to make your blood run cold...

<<20>>
```

</details>

### Step 1754: `Harnessimp: goto 10423`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Room of Lost Souls [Room 10423]
  This looks like a waiting room or sorts. Dust and cobwebs are everywhere.
Wooden benches line the walls. A digital number sign is posted on the wall.
It currently reads, 'Now Serving Number 1'.
A ticket dispenser is bolted to the wall.
A lost soul stands here looking lost.

<<20>>
```

</details>

### Step 1755: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1756: `Harnessimp: look dispenser`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is one of those red ticket dispensers that never seem to work right.

<<20>>
```

</details>

### Step 1757: `Harnessimp: goto 10424`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Room of Lost Souls [Room 10424]
  This looks like a waiting room or sorts. Dust and cobwebs are everywhere.
Wooden benches line the walls. A digital number sign is posted on the wall.
It currently reads, 'Now Serving Number 1'.
A ticket dispenser is bolted to the wall.
A lost soul stands here looking lost.

<<20>>
```

</details>

### Step 1758: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1759: `Harnessimp: look dispenser`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is one of those red ticket dispensers that never seem to work right.

<<20>>
```

</details>

### Step 1760: `Harnessimp: goto 10495`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
Small Altar [Room 10495]
  This is the private prayer room of the high priest. a small altar stands
against the west wall. Evil symbols and pictures are plastered everywhere.
The new propaganda posters for Hell are posted behind the altar.
You see a blackened hall to the east.
A bowl of blood sits on the altar.

<<20>>
```

</details>

### Step 1761: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1762: `Harnessimp: look poster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Don't go to heaven....They're boring....

***GO TO HELL!!!****

You'll be damned if you don't  ;)

<<20>>
```

</details>

### Step 1763: `Harnessimp: goto 10500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Administration of Hell [Room 10500]
  This is the entrance to the Administration offices of Hell. The secretaries
desk sits quietly in the middle of the room. To the south is a metal door
labeled, 'Authorized Personnel Only'
To the west is a large glass door.
There is a stairway down on the opposite side of the room.
There is a sign posted next to the stairs.
The Secretary of Hell sits here, watching the phones ring.

<<20>>
```

</details>

### Step 1764: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1765: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
****ATTENTION***
The Abyss is CLOSED for construction.

We will open for your painful pleasures

soon....

-Strahd-

<<20>>
```

</details>

### Step 1766: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 948, port 948.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1767: `Harnessimp: rngseed 9049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9049.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1768: `Harnessimp: goto 2801`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Wastedump [Room 2801]
  This room is filled with bone shards and fragments.  Something (or things)
very big lives here.  A small plaque is on the wall.
     A cracked piece of bone lies here.
(Hide) A guardian beast stares at you and snarls in rage.

<<20>>
```

</details>

### Step 1769: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1770: `Harnessimp: look plaque`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This zone (trollden) is created by MERC for any MERC Mud.
copyright 1992

<<20>>
```

</details>

### Step 1771: `Harnessimp: goto 2802`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Troll's Larder [Room 2802]
  This room has blood and grime all over the walls.  You see maggots and other
insects crawling up them.  The resident is definitely uncivilized.  Half-eaten
and rotting body parts scatter the floor, each having its own colony of flies,
worms, and maggots.
A roving beast is searching for prey.
(Hide) A fat worm scurries around, looking for food.
(Hide) A fat worm scurries around, looking for food.
A young troll is sitting down, chewing on a bone.
A young troll is sitting down, chewing on a bone.

<<20>>
```

</details>

### Step 1772: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1773: `Harnessimp: look Half-eaten`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
YUCK!  You find worms crawling in and out this poor unfortunate former human.

<<20>>
```

</details>

### Step 1774: `Harnessimp: goto 2804`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The Playpen [Room 2804]
  The walls are covered with blood (and body parts!?!?).  Plastered on the far
wall you see what looks like a human arm.  A half-eaten body lies here with
its chest ripped out.  The predator seems disinterested in it.
     A half eaten corpse is laying here
(Hide) A fat worm scurries around, looking for food.
A baby troll is playing Doctor with a cadaver.
A baby troll is playing Doctor with a cadaver.
A baby troll is playing Doctor with a cadaver.
A baby troll is playing Doctor with a cadaver.

<<20>>
```

</details>

### Step 1775: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1776: `Harnessimp: look arm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This reminds you of what a baby would do to its formula during dinnertime,
plastering it on the wall.

<<20>>
```

</details>

### Step 1777: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 933, port 933.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1778: `final drain`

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

- **No DRIFT START.** 40 rngcheck steps, and stock and port agree in every one.
- **Coverage (fix rounds 1 and 2, M1).** All 723 extra descriptions of 480 rooms, in area.lst order, reseeded per area. A script checked that each one's stock text appears in its `look` output: 723 of 723.
  - First the imp drops its own gear in room 1 (remove banner, vest, sword, shield; drop all; purge). do_look checks carried objects before the room's text (act_info.c 1116-1186), so its banner and map answered "look banner" (room 9652) and "look midgaard" (room 7902) before.
  - Each room is purged before its looks, so a mob or object no longer answers first (rooms 8310, 8735, 8754-8757, 7103, 7403).
  - A plain purge spares ACT_NOPURGE mobs (act_wiz.c 2560-2564). One such reset mob catches a look word: the bartender in room 9502 ("look bar"). It is purged by name.
  - A keyword word with a dot is looked up as "1.<word>". number_argument (interp.c 663-683) splits at the first dot, so "look 1.4.picture" reaches room 9501's "4.picture". The round-1 note that stock cannot show those four texts was wrong.
  - The looks use a word that no later 'E' block of the room shadows (_census.ed_keyword).
- **Fixed in round 1 (commit 686e7ab).** An empty extra description still matches (stock tests `pdesc != NULL`, act_info.c 1122, 1131, 1154, 1162 and 1180).
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** Port and runner at 516dd9e. The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches.
- 1778 steps, 1855 passes on each server.
