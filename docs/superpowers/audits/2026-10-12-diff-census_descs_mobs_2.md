# Differential run: `census_descs_mobs_2`

| | |
|---|---|
| Scenario | `census_descs_mobs_2` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 686e7ab |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1514, 1591 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 304 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 9026 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: load mob 2101 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: purge troll | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: load mob 2102 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: look ogre | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: purge ogre | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: load mob 2103 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: look gang | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: purge gang | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: load mob 2104 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: look bruiser | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: purge bruiser | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: load mob 2105 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: look gang | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: purge gang | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: load mob 2106 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: look patrolman | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: purge patrolman | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: load mob 2107 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: look vandal | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: purge vandal | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load mob 2108 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: look dog | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: purge dog | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load mob 2109 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: look punk | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: purge punk | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: load mob 2110 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: look gang | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: purge gang | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load mob 2111 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: look thug | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: purge thug | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 45 | Harnessimp: rngseed 9028 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: load mob 2300 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load mob 2301 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: load mob 2302 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: load mob 2303 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: load mob 2304 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load mob 2305 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load mob 2306 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load mob 2307 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load mob 2308 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: load mob 2309 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: load mob 2310 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: load mob 2311 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: load mob 2312 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: load mob 2313 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: load mob 2314 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: load mob 2315 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: load mob 2316 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: load mob 2317 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: load mob 2318 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: load mob 2319 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: load mob 2320 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: load mob 2321 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: load mob 2322 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: load mob 2323 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: load mob 2324 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: load mob 2325 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: load mob 2326 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: load mob 2327 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: load mob 2328 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: load mob 2329 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: load mob 2330 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: load mob 2331 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: load mob 2332 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: load mob 2333 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1362 / 1362 | same |
| 149 | Harnessimp: rngseed 9029 | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: load mob 8301 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: load mob 8302 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: load mob 8303 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load mob 8304 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: load mob 8305 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: load mob 8306 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: load mob 8307 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: load mob 8308 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: load mob 8309 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: load mob 8310 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: load mob 8312 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: load mob 8313 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: load mob 8314 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: load mob 8318 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: load mob 8319 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: load mob 8320 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: load mob 8321 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 448 / 448 | same |
| 202 | Harnessimp: rngseed 9030 | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: load mob 8000 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: load mob 8001 | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: load mob 8002 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: load mob 8003 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: load mob 8004 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: load mob 8005 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: load mob 8006 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: load mob 8007 | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: load mob 8008 | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: load mob 8009 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: load mob 8010 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: load mob 8011 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: load mob 8012 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 373 / 373 | same |
| 243 | Harnessimp: rngseed 9031 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: load mob 3500 | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: look wyvern | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: purge wyvern | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: load mob 3501 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: look goblin | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: purge goblin | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: load mob 3502 | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: look boy | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: purge boy | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: load mob 3503 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: look innkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: purge innkeeper | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: load mob 3504 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look bard | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: purge bard | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: load mob 3505 | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: look horseman | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: purge horseman | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: load mob 3506 | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: look goblin | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: purge goblin | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: load mob 3507 | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: look goblin | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: purge goblin | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 61 / 61 | same |
| 269 | Harnessimp: rngseed 9032 | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: load mob 5300 | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: load mob 5301 | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: load mob 5302 | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: load mob 5303 | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: load mob 5304 | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: load mob 5305 | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: load mob 5306 | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: load mob 5307 | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: load mob 5308 | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: load mob 5309 | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: load mob 5310 | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: load mob 5311 | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: load mob 5312 | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: load mob 5313 | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: load mob 5314 | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: load mob 5315 | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: load mob 5316 | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: load mob 5317 | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: load mob 5318 | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: load mob 5319 | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: load mob 5320 | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: load mob 5321 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: load mob 5322 | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: load mob 5323 | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: load mob 5324 | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: load mob 5325 | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: load mob 5326 | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: load mob 5327 | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: load mob 5328 | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: load mob 5329 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: load mob 5330 | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: load mob 5331 | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: load mob 5332 | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: load mob 5333 | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: load mob 5334 | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 886 / 886 | same |
| 376 | Harnessimp: rngseed 9033 | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: load mob 9401 | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: load mob 9402 | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: load mob 9403 | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: load mob 9404 | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: load mob 9405 | 1 (prompt) / 1 (prompt) |  | same |
| 390 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: load mob 9406 | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: load mob 9407 | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 104 / 104 | same |
| 399 | Harnessimp: rngseed 9034 | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: load mob 4000 | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: look python | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: purge python | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: load mob 4001 | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: look garter | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: purge garter | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: load mob 4002 | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: purge centipede | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: load mob 4003 | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: purge kobold | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: load mob 4004 | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: purge orc | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: load mob 4005 | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: purge orc | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: load mob 4050 | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: purge warrior | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: load mob 4051 | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: purge warrior | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: load mob 4052 | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: purge hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: load mob 4053 | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: purge snake | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: load mob 4054 | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: purge centipede | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: load mob 4055 | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: look hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: purge hobgoblin | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: load mob 4056 | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: purge orc | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: load mob 4057 | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: purge lion | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: load mob 4058 | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: look giant | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: purge giant | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: load mob 4100 | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: purge mage | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: load mob 4101 | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: purge troll | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: load mob 4102 | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: look guardian | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: purge guardian | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: load mob 4103 | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: purge thief | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: load mob 4104 | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: purge orc | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: load mob 4105 | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: look centipede | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: purge centipede | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: load mob 4106 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: purge warrior | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: load mob 4107 | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: look kobold | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: purge kobold | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: load mob 4150 | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: purge bat | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: load mob 4151 | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: purge bat | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: load mob 4152 | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: purge bat | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: load mob 4153 | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: purge bat | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: load mob 4154 | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: look bat | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: purge bat | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: load mob 4155 | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: purge thief | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: load mob 4156 | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: purge troll | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: load mob 4157 | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: purge mage | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: load mob 4158 | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: look snake | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: purge snake | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Harnessimp: load mob 4159 | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: purge troll | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: load mob 4160 | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: look orc | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: purge orc | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 591 / 591 | same |
| 503 | Harnessimp: rngseed 9035 | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: load mob 9500 | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: look mage | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: purge mage | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: load mob 9501 | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: look cleric | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: purge cleric | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: load mob 9502 | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: look warrior | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: purge warrior | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: load mob 9503 | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: look thief | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: purge thief | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: load mob 9504 | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: load mob 9505 | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: load mob 9506 | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: load mob 9507 | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: load mob 9508 | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: load mob 9509 | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: load mob 9510 | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: load mob 9511 | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: load mob 9512 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: load mob 9513 | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: load mob 9514 | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: load mob 9515 | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: load mob 9516 | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: load mob 9517 | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: load mob 9518 | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: load mob 9519 | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: load mob 9520 | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: load mob 9521 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: load mob 9522 | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: load mob 9523 | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: load mob 9524 | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: load mob 9525 | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: load mob 9526 | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: load mob 9527 | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Harnessimp: load mob 9528 | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: load mob 9529 | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: load mob 9530 | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: load mob 9531 | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: load mob 9532 | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: load mob 9533 | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: load mob 9534 | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: load mob 9535 | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: load mob 9536 | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: load mob 9537 | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: load mob 9538 | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: load mob 9539 | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: load mob 9540 | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: load mob 9541 | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: load mob 9542 | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Harnessimp: load mob 9543 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: load mob 9544 | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: load mob 9545 | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: load mob 9547 | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 647 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: load mob 9548 | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: load mob 9549 | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: load mob 9550 | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: load mob 9551 | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: load mob 9552 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: load mob 9553 | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: load mob 9554 | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: load mob 9555 | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: load mob 9556 | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: load mob 9557 | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: load mob 9558 | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: load mob 9559 | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: load mob 9560 | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: load mob 9561 | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: load mob 9562 | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: load mob 9563 | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: load mob 9564 | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: load mob 9565 | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: load mob 9566 | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: load mob 9567 | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: load mob 9568 | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: load mob 9569 | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: load mob 9570 | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: load mob 9571 | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: load mob 9572 | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: load mob 9573 | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: load mob 9574 | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 729 | Harnessimp: load mob 9575 | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: load mob 9576 | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: load mob 9577 | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: load mob 9578 | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: load mob 9579 | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: load mob 9580 | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: load mob 9581 | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: load mob 9582 | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: load mob 9583 | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: load mob 9584 | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: load mob 9585 | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: load mob 9586 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: load mob 9587 | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: load mob 9588 | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 771 | Harnessimp: load mob 9589 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: load mob 9590 | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: load mob 9591 | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: load mob 9592 | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3065 / 3065 | same |
| 784 | Harnessimp: rngseed 9036 | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: load mob 9000 | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: look tridrone | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: purge tridrone | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: load mob 9001 | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: look quadrone | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: purge quadrone | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: load mob 9002 | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: look pentadrone | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: purge pentadrone | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: load mob 9003 | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: look decaton | 1 (prompt) / 1 (prompt) |  | same |
| 796 | Harnessimp: purge decaton | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: load mob 9004 | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: look nonaton | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: purge nonaton | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: load mob 9005 | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: look octon | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: purge octon | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: load mob 9006 | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: look septon | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: purge septon | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: load mob 9007 | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: look hexton | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: purge hexton | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: load mob 9008 | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: look quinton | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: purge quinton | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: load mob 9009 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: look tertian | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: purge tertian | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: load mob 9010 | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: look secundus | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: purge secundus | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: load mob 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: look Primus | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: purge Primus | 1 (prompt) / 1 (prompt) |  | same |
| 821 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 568 / 568 | same |
| 822 | Harnessimp: rngseed 9038 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: load mob 901 | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: load mob 902 | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: load mob 903 | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 831 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: load mob 904 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: load mob 905 | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: load mob 906 | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: load mob 907 | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: load mob 908 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: load mob 909 | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: load mob 910 | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: load mob 911 | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: load mob 912 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: load mob 913 | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: load mob 914 | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: load mob 915 | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: load mob 916 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: load mob 917 | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: load mob 918 | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: load mob 919 | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: load mob 920 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: load mob 921 | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: load mob 922 | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: load mob 923 | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: load mob 924 | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: load mob 925 | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: load mob 926 | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2539 / 2539 | same |
| 902 | Harnessimp: rngseed 9039 | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: load mob 8700 | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: load mob 8701 | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: load mob 8702 | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: load mob 8703 | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: load mob 8704 | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: load mob 8705 | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: load mob 8706 | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: load mob 8707 | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: load mob 8708 | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: load mob 8709 | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: load mob 8710 | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: load mob 8711 | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: load mob 8712 | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: load mob 8713 | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: load mob 8714 | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: load mob 8715 | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: load mob 8716 | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: load mob 8717 | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 752 / 752 | same |
| 958 | Harnessimp: rngseed 9041 | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: load mob 7000 | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 961 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: load mob 7001 | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: load mob 7002 | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: load mob 7003 | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 971 | Harnessimp: load mob 7004 | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: load mob 7005 | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: load mob 7006 | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: load mob 7007 | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: load mob 7008 | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: load mob 7010 | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: load mob 7011 | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: load mob 7013 | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: load mob 7040 | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: load mob 7041 | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: load mob 7042 | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: load mob 7043 | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: load mob 7044 | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: load mob 7045 | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: load mob 7046 | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: load mob 7200 | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: load mob 7201 | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: load mob 7202 | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: load mob 7203 | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: load mob 7204 | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 526 / 526 | same |
| 1032 | Harnessimp: rngseed 9042 | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: load mob 7900 | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 66 / 66 | same |
| 1037 | Harnessimp: rngseed 9045 | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: load mob 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: look acolyte | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: purge acolyte | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: load mob 3701 | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: look blob | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: purge blob | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: load mob 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: purge monster | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: load mob 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: purge monster | 1 (prompt) / 1 (prompt) |  | same |
| 1050 | Harnessimp: load mob 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: purge monster | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: load mob 3705 | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: look monster | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: purge monster | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: load mob 3706 | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: look big | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: purge big | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: load mob 3707 | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: look adept | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: purge adept | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: load mob 3708 | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: look adept | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: purge adept | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: load mob 3709 | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: look rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: purge rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: load mob 3710 | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: look lizard | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: purge lizard | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: load mob 3711 | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: look boar | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: purge boar | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: load mob 3712 | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: look fox | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: purge fox | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: load mob 3713 | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: look snail | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: purge snail | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: load mob 3714 | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: look beast | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: purge beast | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: load mob 3715 | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: look bear | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: purge bear | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: load mob 3716 | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: look wolf | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: purge wolf | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: load mob 3717 | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: look adept | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: purge adept | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: load mob 3718 | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: look adept | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: purge adept | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: load mob 3719 | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: look priest | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: purge priest | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: load mob 3720 | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: look diploma | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: purge diploma | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 174 / 174 | same |
| 1102 | Harnessimp: rngseed 9046 | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: load mob 101 | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: load mob 102 | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: load mob 103 | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: load mob 104 | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: load mob 105 | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1117 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: load mob 106 | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: load mob 107 | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: load mob 108 | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: load mob 109 | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: load mob 110 | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: load mob 111 | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: load mob 112 | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 203 / 203 | same |
| 1140 | Harnessimp: rngseed 9048 | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: load mob 10401 | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: load mob 10402 | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: load mob 10403 | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: load mob 10404 | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: load mob 10405 | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: load mob 10406 | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: load mob 10407 | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: load mob 10408 | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: load mob 10409 | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: load mob 10410 | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: load mob 10411 | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: load mob 10412 | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: load mob 10413 | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: load mob 10414 | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: load mob 10415 | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: load mob 10416 | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: load mob 10417 | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: load mob 10418 | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: load mob 10419 | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: load mob 10420 | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: load mob 10421 | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: load mob 10422 | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: load mob 10423 | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: load mob 10424 | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: load mob 10425 | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: load mob 10426 | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: load mob 10427 | 1 (prompt) / 1 (prompt) |  | same |
| 1220 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: load mob 10428 | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: load mob 10430 | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: load mob 10431 | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: load mob 10432 | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: load mob 10433 | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: load mob 10434 | 1 (prompt) / 1 (prompt) |  | same |
| 1238 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: load mob 10435 | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: load mob 10436 | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: load mob 10437 | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1248 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: load mob 10438 | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: load mob 10439 | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1254 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: load mob 10440 | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: load mob 10441 | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: load mob 10442 | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: load mob 10443 | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: load mob 10444 | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: load mob 10445 | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: load mob 10446 | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: load mob 10447 | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: load mob 10448 | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: load mob 10449 | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: load mob 10450 | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: load mob 10451 | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: load mob 10452 | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: load mob 10453 | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: load mob 10454 | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: load mob 10455 | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: load mob 10456 | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: load mob 10457 | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: load mob 10458 | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: load mob 10459 | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: load mob 10460 | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: load mob 10461 | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: load mob 10462 | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: load mob 10463 | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: load mob 10464 | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: load mob 10465 | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: load mob 10466 | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: load mob 10467 | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: load mob 10468 | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: load mob 10469 | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: load mob 10470 | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: load mob 10471 | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7335 / 7335 | same |
| 1352 | Harnessimp: rngseed 9049 | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: load mob 2800 | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: load mob 2801 | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: load mob 2802 | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: load mob 2803 | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: load mob 2804 | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1367 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: load mob 2805 | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: load mob 2806 | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: load mob 2807 | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: load mob 2808 | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 180 / 180 | same |
| 1381 | Harnessimp: rngseed 9050 | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: load mob 7800 | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: load mob 7801 | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: load mob 7802 | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: load mob 7803 | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Harnessimp: load mob 7804 | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Harnessimp: load mob 7805 | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: load mob 7806 | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: load mob 7807 | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: load mob 7808 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: load mob 7809 | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: load mob 7810 | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: load mob 7811 | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: load mob 7812 | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: load mob 7813 | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1424 | Harnessimp: load mob 7814 | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 370 / 370 | same |
| 1428 | Harnessimp: rngseed 9051 | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: load mob 1601 | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: load mob 1602 | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: load mob 1603 | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: load mob 1604 | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: load mob 1605 | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1443 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: load mob 1606 | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: load mob 1607 | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | Harnessimp: load mob 1608 | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: load mob 1609 | 1 (prompt) / 1 (prompt) |  | same |
| 1454 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: load mob 1610 | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1458 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: load mob 1612 | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: load mob 1613 | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: load mob 1614 | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: load mob 1615 | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: load mob 1616 | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: load mob 1617 | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: load mob 1702 | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: load mob 1704 | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: load mob 1706 | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: load mob 1707 | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Harnessimp: load mob 1708 | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Harnessimp: load mob 1710 | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Harnessimp: load mob 1711 | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: load mob 1712 | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: load mob 1714 | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: load mob 1715 | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: load mob 1716 | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: load mob 1720 | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: look oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: purge oldstyle | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 620 / 620 | same |
| 1514 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 304.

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

### Step 10: `Harnessimp: rngseed 9026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: load mob 2101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 12: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's lived a life of violence ever since he was little.
A troll gang member is in excellent condition.

<<20>>
```

</details>

### Step 13: `Harnessimp: purge troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 14: `Harnessimp: load mob 2102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 15: `Harnessimp: look ogre`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He wants to rid the world of every last Troll gang member.
An ogre gang member is in excellent condition.

<<20>>
```

</details>

### Step 16: `Harnessimp: purge ogre`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 17: `Harnessimp: load mob 2103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 18: `Harnessimp: look gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He's risen to be leader through brute force and cunning leadership, you'd
guess mostly brute force from the size of his muscles.
The Troll gang leader is in excellent condition.

<<20>>
```

</details>

### Step 19: `Harnessimp: purge gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: load mob 2104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 21: `Harnessimp: look bruiser`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's 6'6" 245 pounds and enough muscle to bash your head in. How like a Troll.
A bruiser is in excellent condition.

<<20>>
```

</details>

### Step 22: `Harnessimp: purge bruiser`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: load mob 2105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 24: `Harnessimp: look gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She's a beauty (ok in RELATIVE terms) but you better not touch!
A doll is in excellent condition.

<<20>>
```

</details>

### Step 25: `Harnessimp: purge gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Harnessimp: load mob 2106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 27: `Harnessimp: look patrolman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He'd rather be at the local pub then out here with these nasty kids.
A patrolman is in excellent condition.

<<20>>
```

</details>

### Step 28: `Harnessimp: purge patrolman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 29: `Harnessimp: load mob 2107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 30: `Harnessimp: look vandal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He has a wary eye and a fine hand for art.
A vandal is in excellent condition.

<<20>>
```

</details>

### Step 31: `Harnessimp: purge vandal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Harnessimp: load mob 2108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 33: `Harnessimp: look dog`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You get a nice close look at him while he's tearing at your throat.
His fangs are blood-stained from hearty meals of ... steak?!
A pitbull is in excellent condition.

<<20>>
```

</details>

### Step 34: `Harnessimp: purge dog`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 35: `Harnessimp: load mob 2109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 36: `Harnessimp: look punk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's a sterling example of rehabilitation at work.  Not nice.
A punk is in excellent condition.

<<20>>
```

</details>

### Step 37: `Harnessimp: purge punk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 38: `Harnessimp: load mob 2110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 39: `Harnessimp: look gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's smaller, but undoubtably smarter, than the Troll's leader.
The Ogre gang leader is in excellent condition.

<<20>>
```

</details>

### Step 40: `Harnessimp: purge gang`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Harnessimp: load mob 2111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 42: `Harnessimp: look thug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The thug isn't quite as big as the Troll's bruisers, but you can tell he loves
breaking heads for the Ogres.
A thug is in excellent condition.

<<20>>
```

</details>

### Step 43: `Harnessimp: purge thug`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 44: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 99, port 99.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 45: `Harnessimp: rngseed 9028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 46: `Harnessimp: load mob 2300`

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
The ethereal knight is clad in shadowy black armor. It appears as though he
was involved in the carnage that occurred here. His soul is trapped here, as
he waits for release.
The Dark Ethereal Knight is in excellent condition.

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

### Step 49: `Harnessimp: load mob 2301`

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
The old tree looks as though the wind has battered and torn at it for years.
Very few leaves remain. Its limbs are crooked and gnarled. It moans as the
wind pushes it back and forth.
The Old Treant is in excellent condition.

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

### Step 52: `Harnessimp: load mob 2302`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
The cave dweller looks like a mixture of several disgusting monsters. It has
a bird's beak, huge white eyes, a furry body, and long clawed hands and feet.
It sees you and snarls.
The Cave Dweller is in excellent condition.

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

### Step 55: `Harnessimp: load mob 2303`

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
A grey toad. Its about the size of a cow. Small horns grow all over its body.
The Rock Toad is in excellent condition.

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

### Step 58: `Harnessimp: load mob 2304`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The weeping willow has long thins branches. These branches seem to droop in
anguish and dismay. You hear a faint sound of crying.
The Weeping Willow is in excellent condition.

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

### Step 61: `Harnessimp: load mob 2305`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks like a thin wisp of mist that has gained substance and size.
The Mistling is in excellent condition.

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

### Step 64: `Harnessimp: load mob 2306`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
The swamp wraith is made of mist and is in the image of a great warrior. He
appears to emerge from the mist. You feel the cold radiating from his form as
he nears you.
The Swamp Wraith is in excellent condition.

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

### Step 67: `Harnessimp: load mob 2307`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a pitifully overworked ogre. It is dressed in rags and shuffles along
with its head hung low. It sees you and cringes in mortal terror.
The Ogre Villager is in excellent condition.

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

### Step 70: `Harnessimp: load mob 2308`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The ogre warrior is dressed in thick fur armor. He looks quite large and
formidable.
The Ogre Warrior is in excellent condition.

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

### Step 73: `Harnessimp: load mob 2309`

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
The ogre guard stands here manning his post. It appears as though he would
fight to the death before abandoning his post.
The Ogre Guard is in excellent condition.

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

### Step 76: `Harnessimp: load mob 2310`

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
The ogre shaman is draped in thick fur cloaks and pelts. He has all types of
charms and holy symbols draped about him. He looks at you and snarls.
The Ogre Shaman is in excellent condition.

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

### Step 79: `Harnessimp: load mob 2311`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the biggest ogre you have ever seen. He is heavily equipped and looks
quite formidable. He towers high above you and growls menacingly.
The Ogre Chieftain is in excellent condition.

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

### Step 82: `Harnessimp: load mob 2312`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The plains barbarian is clad in heavy furs. He seems used to the chilling cold
and icy wastes.
The Plains Barbarian is in excellent condition.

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

### Step 85: `Harnessimp: load mob 2313`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The white yeti looks like a huge white snow ape. Its long arms end in long
curved talons and its mouth is full of sharp teeth.
The White Yeti is in excellent condition.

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

### Step 88: `Harnessimp: load mob 2314`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The huge worm is almost 50 feet long. Its huge gaping mouth spews ice and snow
as it charges directly at you.
The Ice Worm is in excellent condition.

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

### Step 91: `Harnessimp: load mob 2315`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a rather ragged and cold minotaur. It appears to be looking for a warm
place to seek refuge from the cold.
The Minotaur Citizen is in excellent condition.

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

### Step 94: `Harnessimp: load mob 2316`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The minotaur is clad in heavy furs. Beneath these furs, you see the gleam of
his armor.
The Minotaur Guard is in excellent condition.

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

### Step 97: `Harnessimp: load mob 2317`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a huge minotaur that is dressed in thick furs and armor. He has black
fur and red eyes. He looks quite capable of protecting the city.
The Minotaur Warrior is in excellent condition.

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

### Step 100: `Harnessimp: load mob 2318`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The minotaur stands rigidly before the gates of the keep. It looks quite
miserable standing in the driven snow and ice.
The Minotaur Gatekeeper is in excellent condition.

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

### Step 103: `Harnessimp: load mob 2319`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The high guard is dressed in blue plate armour. He looks quite dangerous and
skilled.
The High Minotaur Guard is in excellent condition.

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

### Step 106: `Harnessimp: load mob 2320`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The royal guard is quite huge. He is dressed in heavy red armor and wields a
huge glaive. He looks quite capable of protecting the keep.
The Royal Minotaur Guard is in excellent condition.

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

### Step 109: `Harnessimp: load mob 2321`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This minotaur wields a huge morningstar and is clad in heavy crimson plate and
furs.
The Elite Minotaur Guard is in excellent condition.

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

### Step 112: `Harnessimp: load mob 2322`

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
She looks quite attractive. Her low cut gown reveals why she was chosen to be
in the harem.
The Harem Girl is in excellent condition.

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

### Step 115: `Harnessimp: load mob 2323`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks quite regal and refined to be a minotaur.
The Minotaur Butler is in excellent condition.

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

### Step 118: `Harnessimp: load mob 2324`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The ring-keeper is a huge minotaur. You notice a huge ring of multicolored
keys hanging from his belt. He wears huge, spiked brass knuckles.
The Minotaur Ring-Keeper is in excellent condition.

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

### Step 121: `Harnessimp: load mob 2325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 122: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Gorak is HUGE. His bulging muscles are confined beneath heavy armor. He is the
master of the warrior guild of Mahn-Tor.
Gorak is in excellent condition.

<<20>>
```

</details>

### Step 123: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 124: `Harnessimp: load mob 2326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 125: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Darkoth is a living incarnation of evil. He radiates a dark aura, and a cold
chill runs down your spine. He is the master of the Mahn-Tor anti-paladins.
Darkoth is in excellent condition.

<<20>>
```

</details>

### Step 126: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 127: `Harnessimp: load mob 2327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 128: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Tyrgoth is the minotaur incarnation of good. You feel safe and at ease in his
presence. He is the leader of the Mahn-Tor paladins.
Tyrgoth is in excellent condition.

<<20>>
```

</details>

### Step 129: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 130: `Harnessimp: load mob 2328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 131: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Amyrok is a small minotaur. He is clad in loose robes and emits an aura of
power. He appears quite dangerous, despite his size. He is the leader of the
mages of Mahn-Tor.
Amyrok is in excellent condition.

<<20>>
```

</details>

### Step 132: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 133: `Harnessimp: load mob 2329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 134: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sumaron is clad in white glowing robes. He is goodness incarnate. He is the
master of all the clerics of Mahn-Tor.
Sumaron is in excellent condition.

<<20>>
```

</details>

### Step 135: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 136: `Harnessimp: load mob 2330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 137: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Nasturn is quite a natural looking minotaur. He is dressed in leather and
wears no metal of any type. He looks at you and smiles.
Nasturn is in excellent condition.

<<20>>
```

</details>

### Step 138: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 139: `Harnessimp: load mob 2331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 140: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Belrak is clad in green and brown leather. He looks quite agile and thin, when
compared to the normal minotaur. He looks at you with a slight smirk.
Belrak is in excellent condition.

<<20>>
```

</details>

### Step 141: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 142: `Harnessimp: load mob 2332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 143: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Dorgar is clad all in black. He is tall and slender, unlike most minotaurs. He
appears to be quite a skilled thief.
Dorgar is in excellent condition.

<<20>>
```

</details>

### Step 144: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 145: `Harnessimp: load mob 2333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 146: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Mahn-Tor towers above you. He is simply huge. Mahn-Tor is clad in the best of
armor and robes. He wields the largest axe you have ever seen. You can see why
Mahn-Tor is the leader of the minotaurs. He is awe-inspiring.
Mahn-Tor is in excellent condition.

<<20>>
```

</details>

### Step 147: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 148: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1362, port 1362.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 149: `Harnessimp: rngseed 9029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 150: `Harnessimp: load mob 8301`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge behemoth towers to a height of 15 feet.  He sneers at you
as he approaches and raises two black taloned claws to strike you.
A swamp troll is in excellent condition.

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

### Step 153: `Harnessimp: load mob 8302`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
This big troll towers several feet over you.  He has a large spear
which he seems to ply with utmost prowess.  He jabs his spear at you
and cackles with glee.
A green troll is in excellent condition.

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

### Step 156: `Harnessimp: load mob 8303`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This mean bastard looks like he could tear you limb from limb.
An ogre is in excellent condition.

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

### Step 159: `Harnessimp: load mob 8304`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
The Swamp Thing has huge fists, which look like they could pound you flat.
The Swamp Thing is in excellent condition.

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

### Step 162: `Harnessimp: load mob 8305`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
The Gnoll seems annoyed at your presence.
A gnoll is in excellent condition.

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

### Step 165: `Harnessimp: load mob 8306`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge beast stands about 20 feet in height and has huge green clawed
appendages.
A huge hairy beast is in excellent condition.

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

### Step 168: `Harnessimp: load mob 8307`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This rather small beast looks like you could take it out with a single
sword blow.
A rather small beast is in excellent condition.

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

### Step 171: `Harnessimp: load mob 8308`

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
This strange little creature seems very hard to keep your eyes on.
You stare as hard as you can at the glowing ball of floating light and
are just able to notice a small pair of glowing eyes.
The Will-O-Wisp is in excellent condition.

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

### Step 174: `Harnessimp: load mob 8309`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This 10 meter anaconda looks rather hungry.
The monstrous snake is in excellent condition.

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

### Step 177: `Harnessimp: load mob 8310`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
It's the largest Amazon python you have ever seen.
A large snake is in excellent condition.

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

### Step 180: `Harnessimp: load mob 8312`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
Yech!  She manages to make even Smurfette look attractive.  That's ok,
because she thinks you stink too, and she's about to do something about it.
The Marsh Hag is in excellent condition.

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

### Step 183: `Harnessimp: load mob 8313`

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
This dark apparition stands a meager 13 feet in height.  Even in the dim
swamp light, the blade of his scythe gleams.
A Death Slaad is in excellent condition.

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

### Step 186: `Harnessimp: load mob 8314`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This wolf looks plump.  She probably ate a friend or two of yours who came
into the marsh.
A marsh wolf is in excellent condition.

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

### Step 189: `Harnessimp: load mob 8318`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This grotesque pile of plant matter fills you with utmost horror.
A shambling mound is in excellent condition.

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

### Step 192: `Harnessimp: load mob 8319`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This old orc has an array of bones stuck in his hair and strange symbols
painted on his face and hands.
The orc shaman is in excellent condition.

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

### Step 195: `Harnessimp: load mob 8320`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This huge monster of a man has green gnarly teeth and a BIG stick.
A marsh giant is in excellent condition.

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

### Step 198: `Harnessimp: load mob 8321`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This creepy fellow looks like he could use you as a meal.
A gargoyle is in excellent condition.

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

### Step 201: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 448, port 448.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 202: `Harnessimp: rngseed 9030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 203: `Harnessimp: load mob 8000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 204: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a tall, thin boy.  He is looking for his gang mates.  He and his
mates have cost city authorities many millions of creds a week in
vandalism repairs.
A juve is in excellent condition.

<<20>>
```

</details>

### Step 205: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 206: `Harnessimp: load mob 8001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 207: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This punk is from one of the rowdiest, scruffiest, and definitely most
fashionable of all gangs -- the Grunge Mongers.
A punk is in excellent condition.

<<20>>
```

</details>

### Step 208: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 209: `Harnessimp: load mob 8002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 210: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A sad victim of Future Shock, this man is immensely dangerous and will
not be stopped by anyone who tries to deter him from revenge upon the
Justice Department.
A Futsie is in excellent condition.

<<20>>
```

</details>

### Step 211: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 212: `Harnessimp: load mob 8003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 213: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A member of a local Block's Citi-Def militia, this man is well-armed
and undersupervised.
A Citi-Def Militiaman is in excellent condition.

<<20>>
```

</details>

### Step 214: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 215: `Harnessimp: load mob 8004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 216: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He blends into the crowd as his hand travels into another citizen's pocket.
A dunk is in excellent condition.

<<20>>
```

</details>

### Step 217: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 218: `Harnessimp: load mob 8005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 219: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A practitioner in Mega-City One's largest growth industry, mugging, is
looking you over for a possible business transaction.
A tap is in excellent condition.

<<20>>
```

</details>

### Step 220: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `Harnessimp: load mob 8006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 222: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A member of Mega-City One's Justice Department is here considering what
crimes you have committed.  Being a rookie he will probably be easier on
you though.
A rookie judge is in excellent condition.

<<20>>
```

</details>

### Step 223: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 224: `Harnessimp: load mob 8007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 225: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Wallaby Gleep is a heavy-set man who gives you the impression that he is
unintelligent and unimaginative, but looks can be deceiving.
Wallaby Gleep is in excellent condition.

<<20>>
```

</details>

### Step 226: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 227: `Harnessimp: load mob 8008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 228: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a thin angular crook, pretty close to everyone's idea of Ebeneezer
Scrooge.  Indeed, the only thing guaranteed to bring a spark to his dead
eyes is the mention of money.
Pinkerton Throt is in excellent condition.

<<20>>
```

</details>

### Step 229: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 230: `Harnessimp: load mob 8009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 231: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Ramirez is a dour man who knows that he's never going to get a better
deal out of life.  He is content to run the bite fights for Throt and
Gleep.
Ernie Ramirez is in excellent condition.

<<20>>
```

</details>

### Step 232: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 233: `Harnessimp: load mob 8010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 234: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He is a dedicated, if somewhat pessimistic Judge.  He is the Senior Judge
of the Downtown Quadrant.
Judge Eckersely is in excellent condition.

<<20>>
```

</details>

### Step 235: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 236: `Harnessimp: load mob 8011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Beddows is a clone from the same stock as the ex-Chief Judge McGruder.
She is fanatically dedicated to her job and has no ambitions other than
to enforce the LAW.
Judge Beddows is in excellent condition.

<<20>>
```

</details>

### Step 238: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 239: `Harnessimp: load mob 8012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A bite fighter is here with sharpened teeth and a bad attitude.
A bite fighter is in excellent condition.

<<20>>
```

</details>

### Step 241: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 373, port 373.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `Harnessimp: rngseed 9031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 244: `Harnessimp: load mob 3500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 245: `Harnessimp: look wyvern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This huge winged creature looks really menacing.  You are happy it doesn't
APPEAR to be very hungry ... yet.
The wyvern is in excellent condition.

<<20>>
```

</details>

### Step 246: `Harnessimp: purge wyvern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 247: `Harnessimp: load mob 3501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 248: `Harnessimp: look goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see before you a small and twisted creature with knotted muscles.
The goblin is in excellent condition.

<<20>>
```

</details>

### Step 249: `Harnessimp: purge goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 250: `Harnessimp: load mob 3502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 251: `Harnessimp: look boy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The poor boy has numerous cuts and scratches, but appears to be all right.
He is apparently the only survivor of the ambush.
The small boy is in excellent condition.

<<20>>
```

</details>

### Step 252: `Harnessimp: purge boy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Harnessimp: load mob 3503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 254: `Harnessimp: look innkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Innkeeper now spends most of his days waiting for customers, while the
nights are spent watching out for goblins.  His inn is no longer the happy
place that is used to be in days past.
The Innkeeper is in excellent condition.

<<20>>
```

</details>

### Step 255: `Harnessimp: purge innkeeper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Harnessimp: load mob 3504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 257: `Harnessimp: look bard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You can smell the alcohol on his breath from across the room.  This poor bard
has been sitting here quite a while, drinking himself into oblivion.
The bard is in excellent condition.

<<20>>
```

</details>

### Step 258: `Harnessimp: purge bard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 259: `Harnessimp: load mob 3505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 260: `Harnessimp: look horseman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The man is obviously an outlaw, and has no qualms about slashing you into
little bits.
The dark horseman is in excellent condition.

<<20>>
```

</details>

### Step 261: `Harnessimp: purge horseman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 262: `Harnessimp: load mob 3506`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 263: `Harnessimp: look goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The goblin lieutenant is rather angry, and looking for one of his men to
beat up upon, but maybe you will do just fine ...
The goblin lieutenant is in excellent condition.

<<20>>
```

</details>

### Step 264: `Harnessimp: purge goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 265: `Harnessimp: load mob 3507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 266: `Harnessimp: look goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The leader doesn't look too happy that you have found him here.  He grabs
for his shortsword and lunges for your neck.
The goblin leader is in excellent condition.

<<20>>
```

</details>

### Step 267: `Harnessimp: purge goblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 268: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 61, port 61.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 269: `Harnessimp: rngseed 9032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 270: `Harnessimp: load mob 5300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 271: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It has a large central eye that blinks like a guppy and eyestalks atop the
round body which can charm you with its cuteness.  Baby beholders are known for
their playful personality.  Hmmm....  It looks like the baby is teething!
The baby beholder is in excellent condition.

<<20>>
```

</details>

### Step 272: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 273: `Harnessimp: load mob 5301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 274: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is a creature with the upper torso of a beautiful woman, but the lower
body of a four-legged beast.
The pet lamia is in excellent condition.

<<20>>
```

</details>

### Step 275: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 276: `Harnessimp: load mob 5302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 277: `Harnessimp: look oldstyle`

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

### Step 278: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 279: `Harnessimp: load mob 5303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 280: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment, though,
he is just giggling with a kid running about.
An imperial cityguard is in excellent condition.

<<20>>
```

</details>

### Step 281: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 282: `Harnessimp: load mob 5304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 283: `Harnessimp: look oldstyle`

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

### Step 284: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 285: `Harnessimp: load mob 5305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 286: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Gordon is dressed in full mithril plate, and he looks indestructible.  He eyes
you suspiciously not only because you are a stranger, but because you are an
ARMED stranger.  Better not do any funny stuff in his presence.
Gordon the Brave is in excellent condition.

<<20>>
```

</details>

### Step 287: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 288: `Harnessimp: load mob 5306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 289: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The priest must have lost his mind.  He keeps saying that one day, evil will
prevail and take over Thalos and bring the whole city down.  Obviously, no one
listens to this fool.  The priest's right fist is covered in golden silk,
and he clenches it at you.  Other than that, he is dressed all in black.
The fanatic priest is in excellent condition.

<<20>>
```

</details>

### Step 290: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 291: `Harnessimp: load mob 5307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 292: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He stands here gloriously telling of Thalos's history, how it is now referred by
the world as 'The City of Peace'.  He is very happy to be the high priest here.
The priest of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 293: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 294: `Harnessimp: load mob 5308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 295: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a big chunk of rock that has been magically formed into a giant
stone creature.  It stands here guarding the city.
The stone golem is in excellent condition.

<<20>>
```

</details>

### Step 296: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 297: `Harnessimp: load mob 5309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 298: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks very busy, but he takes the time to say, 'Hi!  Welcome to Thalos!'
He looks very proud of his work.
The mayor of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 299: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 300: `Harnessimp: load mob 5310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 301: `Harnessimp: look oldstyle`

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

### Step 302: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 303: `Harnessimp: load mob 5311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 304: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Looking down at you with blood splattered all over his face and apron,
he asks, 'How much you want?'
George the Butcher is in excellent condition.

<<20>>
```

</details>

### Step 305: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 306: `Harnessimp: load mob 5312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 307: `Harnessimp: look oldstyle`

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

### Step 308: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 309: `Harnessimp: load mob 5313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 310: `Harnessimp: look oldstyle`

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

### Step 311: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 312: `Harnessimp: load mob 5314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 313: `Harnessimp: look oldstyle`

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

### Step 314: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 315: `Harnessimp: load mob 5315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 316: `Harnessimp: look oldstyle`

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

### Step 317: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 318: `Harnessimp: load mob 5316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 319: `Harnessimp: look oldstyle`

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

### Step 320: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 321: `Harnessimp: load mob 5317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 322: `Harnessimp: look oldstyle`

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

### Step 323: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 324: `Harnessimp: load mob 5318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 325: `Harnessimp: look oldstyle`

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

### Step 326: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 327: `Harnessimp: load mob 5319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 328: `Harnessimp: look oldstyle`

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

### Step 329: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 330: `Harnessimp: load mob 5320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 331: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment,
he is looking at a map of Thalos aside his fellow co-workers keeping
track of each city patrol.
An imperial cityguard is in excellent condition.

<<20>>
```

</details>

### Step 332: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 333: `Harnessimp: load mob 5321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 334: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He is dressed in plate, and he looks quite formidable.  At the moment,
he is watching the children play with amusement.
An imperial cityguard is in excellent condition.

<<20>>
```

</details>

### Step 335: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 336: `Harnessimp: load mob 5322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 337: `Harnessimp: look oldstyle`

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

### Step 338: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 339: `Harnessimp: load mob 5323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 340: `Harnessimp: look oldstyle`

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

### Step 341: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 342: `Harnessimp: load mob 5324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 343: `Harnessimp: look oldstyle`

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

### Step 344: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 345: `Harnessimp: load mob 5325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 346: `Harnessimp: look oldstyle`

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

### Step 347: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 348: `Harnessimp: load mob 5326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 349: `Harnessimp: look oldstyle`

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

### Step 350: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 351: `Harnessimp: load mob 5327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 352: `Harnessimp: look oldstyle`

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

### Step 353: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 354: `Harnessimp: load mob 5328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 355: `Harnessimp: look oldstyle`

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

### Step 356: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 357: `Harnessimp: load mob 5329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 358: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This musical fellow plays a happy song with his fellow comrades.
Bard of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 359: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 360: `Harnessimp: load mob 5330`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 361: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This musical fellow wanders the world singing of the glory of Thalos.
Bard of Thalos is in excellent condition.

<<20>>
```

</details>

### Step 362: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 363: `Harnessimp: load mob 5331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 364: `Harnessimp: look oldstyle`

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

### Step 365: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 366: `Harnessimp: load mob 5332`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 367: `Harnessimp: look oldstyle`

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

### Step 368: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 369: `Harnessimp: load mob 5333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 370: `Harnessimp: look oldstyle`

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

### Step 371: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 372: `Harnessimp: load mob 5334`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 373: `Harnessimp: look oldstyle`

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

### Step 374: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 375: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 886, port 886.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 376: `Harnessimp: rngseed 9033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9033.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 377: `Harnessimp: load mob 9401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 378: `Harnessimp: look oldstyle`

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

### Step 379: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 380: `Harnessimp: load mob 9402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 381: `Harnessimp: look oldstyle`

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

### Step 382: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 383: `Harnessimp: load mob 9403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 384: `Harnessimp: look oldstyle`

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

### Step 385: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 386: `Harnessimp: load mob 9404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 387: `Harnessimp: look oldstyle`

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

### Step 388: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 389: `Harnessimp: load mob 9405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 390: `Harnessimp: look oldstyle`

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

### Step 391: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 392: `Harnessimp: load mob 9406`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 393: `Harnessimp: look oldstyle`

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

### Step 394: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 395: `Harnessimp: load mob 9407`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 396: `Harnessimp: look oldstyle`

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

### Step 397: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 398: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 104, port 104.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 399: `Harnessimp: rngseed 9034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 400: `Harnessimp: load mob 4000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 401: `Harnessimp: look python`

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

### Step 402: `Harnessimp: purge python`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 403: `Harnessimp: load mob 4001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 404: `Harnessimp: look garter`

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

### Step 405: `Harnessimp: purge garter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 406: `Harnessimp: load mob 4002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 407: `Harnessimp: look centipede`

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

### Step 408: `Harnessimp: purge centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 409: `Harnessimp: load mob 4003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 410: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks ugly enough to scare its own mother.
The kobold is in excellent condition.

<<20>>
```

</details>

### Step 411: `Harnessimp: purge kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 412: `Harnessimp: load mob 4004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 413: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You notice a slight tinge of madness in his eyes.
The orc is in excellent condition.

<<20>>
```

</details>

### Step 414: `Harnessimp: purge orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 415: `Harnessimp: load mob 4005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 416: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The orc says, "Whatcha look'n at?"
The large orc is in excellent condition.

<<20>>
```

</details>

### Step 417: `Harnessimp: purge orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 418: `Harnessimp: load mob 4050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 419: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's surely a strong, brainless fighter.  Like you.
The warrior is in excellent condition.

<<20>>
```

</details>

### Step 420: `Harnessimp: purge warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 421: `Harnessimp: load mob 4051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 422: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He seems to know his way with weapons.  And he wants
to show you what he can do!
The warrior is in excellent condition.

<<20>>
```

</details>

### Step 423: `Harnessimp: purge warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 424: `Harnessimp: load mob 4052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 425: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Looking into the eyes of this poor soul makes you feel
sad as you see the terror and fear in its eyes.  Why
don't you put it out of its misery?
The hobgoblin is in excellent condition.

<<20>>
```

</details>

### Step 426: `Harnessimp: purge hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 427: `Harnessimp: load mob 4053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 428: `Harnessimp: look snake`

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

### Step 429: `Harnessimp: purge snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 430: `Harnessimp: load mob 4054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 431: `Harnessimp: look centipede`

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

### Step 432: `Harnessimp: purge centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 433: `Harnessimp: load mob 4055`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 434: `Harnessimp: look hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Red, bloodshot eyes and drool dripping from its mouth makes you
wonder just how far away you should be.
The large hobgoblin is in excellent condition.

<<20>>
```

</details>

### Step 435: `Harnessimp: purge hobgoblin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 436: `Harnessimp: load mob 4056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 437: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you already know, orcs have quite a ravenous appetite.
Care to be dinner?
The orc is in excellent condition.

<<20>>
```

</details>

### Step 438: `Harnessimp: purge orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 439: `Harnessimp: load mob 4057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 440: `Harnessimp: look lion`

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

### Step 441: `Harnessimp: purge lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 442: `Harnessimp: load mob 4058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 443: `Harnessimp: look giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The hill giant looks like he's about 9 feet tall. By his actions you
come to the conclusion that he's not very intelligent.  A perfect
playmate for you.
The hill giant is in excellent condition.

<<20>>
```

</details>

### Step 444: `Harnessimp: purge giant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 445: `Harnessimp: load mob 4100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 446: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This guy can ace the SAT with his frontal lobe tied behind his back.
The Mage is in excellent condition.

<<20>>
```

</details>

### Step 447: `Harnessimp: purge mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 448: `Harnessimp: load mob 4101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 449: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Whilst you look at this troll, you realize he is trying to
figure just how tender you are.
The troll is in excellent condition.

<<20>>
```

</details>

### Step 450: `Harnessimp: purge troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 451: `Harnessimp: load mob 4102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 452: `Harnessimp: look guardian`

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

### Step 453: `Harnessimp: purge guardian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 454: `Harnessimp: load mob 4103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 455: `Harnessimp: look thief`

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

### Step 456: `Harnessimp: purge thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 457: `Harnessimp: load mob 4104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 458: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Yrkk..  He belches in your face!
The orc is in excellent condition.

<<20>>
```

</details>

### Step 459: `Harnessimp: purge orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 460: `Harnessimp: load mob 4105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 461: `Harnessimp: look centipede`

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

### Step 462: `Harnessimp: purge centipede`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 463: `Harnessimp: load mob 4106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 464: `Harnessimp: look warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He doesn't look friendly at all...  He is no Mr. Rogers!
The Warrior is in excellent condition.

<<20>>
```

</details>

### Step 465: `Harnessimp: purge warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 466: `Harnessimp: load mob 4107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 467: `Harnessimp: look kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks a little sick.  Something he ate maybe?
The green kobold is in excellent condition.

<<20>>
```

</details>

### Step 468: `Harnessimp: purge kobold`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 469: `Harnessimp: load mob 4150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 470: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Bzzzt.  Zap.  Crackle.  Speak about static electricity!
The blue bat is in excellent condition.

<<20>>
```

</details>

### Step 471: `Harnessimp: purge bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 472: `Harnessimp: load mob 4151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 473: `Harnessimp: look bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You can definitely feel some heat from this thing.  A fever perhaps?
The red bat is in excellent condition.

<<20>>
```

</details>

### Step 474: `Harnessimp: purge bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 475: `Harnessimp: load mob 4152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 476: `Harnessimp: look bat`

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

### Step 477: `Harnessimp: purge bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 478: `Harnessimp: load mob 4153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 479: `Harnessimp: look bat`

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

### Step 480: `Harnessimp: purge bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 481: `Harnessimp: load mob 4154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 482: `Harnessimp: look bat`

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

### Step 483: `Harnessimp: purge bat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 484: `Harnessimp: load mob 4155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 485: `Harnessimp: look thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He definitely knows what he's doing.  Trust him.
The thief is in excellent condition.

<<20>>
```

</details>

### Step 486: `Harnessimp: purge thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 487: `Harnessimp: load mob 4156`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 488: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks quite mean.  Don't mess with him.
The troll is in excellent condition.

<<20>>
```

</details>

### Step 489: `Harnessimp: purge troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 490: `Harnessimp: load mob 4157`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 491: `Harnessimp: look mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
His little head is buried into his magic books.  He'd be very
angry should you bother his studies.
The Mage is in excellent condition.

<<20>>
```

</details>

### Step 492: `Harnessimp: purge mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 493: `Harnessimp: load mob 4158`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 494: `Harnessimp: look snake`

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

### Step 495: `Harnessimp: purge snake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 496: `Harnessimp: load mob 4159`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 497: `Harnessimp: look troll`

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

### Step 498: `Harnessimp: purge troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 499: `Harnessimp: load mob 4160`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 500: `Harnessimp: look orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is just looking for a fight isn't he?
The orc is in excellent condition.

<<20>>
```

</details>

### Step 501: `Harnessimp: purge orc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 502: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 591, port 591.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 503: `Harnessimp: rngseed 9035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 504: `Harnessimp: load mob 9500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 505: `Harnessimp: look mage`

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

### Step 506: `Harnessimp: purge mage`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 507: `Harnessimp: load mob 9501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 508: `Harnessimp: look cleric`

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

### Step 509: `Harnessimp: purge cleric`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 510: `Harnessimp: load mob 9502`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 511: `Harnessimp: look warrior`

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

### Step 512: `Harnessimp: purge warrior`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 513: `Harnessimp: load mob 9503`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 514: `Harnessimp: look thief`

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

### Step 515: `Harnessimp: purge thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 516: `Harnessimp: load mob 9504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 517: `Harnessimp: look oldstyle`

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

### Step 518: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 519: `Harnessimp: load mob 9505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 520: `Harnessimp: look oldstyle`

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

### Step 521: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 522: `Harnessimp: load mob 9506`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 523: `Harnessimp: look oldstyle`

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

### Step 524: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 525: `Harnessimp: load mob 9507`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 526: `Harnessimp: look oldstyle`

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

### Step 527: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 528: `Harnessimp: load mob 9508`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 529: `Harnessimp: look oldstyle`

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

### Step 530: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 531: `Harnessimp: load mob 9509`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 532: `Harnessimp: look oldstyle`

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

### Step 533: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 534: `Harnessimp: load mob 9510`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 535: `Harnessimp: look oldstyle`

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

### Step 536: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 537: `Harnessimp: load mob 9511`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 538: `Harnessimp: look oldstyle`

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

### Step 539: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 540: `Harnessimp: load mob 9512`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 541: `Harnessimp: look oldstyle`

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

### Step 542: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 543: `Harnessimp: load mob 9513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 544: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This middle-aged man looks over you with disdain and quickly suggests a new
wardrobe.
Ahkeem the tailor is in excellent condition.

<<20>>
```

</details>

### Step 545: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 546: `Harnessimp: load mob 9514`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 547: `Harnessimp: look oldstyle`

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

### Step 548: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 549: `Harnessimp: load mob 9515`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 550: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This stocky dwarf has a mad glint in his eye as he twirls his cleaver
carelessly into the air.
Butch the meatcutter is in excellent condition.

<<20>>
```

</details>

### Step 551: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 552: `Harnessimp: load mob 9516`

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
Abdul returns your gaze with a steady eye. You quickly glance away under
his cold stare and place your order.
Abdul the armorer is in excellent condition.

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

### Step 555: `Harnessimp: load mob 9517`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a small dwarf with a large hump on his left shoulder.
Igor the weaponsmith is in excellent condition.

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

### Step 558: `Harnessimp: load mob 9518`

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
You see a happy weather-worn face whose lines suggest many years on the
open sea. It is only through years of fishing that she is able to withstand
the smell that permeates the air.
Cassandra is in excellent condition.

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

### Step 561: `Harnessimp: load mob 9519`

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
A worried working dwarf stands here constantly making notes in his
book and looking at his watch.
The foreman is in excellent condition.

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

### Step 564: `Harnessimp: load mob 9520`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
A large sweaty looking man doesn't even return your glance.
A construction worker is in excellent condition.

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

### Step 567: `Harnessimp: load mob 9521`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
The statue of Nati is in excellent condition.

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

### Step 570: `Harnessimp: load mob 9522`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
Alander has been caught in the pose of casting a bolt of flame
down to some hapless victim.  He is dressed in the robes of a mage,
yet bears a sword carved into the glittering stone of his statue.
The statue of Alander is in excellent condition.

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

### Step 573: `Harnessimp: load mob 9523`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
A statue of a stocky, angry looking dwarf with a cigarette in his mouth.
The statue of Zump is in excellent condition.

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

### Step 576: `Harnessimp: load mob 9524`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
A tall, swirling dark stone formed this statue.  As you peer at him
longer, it seems to chuckle.
The statue of Nightshade is in excellent condition.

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

### Step 579: `Harnessimp: load mob 9525`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
The statue of Satin, a small elven woman in mage robes, smiles serenely
and her eyes twinkle with gentle humour.  You take a step back in fear.
The statue of Satin is in excellent condition.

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

### Step 582: `Harnessimp: load mob 9526`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This statue poses the Lady of the Mountains in a simple robe, with
her long tresses sensibly pulled back from her smooth, smiling face.
The statue of Shandra is in excellent condition.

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

### Step 585: `Harnessimp: load mob 9527`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
A statue of Furey.
The statue of Furey is in excellent condition.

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

### Step 588: `Harnessimp: load mob 9528`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
Landru is carved from shimmering polished hematite, and a smile seems
to flicker over his face.  A pair of dice are enclosed in one hand.
The statue of Landru is in excellent condition.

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

### Step 591: `Harnessimp: load mob 9529`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Aziz is in excellent condition.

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

### Step 594: `Harnessimp: load mob 9530`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Mustafah is in excellent condition.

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

### Step 597: `Harnessimp: load mob 9531`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Fatima is in excellent condition.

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

### Step 600: `Harnessimp: load mob 9532`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special...
Kareem is in excellent condition.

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

### Step 603: `Harnessimp: load mob 9533`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This robust fellow returns your gaze with a smile, but something inside
tells you not to trust him very far.
A nomad merchant is in excellent condition.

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

### Step 606: `Harnessimp: load mob 9534`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
The large half-orc quickly glances you over and returns to his duties.
A bodyguard is in excellent condition.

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

### Step 609: `Harnessimp: load mob 9535`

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
This small child sees you looking at him and quickly looks away.
The skinny kid is in excellent condition.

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

### Step 612: `Harnessimp: load mob 9536`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 613: `Harnessimp: look oldstyle`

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

### Step 614: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 615: `Harnessimp: load mob 9537`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 616: `Harnessimp: look oldstyle`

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

### Step 617: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 618: `Harnessimp: load mob 9538`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 619: `Harnessimp: look oldstyle`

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

### Step 620: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 621: `Harnessimp: load mob 9539`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 622: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special.
Caramon is in excellent condition.

<<20>>
```

</details>

### Step 623: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 624: `Harnessimp: load mob 9540`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 625: `Harnessimp: look oldstyle`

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

### Step 626: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 627: `Harnessimp: load mob 9541`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 628: `Harnessimp: look oldstyle`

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

### Step 629: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 630: `Harnessimp: load mob 9542`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 631: `Harnessimp: look oldstyle`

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

### Step 632: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 633: `Harnessimp: load mob 9543`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 634: `Harnessimp: look oldstyle`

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

### Step 635: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 636: `Harnessimp: load mob 9544`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 637: `Harnessimp: look oldstyle`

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

### Step 638: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 639: `Harnessimp: load mob 9545`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 640: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He seems intent on winning.
The old man is in excellent condition.

<<20>>
```

</details>

### Step 641: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 642: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 643: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The huge hulking mass rises as someone asks him a question.
Conan the Librarian is in excellent condition.

<<20>>
```

</details>

### Step 644: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 645: `Harnessimp: load mob 9547`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 646: `Harnessimp: look oldstyle`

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

### Step 647: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 648: `Harnessimp: load mob 9548`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 649: `Harnessimp: look oldstyle`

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

### Step 650: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 651: `Harnessimp: load mob 9549`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 652: `Harnessimp: look oldstyle`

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

### Step 653: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 654: `Harnessimp: load mob 9550`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 655: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a large wealthy man in red robes smiling at you.
The Sultan is in excellent condition.

<<20>>
```

</details>

### Step 656: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 657: `Harnessimp: load mob 9551`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 658: `Harnessimp: look oldstyle`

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

### Step 659: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 660: `Harnessimp: load mob 9552`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 661: `Harnessimp: look oldstyle`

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

### Step 662: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 663: `Harnessimp: load mob 9553`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 664: `Harnessimp: look oldstyle`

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

### Step 665: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 666: `Harnessimp: load mob 9554`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 667: `Harnessimp: look oldstyle`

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

### Step 668: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 669: `Harnessimp: load mob 9555`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 670: `Harnessimp: look oldstyle`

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

### Step 671: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 672: `Harnessimp: load mob 9556`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 673: `Harnessimp: look oldstyle`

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

### Step 674: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 675: `Harnessimp: load mob 9557`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 676: `Harnessimp: look oldstyle`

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

### Step 677: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 678: `Harnessimp: load mob 9558`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 679: `Harnessimp: look oldstyle`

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

### Step 680: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 681: `Harnessimp: load mob 9559`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 682: `Harnessimp: look oldstyle`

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

### Step 683: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 684: `Harnessimp: load mob 9560`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 685: `Harnessimp: look oldstyle`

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

### Step 686: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 687: `Harnessimp: load mob 9561`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 688: `Harnessimp: look oldstyle`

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

### Step 689: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 690: `Harnessimp: load mob 9562`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 691: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a trained fighter, ready to defend the city.
The sultans guard is in excellent condition.

<<20>>
```

</details>

### Step 692: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 693: `Harnessimp: load mob 9563`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 694: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a large man skilled in hunting and killing.
The chief guard is in excellent condition.

<<20>>
```

</details>

### Step 695: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 696: `Harnessimp: load mob 9564`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 697: `Harnessimp: look oldstyle`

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

### Step 698: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 699: `Harnessimp: load mob 9565`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 700: `Harnessimp: look oldstyle`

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

### Step 701: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 702: `Harnessimp: load mob 9566`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 703: `Harnessimp: look oldstyle`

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

### Step 704: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 705: `Harnessimp: load mob 9567`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 706: `Harnessimp: look oldstyle`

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

### Step 707: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 708: `Harnessimp: load mob 9568`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 709: `Harnessimp: look oldstyle`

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

### Step 710: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 711: `Harnessimp: load mob 9569`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 712: `Harnessimp: look oldstyle`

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

### Step 713: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 714: `Harnessimp: load mob 9570`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 715: `Harnessimp: look oldstyle`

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

### Step 716: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 717: `Harnessimp: load mob 9571`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 718: `Harnessimp: look oldstyle`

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

### Step 719: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 720: `Harnessimp: load mob 9572`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 721: `Harnessimp: look oldstyle`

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

### Step 722: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 723: `Harnessimp: load mob 9573`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 724: `Harnessimp: look oldstyle`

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

### Step 725: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 726: `Harnessimp: load mob 9574`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 727: `Harnessimp: look oldstyle`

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

### Step 728: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 729: `Harnessimp: load mob 9575`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 730: `Harnessimp: look oldstyle`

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

### Step 731: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 732: `Harnessimp: load mob 9576`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 733: `Harnessimp: look oldstyle`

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

### Step 734: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 735: `Harnessimp: load mob 9577`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 736: `Harnessimp: look oldstyle`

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

### Step 737: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 738: `Harnessimp: load mob 9578`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 739: `Harnessimp: look oldstyle`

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

### Step 740: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 741: `Harnessimp: load mob 9579`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 742: `Harnessimp: look oldstyle`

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

### Step 743: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 744: `Harnessimp: load mob 9580`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 745: `Harnessimp: look oldstyle`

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

### Step 746: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 747: `Harnessimp: load mob 9581`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 748: `Harnessimp: look oldstyle`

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

### Step 749: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 750: `Harnessimp: load mob 9582`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 751: `Harnessimp: look oldstyle`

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

### Step 752: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 753: `Harnessimp: load mob 9583`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 754: `Harnessimp: look oldstyle`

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

### Step 755: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 756: `Harnessimp: load mob 9584`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 757: `Harnessimp: look oldstyle`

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

### Step 758: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 759: `Harnessimp: load mob 9585`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 760: `Harnessimp: look oldstyle`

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

### Step 761: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 762: `Harnessimp: load mob 9586`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 763: `Harnessimp: look oldstyle`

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

### Step 764: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 765: `Harnessimp: load mob 9587`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 766: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a half wolf- half human beast wearing a glove with long thin
blades on it.
The wolverine is in excellent condition.

<<20>>
```

</details>

### Step 767: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 768: `Harnessimp: load mob 9588`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 769: `Harnessimp: look oldstyle`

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

### Step 770: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 771: `Harnessimp: load mob 9589`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 772: `Harnessimp: look oldstyle`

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

### Step 773: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 774: `Harnessimp: load mob 9590`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 775: `Harnessimp: look oldstyle`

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

### Step 776: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 777: `Harnessimp: load mob 9591`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 778: `Harnessimp: look oldstyle`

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

### Step 779: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 780: `Harnessimp: load mob 9592`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
A big, strong, helpful, trustworthy guard.
The bodyguard is in excellent condition.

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

### Step 783: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3065, port 3065.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 784: `Harnessimp: rngseed 9036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 785: `Harnessimp: load mob 9000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 786: `Harnessimp: look tridrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see what appears to be a 3 sided pyramid with spidery arms and legs.
The tridrone is in excellent condition.

<<20>>
```

</details>

### Step 787: `Harnessimp: purge tridrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 788: `Harnessimp: load mob 9001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 789: `Harnessimp: look quadrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A cubic creature, with spiny arms and legs.
The quadrone is in excellent condition.

<<20>>
```

</details>

### Step 790: `Harnessimp: purge quadrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 791: `Harnessimp: load mob 9002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 792: `Harnessimp: look pentadrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A five-armed creature which resembles a starfish on thin stilt-like legs.
The pentadrone is in excellent condition.

<<20>>
```

</details>

### Step 793: `Harnessimp: purge pentadrone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 794: `Harnessimp: load mob 9003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 795: `Harnessimp: look decaton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The decaton is a large, ten-tentacled sphere on stumpy legs.
The decaton is in excellent condition.

<<20>>
```

</details>

### Step 796: `Harnessimp: purge decaton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 797: `Harnessimp: load mob 9004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 798: `Harnessimp: look nonaton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A cylidrical modron with 9 tentacles and stubby legs.
The nonaton is in excellent condition.

<<20>>
```

</details>

### Step 799: `Harnessimp: purge nonaton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 800: `Harnessimp: load mob 9005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 801: `Harnessimp: look octon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The octon has a collar at shoulder level with 8 tentacled arms growing out of
it.
The octon is in excellent condition.

<<20>>
```

</details>

### Step 802: `Harnessimp: purge octon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 803: `Harnessimp: load mob 9006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 804: `Harnessimp: look septon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The septon appears as a human with a large bald head. It has a shoulder collar
with 7 tentacles coming from it.
The septon is in excellent condition.

<<20>>
```

</details>

### Step 805: `Harnessimp: purge septon`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 806: `Harnessimp: load mob 9007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 807: `Harnessimp: look hexton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A hexton appears as a humanoid with 6 arms: 2 large human arms with 6 fingers,
and 4 tentacles below tipped with sharp claws.
The hexton is in excellent condition.

<<20>>
```

</details>

### Step 808: `Harnessimp: purge hexton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 809: `Harnessimp: load mob 9008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 810: `Harnessimp: look quinton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Quintons look like tall, stocky humanoids with 4 flexible arms jutting from the
shoulders.  A prehensile tail serves as the creature's 5th arm, and they have
fan-like wings attached to their shoulders.
The quinton is in excellent condition.

<<20>>
```

</details>

### Step 811: `Harnessimp: purge quinton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 812: `Harnessimp: load mob 9009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 813: `Harnessimp: look tertian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Tertians look very human, save for their 12 foot size, the horns jutting from
the sides of their bald heads, and the long prehensile tail ending in a mace-
like ball.
The tertian is in excellent condition.

<<20>>
```

</details>

### Step 814: `Harnessimp: purge tertian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 815: `Harnessimp: load mob 9010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 816: `Harnessimp: look secundus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The secundi is an incredibly thin, tall humanoids with long, narrow faces
and deepset eyes. It radiates intense power.
Secundus is in excellent condition.

<<20>>
```

</details>

### Step 817: `Harnessimp: purge secundus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 818: `Harnessimp: load mob 9011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 819: `Harnessimp: look Primus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Primus is a huge being who rises out of the energy pool and glares at you with
violet eyes. His right hand is wreathed in darkness, his left in light, and
he looks very displeased to see you.
Primus is in excellent condition.

<<20>>
```

</details>

### Step 820: `Harnessimp: purge Primus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 821: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 568, port 568.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 822: `Harnessimp: rngseed 9038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 823: `Harnessimp: load mob 901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 824: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You see before you the greatest of the Olympians.  It seems as if he could
destroy you with a thought.  Every glance penetrates deep into your soul.
You now know what true fear is.
Zeus is in excellent condition.

<<20>>
```

</details>

### Step 825: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 826: `Harnessimp: load mob 902`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 827: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This mortal risked the wrath of Zeus to give the gift of fire to humans.  He
looks up at you and smiles.
Prometheus is in excellent condition.

<<20>>
```

</details>

### Step 828: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 829: `Harnessimp: load mob 903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 830: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is the messenger of the Gods.  He wears a winged helm and boots, and
darts from place to place.  He looks very busy, and it seems as if he doesn't
even notice your presence.
Hermes is in excellent condition.

<<20>>
```

</details>

### Step 831: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 832: `Harnessimp: load mob 904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 833: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is the brother of Zeus himself, chosen to rule the seas.  He must be
visiting Mount Olympus.  He nods at you and motions for you to enter and
have a seat.
Poseidon is in excellent condition.

<<20>>
```

</details>

### Step 834: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 835: `Harnessimp: load mob 905`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 836: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This jovial God is strumming on a lyre.  He smiles at you and asks you to
join him.  You notice a dangerous looking bow by his side, however, and think
that he knows more than music.
Apollo is in excellent condition.

<<20>>
```

</details>

### Step 837: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 838: `Harnessimp: load mob 906`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 839: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The God of War is here, studying some maps.  He scowls at you as you enter
and says 'I am very busy.  What do you want?'
Ares is in excellent condition.

<<20>>
```

</details>

### Step 840: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 841: `Harnessimp: load mob 907`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 842: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Zeus' favorite daughter is sitting on a couch eating grapes.  She smiles at
you and invites you to join her.
Athena is in excellent condition.

<<20>>
```

</details>

### Step 843: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 844: `Harnessimp: load mob 908`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 845: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This God is the only one who is not physically perfect.  He is lame and very
ugly.  You get the impression that he is kind, however, and would go out of his
way to help you.  He is attended by three golden maidens.
Hephaestus is in excellent condition.

<<20>>
```

</details>

### Step 846: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 847: `Harnessimp: load mob 909`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 848: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you gaze upon this creation, you realize that she is made from solid
gold.  She seems to be very lifelike as she assists the smith in his work.
A Golden Maiden is in excellent condition.

<<20>>
```

</details>

### Step 849: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 850: `Harnessimp: load mob 910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 851: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This man is waiting on Ares.  Although he does not look very strong, you
realize that Ares would not have any weaklings working for him.
A Soldier is in excellent condition.

<<20>>
```

</details>

### Step 852: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 853: `Harnessimp: load mob 911`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 854: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This man has mastered his first profession, and is now studying music from the
immortal Apollo.
An apprentice musician is in excellent condition.

<<20>>
```

</details>

### Step 855: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 856: `Harnessimp: load mob 912`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 857: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This boy is truly lucky to be able to serve Athena herself.
A serving boy is in excellent condition.

<<20>>
```

</details>

### Step 858: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 859: `Harnessimp: load mob 913`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 860: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This great beast can barely be called a dog.  It has been bred to cause fear
on the battle field, and you have no doubt that it does its job well.
A hound of war is in excellent condition.

<<20>>
```

</details>

### Step 861: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 862: `Harnessimp: load mob 914`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
As you gaze at Odin, you realize how insignificant you truly are.  He towers
over you, and is so intent on his activities that he barely recognizes your
presence.
Odin is in excellent condition.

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

### Step 865: `Harnessimp: load mob 915`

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

Same on both (7 lines).

<details><summary>output</summary>

```text
This jovial man has devoted his life to selling fruit and other foods to the
inhabitants of this city.  Although he may seem like a wimp, it would be wise
not to underestimate him.  He smiles warmly at you and shows you his selection
of delicious looking foods.
Julius the Green Grocer is in excellent condition.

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

### Step 868: `Harnessimp: load mob 916`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
Skilled in all manner of magic, as well as the ancient art of alchemy, he
stands ready to supply the citizens here (but not you) with all manner of
arcane supplies.
The Alchemist is in excellent condition.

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

### Step 871: `Harnessimp: load mob 917`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
Clive looks VERY big and VERY tough.  All those years in the army must have
paid off.
Clive the Weapons Master is in excellent condition.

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

### Step 874: `Harnessimp: load mob 918`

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
Samuel looks just like Clive the Weapons Master: VERY big and VERY tough.
He doesn't like what you've been doing in his city.
Samuel the Armourer is in excellent condition.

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

### Step 877: `Harnessimp: load mob 919`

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
Ra is very bright!  It hurts your eyes to look at him, so you can tell little
about his appearance.  What you can tell, however, suggests that he is no one
to be trifled with.
Ra the Sun God is in excellent condition.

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

### Step 880: `Harnessimp: load mob 920`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This bizarre creature has three heads - one of a goat, one of a lion, and one
of a dragon.  It growls at you as you enter the cell, then suddenly attacks!
A chimera is in excellent condition.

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

### Step 883: `Harnessimp: load mob 921`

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
Hera, the wife of Zeus is here.  She smiles at you as you enter and invites you
to rest and sit for a while.
Hera is in excellent condition.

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

### Step 886: `Harnessimp: load mob 922`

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
This is a giant bird.  It looks at you quizzically, then makes a noise and
looks away.
A roc is in excellent condition.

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

### Step 889: `Harnessimp: load mob 923`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks happy and carefree.  He smiles and tips his hat to you.
A citizen is in excellent condition.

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

### Step 892: `Harnessimp: load mob 924`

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
This horse is snow white with large wings.  Although it doesn't look very
threatening, it seems as though it would be dangerous if provoked.
A pegasus is in excellent condition.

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

### Step 895: `Harnessimp: load mob 925`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
This man looks as is he has been spending WAY too much time in the kitchen.
A Cook is in excellent condition.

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

### Step 898: `Harnessimp: load mob 926`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks as though he has spent a lot of time underground, guarding the
prisoners.
The Jailer is in excellent condition.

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

### Step 901: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2539, port 2539.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 902: `Harnessimp: rngseed 9039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 903: `Harnessimp: load mob 8700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 904: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The asp is a small, smooth-scaled snake the color of worn pottery.
The poison bite of this snake has felled many a mighty pharoah.
A horrible asp is in excellent condition.

<<20>>
```

</details>

### Step 905: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 906: `Harnessimp: load mob 8701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 907: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The cobra snake waves back and forth before you, its hood displaying brilliant
colors designed to serve notice to its prey that it is about to strike.
A hooded cobra snake is in excellent condition.

<<20>>
```

</details>

### Step 908: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 909: `Harnessimp: load mob 8702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 910: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The mongoose is a wily rodent, a quick hunter of nasty poisonous snakes.
She sniffs you and appears to be looking for food in your hand.
A wily little mongoose is in excellent condition.

<<20>>
```

</details>

### Step 911: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 912: `Harnessimp: load mob 8703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 913: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The pyramid watcher has made a pledge to destroy any would-be looters of
the tombs of the pharoahs.  He is clad from head to foot in utilitarian
sand-colored clothing.
A pyramid watcher is in excellent condition.

<<20>>
```

</details>

### Step 914: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 915: `Harnessimp: load mob 8704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 916: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The thief brushes against you briefly, then slinks back into the shadows.
A tomb thief is in excellent condition.

<<20>>
```

</details>

### Step 917: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 918: `Harnessimp: load mob 8705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 919: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
You see a tall, full-bearded man with a mischevious glint in his eye.  Ali Baba
has made his life from stealing things from others, including many items stolen
recently from under the nose of the hapless guardians of this pyramid.  Someday
he might get caught, but not today...
Ali Baba is in excellent condition.

<<20>>
```

</details>

### Step 920: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 921: `Harnessimp: load mob 8706`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
The carpet is simply beautiful, made from intricately woven silken material.
It seems to rise up at the touch of your feet.  Wait, it is rising, a few feet
above the ground!  In fact, it seems to be ALIVE!
The magic carpet is in excellent condition.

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

### Step 924: `Harnessimp: load mob 8707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 925: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You only see the disfigured, rotting features of decaying human flesh,
animated by the distempered spirit of a long-deceased person.
A mummy is in excellent condition.

<<20>>
```

</details>

### Step 926: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 927: `Harnessimp: load mob 8708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 928: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The sandman is exactly that -- some sort of strange being formed from the sands
of the desert floor.  It seems quite large and strong and at home in the heat
and sandy winds.
A sandman is in excellent condition.

<<20>>
```

</details>

### Step 929: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 930: `Harnessimp: load mob 8709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 931: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The efreeti is a mighty being formed from living fire.  He gazes down at you
with disdain and scorn, arms folded across his mighty chest.
The efreeti is in excellent condition.

<<20>>
```

</details>

### Step 932: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 933: `Harnessimp: load mob 8710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 934: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The column has been carved into a set of four shapely women, each facing
outward into the room.  The sandstone of the caryatid is smooth with age,
but you can still make out a deadly stone sword in the hands of each figure.
A caryatid is in excellent condition.

<<20>>
```

</details>

### Step 935: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 936: `Harnessimp: load mob 8711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 937: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The djinn is a mighty being formed from the air itself and frequently
imprisoned in a small lamp, used to do the bidding of those who find him.
He smiles down at you congenially, arms folded across his blue-tinged
skin, and strokes his goatee.
The djinn is in excellent condition.

<<20>>
```

</details>

### Step 938: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 939: `Harnessimp: load mob 8712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 940: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The hieracosphinx are cunning, small, but nasty creatures, having the heads
of birds, mighty wingspans, and a full set of four paws to rend their victims
to pieces.  They tend to be quite jealous of the sharper wits of their older
cousins.
A hieracosphinx is in excellent condition.

<<20>>
```

</details>

### Step 941: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 942: `Harnessimp: load mob 8713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 943: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The gynosphinx is a crafty but gentle creature, having the body of a
beautiful dark-skinned woman from the waist up, a feathery set of wings
and the hind legs of a mighty cat.  Right now she is confused, having
just heard a puzzling riddle from a cousin criosphinx.
A gynosphinx is in excellent condition.

<<20>>
```

</details>

### Step 944: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 945: `Harnessimp: load mob 8714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 946: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The criosphinx is a calm and friendly creature, having the head of a ram atop
the body of a well-furred feline with eagle-like wings.  He delights in riddles,
and in poking occasional fun at his easily confused lesser cousins.
A criosphinx is in excellent condition.

<<20>>
```

</details>

### Step 947: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 948: `Harnessimp: load mob 8715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 949: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The mighty androsphinx is a huge creature, with the body of a lion whose
face  is quite man-like, perhaps even handsome, and a massive pair of feathered
wings.  Tales are told of pharoahs that were rendered permanently deaf by the
mighty roar of this sphinx.
An androsphinx is in excellent condition.

<<20>>
```

</details>

### Step 950: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 951: `Harnessimp: load mob 8716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 952: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The great sphinx towers tens of feet above you, resting here in a state of
dormancy.  It has become almost indistinguishable from the sand that surrounds
it, although you can still make out the features of the handsome face that once
advised many rulers.
The great sphinx is in excellent condition.

<<20>>
```

</details>

### Step 953: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 954: `Harnessimp: load mob 8717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 955: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
As your light spills over his face and body, you can see his features begin
to fill out, swell, and harden, until an apparently healthy man stands before
you, clad only in the raiments he was left in when he last slept.  His hair is
a soft black, his skin a deep chocolate, and his tall frame is totally still,
his chest not even moving to breathe.
Ramses the Damned is in excellent condition.

<<20>>
```

</details>

### Step 956: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 957: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 752, port 752.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 958: `Harnessimp: rngseed 9041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 959: `Harnessimp: load mob 7000`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
It sure looks like something out of a horror movie. It strongly resembles
a huge figure made up from mud alone, and it sure looks like it had human
flesh for breakfast and is strongly intent on having the same for dinner.
The horrifying mudmonster is in excellent condition.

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

### Step 962: `Harnessimp: load mob 7001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 963: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
You have never in your entire life seen such a mean looking small creature,
though it looks rather peaceful, hanging there. The thought of arousing this
cruel creature doesn't seem appealing.
The small bat is in excellent condition.

<<20>>
```

</details>

### Step 964: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 965: `Harnessimp: load mob 7002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 966: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The great sewer rat is in excellent condition.

<<20>>
```

</details>

### Step 967: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 968: `Harnessimp: load mob 7003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 969: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The small spider is in excellent condition.

<<20>>
```

</details>

### Step 970: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 971: `Harnessimp: load mob 7004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 972: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The giant earth beetle is in excellent condition.

<<20>>
```

</details>

### Step 973: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 974: `Harnessimp: load mob 7005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 975: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The maggot is in excellent condition.

<<20>>
```

</details>

### Step 976: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 977: `Harnessimp: load mob 7006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 978: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
The slithering snake is in excellent condition.

<<20>>
```

</details>

### Step 979: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 980: `Harnessimp: load mob 7007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 981: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The evil wanderer is very thin.  He is dressed in a grey cloak.
The evil wanderer is in excellent condition.

<<20>>
```

</details>

### Step 982: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 983: `Harnessimp: load mob 7008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 984: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Homonculus appears in a man-like form, about 18'' tall, it has a
greenish, reptilian skin, leathery wings, and a bat-like mouth, with
teeth gleaming yellow.
The homonculus is in excellent condition.

<<20>>
```

</details>

### Step 985: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 986: `Harnessimp: load mob 7010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 987: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The head and torso of a chreffn is copper-covered, with yellow,
glowing eyes. The lower body is in an orange shading.
The evil chreffn is in excellent condition.

<<20>>
```

</details>

### Step 988: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 989: `Harnessimp: load mob 7011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 990: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It's a five feet tall, shadow monster. The shape of this creature lies
somewhere between a human and a rat. It breaths very heavily, while staring
at you with such a glint in the eyes that reminds you of immense hunger.
The shadowy morkoth is in excellent condition.

<<20>>
```

</details>

### Step 991: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 992: `Harnessimp: load mob 7013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 993: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It sure looks like something out of a horror movie. It strongly resembles
a huge figure made up from mud alone, and it sure looks like it had human
flesh for breakfast and is strongly intent on having the same for dinner.
The horrifying mudmonster is in excellent condition.

<<20>>
```

</details>

### Step 994: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 995: `Harnessimp: load mob 7040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 996: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The red dragon stares at you, angrily, as it wakes when you
arrives.  It says 'Oh, human YOU woke me up ... Hsss', while
it moves closer.  'Can one NEVER sleep in peace ... Hsss'.
The red dragon is in excellent condition.

<<20>>
```

</details>

### Step 997: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 998: `Harnessimp: load mob 7041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 999: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The sea hag is so ghastly looking that you feel the deepest fear.
Big yellow eyes and sharp teeth.  Its ears are very big,
and it has small sharp horns.  It hates beauty.
The sea hag is in excellent condition.

<<20>>
```

</details>

### Step 1000: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1001: `Harnessimp: load mob 7042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1002: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The naga are a snake-liked creature. She is covered in green-gold
scale with silvery triangles along her back. Her eyes are golden.
She notice that you look at her, and she says: 'Watch out. This way
leads to some evil creatures'.
The guardian naga is in excellent condition.

<<20>>
```

</details>

### Step 1003: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1004: `Harnessimp: load mob 7043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1005: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The basilisk is a reptilian monster. It has eight legs, and a strong
toothy jaws. It is dull brown with yellowish underbelly. It's eyes are
glowing pale green.
The scaled basilisk is in excellent condition.

<<20>>
```

</details>

### Step 1006: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1007: `Harnessimp: load mob 7044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1008: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This looks like a vaguely human blob. Big black yellow eyes, and a
mouth going a little bit out from the face. The lemure does not look
interested in you at all, but anyway it attacks. It looks like it's
mind has been burned out.
The lemure blob is in excellent condition.

<<20>>
```

</details>

### Step 1009: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1010: `Harnessimp: load mob 7045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1011: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
At the first sight you thought Jones was an orc, but when it came
closer you saw his second head. He wears an animal skin dress,
filthy and moth eaten. Jones really stinks...
Jones is in excellent condition.

<<20>>
```

</details>

### Step 1012: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1013: `Harnessimp: load mob 7046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1014: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
When you look at Herald, you feel pity. His dress are really poor,
and the one of his heads hangs down. At the rope around his stomach
hangs dead mouses and rats. He does not smell good.
Herald is in excellent condition.

<<20>>
```

</details>

### Step 1015: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1016: `Harnessimp: load mob 7200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1017: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It's a seven foot tall humanoid dressed in a purple cloak, and swinging a
black and purple rod above its head as if it was going to attack you any
moment now. In the middle of its head are four tentacles with sharp points.
The master mindflayer is in excellent condition.

<<20>>
```

</details>

### Step 1018: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1019: `Harnessimp: load mob 7201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1020: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is a horrifying monster indeed, 6'6" high. Dressed in purple and black,
and carrying a large mace in its hand. In the center of its head are four large
tentacles with very sharp points.
The senior mindflayer is in excellent condition.

<<20>>
```

</details>

### Step 1021: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1022: `Harnessimp: load mob 7202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1023: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This mindflayer is six foot high. It has a small mace in its belt, and is
dressed in purple and black cloth. It has four small tentacles in the
center of its head.
The junior mindflayer is in excellent condition.

<<20>>
```

</details>

### Step 1024: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1025: `Harnessimp: load mob 7203`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1026: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The wererat is about four foot tall. It looks very much like rat, except
that it is standing.
The ugly wererat is in excellent condition.

<<20>>
```

</details>

### Step 1027: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1028: `Harnessimp: load mob 7204`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1029: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The gigantic rat is about ten foot long from head to tail and has claws
the size of your head looking very nasty.
The gigantic rat is in excellent condition.

<<20>>
```

</details>

### Step 1030: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1031: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 526, port 526.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1032: `Harnessimp: rngseed 9042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1033: `Harnessimp: load mob 7900`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1034: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The Knight is standing here, smiling at you. He is dressed all in
white, blue and silver. He looks VERY strong, as he stands here, ready to
help the innocent.
The Grand Knight of paladins is in excellent condition.

<<20>>
```

</details>

### Step 1035: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1036: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 66, port 66.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1037: `Harnessimp: rngseed 9045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9045.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1038: `Harnessimp: load mob 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1039: `Harnessimp: look acolyte`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He's big and bad.  Don't mess with him.
The acolyte of Zump is in excellent condition.

<<20>>
```

</details>

### Step 1040: `Harnessimp: purge acolyte`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1041: `Harnessimp: load mob 3701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1042: `Harnessimp: look blob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is big, he is bad.  You don't want to fight him when he isn't chained up.
Perhaps now would be a good time to flee from him!!!  If you don't flee, you
would really suffer the consequences.
The blob is in excellent condition.

<<20>>
```

</details>

### Step 1043: `Harnessimp: purge blob`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1044: `Harnessimp: load mob 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1045: `Harnessimp: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks mean, but you feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The monster is in excellent condition.

<<20>>
```

</details>

### Step 1046: `Harnessimp: purge monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1047: `Harnessimp: load mob 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1048: `Harnessimp: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks wimpy.  You feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The wimpy monster is in excellent condition.

<<20>>
```

</details>

### Step 1049: `Harnessimp: purge monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1050: `Harnessimp: load mob 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1051: `Harnessimp: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks mean, but you feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The aggressive monster is in excellent condition.

<<20>>
```

</details>

### Step 1052: `Harnessimp: purge monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1053: `Harnessimp: load mob 3705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1054: `Harnessimp: look monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks mean, but you feel comfortable that you can kill him, especially since
he is leashed up, and you are not.
The wimpy aggressive monster is in excellent condition.

<<20>>
```

</details>

### Step 1055: `Harnessimp: purge monster`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1056: `Harnessimp: load mob 3706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1057: `Harnessimp: look big`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He looks mean, and you just might have a small problem killing him, but he
looks like a great prize!!!
The big creature is in excellent condition.

<<20>>
```

</details>

### Step 1058: `Harnessimp: purge big`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1059: `Harnessimp: load mob 3707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1060: `Harnessimp: look adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She is big and bad.  Don't mess with her.
The adept of Satin is in excellent condition.

<<20>>
```

</details>

### Step 1061: `Harnessimp: purge adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1062: `Harnessimp: load mob 3708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1063: `Harnessimp: look adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is big and bad.  Don't mess with him.
The adept of Alander is in excellent condition.

<<20>>
```

</details>

### Step 1064: `Harnessimp: purge adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1065: `Harnessimp: load mob 3709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1066: `Harnessimp: look rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The rabbit smiles at you, completely harmless!
The rabbit is in excellent condition.

<<20>>
```

</details>

### Step 1067: `Harnessimp: purge rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1068: `Harnessimp: load mob 3710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1069: `Harnessimp: look lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It smiles at you, and tries to eat your leg.
The lizard is in excellent condition.

<<20>>
```

</details>

### Step 1070: `Harnessimp: purge lizard`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1071: `Harnessimp: load mob 3711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1072: `Harnessimp: look boar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It grunts at you.
The boar is in excellent condition.

<<20>>
```

</details>

### Step 1073: `Harnessimp: purge boar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1074: `Harnessimp: load mob 3712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1075: `Harnessimp: look fox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's fur might be worth money.
The fox is in excellent condition.

<<20>>
```

</details>

### Step 1076: `Harnessimp: purge fox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1077: `Harnessimp: load mob 3713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1078: `Harnessimp: look snail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You don't see much but slime about it.
The snail is in excellent condition.

<<20>>
```

</details>

### Step 1079: `Harnessimp: purge snail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1080: `Harnessimp: load mob 3714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1081: `Harnessimp: look beast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks mean.  You'd better run.
The beast is in excellent condition.

<<20>>
```

</details>

### Step 1082: `Harnessimp: purge beast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1083: `Harnessimp: load mob 3715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1084: `Harnessimp: look bear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The bear must be bigger than you!  It wants to rip your head off.
The bear is in excellent condition.

<<20>>
```

</details>

### Step 1085: `Harnessimp: purge bear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1086: `Harnessimp: load mob 3716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1087: `Harnessimp: look wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The wolf doesn't want to be bothered.
The wolf is in excellent condition.

<<20>>
```

</details>

### Step 1088: `Harnessimp: purge wolf`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1089: `Harnessimp: load mob 3717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1090: `Harnessimp: look adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is big and bad.  Don't mess with him.
The adept of Selene is in excellent condition.

<<20>>
```

</details>

### Step 1091: `Harnessimp: purge adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1092: `Harnessimp: load mob 3718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1093: `Harnessimp: look adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is big and bad.  Don't mess with him.
The adept of Furey is in excellent condition.

<<20>>
```

</details>

### Step 1094: `Harnessimp: purge adept`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1095: `Harnessimp: load mob 3719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1096: `Harnessimp: look priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is big and bad.  Don't mess with him.
The priest of Circe is in excellent condition.

<<20>>
```

</details>

### Step 1097: `Harnessimp: purge priest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1098: `Harnessimp: load mob 3720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1099: `Harnessimp: look diploma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This horrible creature is your final test for mud school.  Kill him, and the
diploma is yours.
The diploma beast is in excellent condition.

<<20>>
```

</details>

### Step 1100: `Harnessimp: purge diploma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1101: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 174, port 174.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1102: `Harnessimp: rngseed 9046`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9046.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1103: `Harnessimp: load mob 101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1104: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A cute little blue smurf with a white hat and white boots.  You have a sudden
urge to crush him.
A smurf is in excellent condition.

<<20>>
```

</details>

### Step 1105: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1106: `Harnessimp: load mob 102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1107: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A small smurf is quietly picking berries.  He seems to hardly notice you.
A smurf is in excellent condition.

<<20>>
```

</details>

### Step 1108: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1109: `Harnessimp: load mob 103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1110: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Brainy Smurf has on his usual glasses.  Brainy Smurf isn't liked much by the
other smurfs.  They fear his knowledge.  Knowledge is power!
Brainy Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1111: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1112: `Harnessimp: load mob 104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1113: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Handy is always building something.  He never takes a break.  Why don't you
give him a break, like all of his bones.
Handy Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1114: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1115: `Harnessimp: load mob 105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1116: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Sleepy never gets enough sleep.  You would think he goes to college.  I wonder
if he has ever stayed up a whole night without sleeping.
Sleepy Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1117: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1118: `Harnessimp: load mob 106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1119: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Hefty is a total health nut.  He lifts weights, eats right, and exercises all
the time.  Won't do him much good when he's DEAD.
Hefty Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1120: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1121: `Harnessimp: load mob 107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1122: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Grumpy has never been happy in his whole life.  So why don't you just end it?
Grumpy Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1123: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1124: `Harnessimp: load mob 108`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1125: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Jokey loves to give people presents.  Too bad the present explodes when opened.
Oh well, to each his own.
Jokey Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1126: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1127: `Harnessimp: load mob 109`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1128: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Smurfette is the cutest little smurf you've ever seen.  If only she were your
size.  I wonder how much she charges the other smurfs.
Smurfette is in excellent condition.

<<20>>
```

</details>

### Step 1129: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1130: `Harnessimp: load mob 110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1131: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Yep, its Papa Smurf all right.  Red hat and boots and the funny little white
beard.  Papa Smurf treats his fellow smurfs with dignity and respect.  That
is why Papa Smurf is so popular among the ladies.
Papa Smurf is in excellent condition.

<<20>>
```

</details>

### Step 1132: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1133: `Harnessimp: load mob 111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1134: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Gargamel has never done anything right in his life.  He has caught smurfs
before but always lets them escape.  He brings true meaning to the word moron.
Gargamel is in excellent condition.

<<20>>
```

</details>

### Step 1135: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1136: `Harnessimp: load mob 112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1137: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Gargamel's worthless cat.  He is just about as dumb as Gargamel.  He should
just grab a smurf in his teeth and chew away.
Azreal is in excellent condition.

<<20>>
```

</details>

### Step 1138: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1139: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 203, port 203.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1140: `Harnessimp: rngseed 9048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9048.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1141: `Harnessimp: load mob 10401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1142: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The guardian is a stone devil, a hideous creation from the dark laboratories
of Hell.  Its black eyes stare into your soul with a hunger that makes you
shiver.  The guardian stands motionless before you.  Its rough grey skin
looks impervious to normal weapons.
The Guardian of Hell is in excellent condition.

<<20>>
```

</details>

### Step 1143: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1144: `Harnessimp: load mob 10402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1145: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A large sparkly pile of gold coins.
The pile of gold coins is in excellent condition.

<<20>>
```

</details>

### Step 1146: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1147: `Harnessimp: load mob 10403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1148: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the most handsome male you have ever seen.  The well-defined
muscles on his naked body make your mouth water.
The male Dee is in excellent condition.

<<20>>
```

</details>

### Step 1149: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1150: `Harnessimp: load mob 10404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1151: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the most beautiful female you have ever seen. The curves of her
naked body make you sweat and babble uncontrollably.
The female Dee is in excellent condition.

<<20>>
```

</details>

### Step 1152: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1153: `Harnessimp: load mob 10405`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1154: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This gold bar must be worth bucks!
The gold bar is in excellent condition.

<<20>>
```

</details>

### Step 1155: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1156: `Harnessimp: load mob 10406`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1157: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a golden-crusted pot pie filled with chicken and vegetables.
A scrumptious chicken pot pie is in excellent condition.

<<20>>
```

</details>

### Step 1158: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1159: `Harnessimp: load mob 10407`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1160: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a golden-crusted pot pie filled with beef and vegetables.
A yummy beef pot pie is in excellent condition.

<<20>>
```

</details>

### Step 1161: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1162: `Harnessimp: load mob 10408`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1163: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a golden-crusted pot pie filled with vegetables.
A yummy vegetable pot pie is in excellent condition.

<<20>>
```

</details>

### Step 1164: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1165: `Harnessimp: load mob 10409`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1166: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see the faint silhouette of a person. Looking closely at it, you can barely
make out features that would identify it as the person it was in life.
A damned soul is in excellent condition.

<<20>>
```

</details>

### Step 1167: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1168: `Harnessimp: load mob 10410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1169: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a unrecognizable person going through unheard-of and
indescribable torture. It screams out at you in pain and terror.
A tortured soul is in excellent condition.

<<20>>
```

</details>

### Step 1170: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1171: `Harnessimp: load mob 10411`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1172: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This poor soul looks as if he has been chewed on and spit out.  He writhes
He is in agony and terror as he gasps frantically for Death to answer his
desperate plea...
The half-eaten person is in excellent condition.

<<20>>
```

</details>

### Step 1173: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1174: `Harnessimp: load mob 10412`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1175: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The wall consists of greying and sinewy flesh - faces, hands,
broken bones, feet, and toes jutting from the surface. You hear low moans
of horror, pain, and sorrow issuing from within.
The living wall is in excellent condition.

<<20>>
```

</details>

### Step 1176: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1177: `Harnessimp: load mob 10413`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1178: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Rotting flesh and gore drop from the bones of this creature.
Its decaying eyes stare at you intently as it sees only your
delicious and juicy brain.
Skeletal warrior is in excellent condition.

<<20>>
```

</details>

### Step 1179: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1180: `Harnessimp: load mob 10414`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1181: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The bloody arm of some poor, luckless individual.  The stench of the
gore-covered limb makes you want to retch.
Bloody severed arm is in excellent condition.

<<20>>
```

</details>

### Step 1182: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1183: `Harnessimp: load mob 10415`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1184: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This bloody foot definitely wasn't a lucky one.
Bloody severed foot is in excellent condition.

<<20>>
```

</details>

### Step 1185: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1186: `Harnessimp: load mob 10416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1187: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
I wonder how the person that lost this smells...Hopefully not as bad as
this nose does...
Bloody severed nose is in excellent condition.

<<20>>
```

</details>

### Step 1188: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1189: `Harnessimp: load mob 10417`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1190: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see gallons and gallons of thick red blood gurgling in the fountain.
The blood from the fountain is in excellent condition.

<<20>>
```

</details>

### Step 1191: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1192: `Harnessimp: load mob 10418`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1193: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This soul is definitely clueless to as where he is. He holds a ticket
that reads #14349023402342039840293481234900049.
The lost soul is in excellent condition.

<<20>>
```

</details>

### Step 1194: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1195: `Harnessimp: load mob 10419`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1196: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This was once a person.  Now it is only a charred and smoking hulk that
is being burned for eternity.  It screams out as the flames lick at its
body and devour its flesh...
The crispy critter is in excellent condition.

<<20>>
```

</details>

### Step 1197: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1198: `Harnessimp: load mob 10420`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1199: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Stringy bits of flesh blow gently in the breeze. The bones rattle as you walk
by them.
Pile of bones is in excellent condition.

<<20>>
```

</details>

### Step 1200: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1201: `Harnessimp: load mob 10421`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1202: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
A gruesome sub-demon who used to be mortal, this is a semi-intelligent
creature who attacks, with nails and teeth, anyone it encounters.  It is
often fed upon by demon lords and princes.  Its green-and-red blotched
skin gives it a diseased and decaying look.  It somewhat resembles a
shadow or a ghost.
The manes is in excellent condition.

<<20>>
```

</details>

### Step 1203: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1204: `Harnessimp: load mob 10422`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1205: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This is a sad individual. He smells strongly of the rotten food that has been
thrown at him. He sits here chained to the wall, banished to Hell forever by
the gods.
The prisoner Raiden is in excellent condition.

<<20>>
```

</details>

### Step 1206: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1207: `Harnessimp: load mob 10423`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1208: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is sad-looking, indeed:  cuts and scrapes all over her.  Many scars
and burns cover her face and arms.  The appalling condition of her once-lovely
breasts makes you avert your eyes.
A prisoner in Hell is in excellent condition.

<<20>>
```

</details>

### Step 1209: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1210: `Harnessimp: load mob 10424`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1211: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is sad-looking, indeed:  cuts and scrapes all over him.  Many scars
and burns cover his face and arms.  One of his arms is broken at the
elbow and hangs limply by his side.
A prisoner in Hell is in excellent condition.

<<20>>
```

</details>

### Step 1212: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1213: `Harnessimp: load mob 10425`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1214: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This very large demon stands before you, licking his daggerlike teeth.
Yellow spittle runs down the scales of his blackened skin.
Demonguard is in excellent condition.

<<20>>
```

</details>

### Step 1215: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1216: `Harnessimp: load mob 10426`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1217: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You can barely make out anything on it. All you can make out are the flames
of Hell consuming it, and the smell of burning flesh.
The burning fool is in excellent condition.

<<20>>
```

</details>

### Step 1218: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1219: `Harnessimp: load mob 10427`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1220: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is the typical construction worker:  T-shirt, jeans, yellow hard hat.
As you look closer at the hard hat, you notice that it says:
             '4th DEMONsion Construction Co.'
Male construction worker is in excellent condition.

<<20>>
```

</details>

### Step 1221: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1222: `Harnessimp: load mob 10428`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1223: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is the typical construction worker:  T-shirt, jeans, yellow hard hat.
As you look closer at the hard hat, you notice that it says:
             '4th DEMONsion Construction Co.'
The female construction worker is in excellent condition.

<<20>>
```

</details>

### Step 1224: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1225: `Harnessimp: load mob 10430`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1226: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
It is an indescribably grotesque creature.  Its pale, green-yellow skin
erupts with blisters and puss.  As you look at it, it smiles at you with
sharp, blood-covered teeth.  This is definitely a face only a mother could
love.
The fire devil is in excellent condition.

<<20>>
```

</details>

### Step 1227: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1228: `Harnessimp: load mob 10431`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1229: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
It is simply a large, door-sized wall of fire.  It slowly inches across the
room, burning everything in its path, including the poor souls that are chained
to the various posts around the room.
The wall of fire is in excellent condition.

<<20>>
```

</details>

### Step 1230: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1231: `Harnessimp: load mob 10432`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1232: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This freak of a canine is rusty red to red-brown in color. Its eyes glow a
ghastly red. Its sooty black teeth and tongue are covered with green spittle
that runs down its dung covered coat.
The hell hound is in excellent condition.

<<20>>
```

</details>

### Step 1233: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1234: `Harnessimp: load mob 10433`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1235: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
As you look at the corpse, you recoil when you see that its eyes still
move.  They stare intently from its bluish face, as if pleading for your
help.
The frozen body is in excellent condition.

<<20>>
```

</details>

### Step 1236: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1237: `Harnessimp: load mob 10434`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1238: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This devil is a mix of bug, bird, humanoid, and who knows what else.
Its multi-faceted eyes stare everywhere. It goes about its business of
slowly and painfully freezing the damned souls, quickly thawing them
and then starting over. Every couple of minutes, it takes time out to
break an appendage off a nearby soul and beat the soul with it.
The ice devil is in excellent condition.

<<20>>
```

</details>

### Step 1239: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1240: `Harnessimp: load mob 10435`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1241: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This poor soul has been incased in ice, almost as though it were caught
under an iceflow.  It will desperately gasp for air for a few minutes,
then will seem to die briefly.  Always, it is restored and begins thrashing
about again.
The trapped soul is in excellent condition.

<<20>>
```

</details>

### Step 1242: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1243: `Harnessimp: load mob 10436`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1244: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
A large meat hook is imbedded deep within the back of the corpse. You
see small white maggots eating away at the body. The flesh seems to
move and wriggle with a life of its own...
The half frozen body is in excellent condition.

<<20>>
```

</details>

### Step 1245: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1246: `Harnessimp: load mob 10437`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1247: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
What a cute little penguin! Wait, why is it looking at you that way?
HEY! Penguins don't have teeth!
The killer penguin is in excellent condition.

<<20>>
```

</details>

### Step 1248: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1249: `Harnessimp: load mob 10438`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1250: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
It moves about so frantically that you can't really get a chance to look at it.
It runs about screaming, 'I SCREAM, YOU SCREAM!

WE ALL SCREAM FOR I SCREAM!!!'

The I-scream worker is in excellent condition.

<<20>>
```

</details>

### Step 1251: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1252: `Harnessimp: load mob 10439`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1253: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
He is dressed in a white jumpsuit with the words,

'Eye Spleen I Screamery'

written on it in large, yellow letters.
The Ice Screamer is in excellent condition.

<<20>>
```

</details>

### Step 1254: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1255: `Harnessimp: load mob 10440`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1256: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
This huge demon has somehow managed to fit himself into
a oversized, orange jumpsuit. The words,

'4th DEMONsion Construction Co.' are written on the
back in large, black letters.
He seems none too happy to see you.
The Demonic Foreman is in excellent condition.

<<20>>
```

</details>

### Step 1257: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1258: `Harnessimp: load mob 10441`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1259: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This very sexy secretary seems to be just sitting here amusing herself
by watching the little lights on the telephone blink. She is oblivious
to your presence and seems fascinated by the phones.
Secretary of Hell is in excellent condition.

<<20>>
```

</details>

### Step 1260: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1261: `Harnessimp: load mob 10442`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1262: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Just looking at him makes your blood boil.
AAAAAAAAAAaaaaaaaaaaaarrrrrrrrgggggghhhhh!!!!!!!!!!!
Office worker from Hell is in excellent condition.

<<20>>
```

</details>

### Step 1263: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1264: `Harnessimp: load mob 10443`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1265: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see a rather plain-looking office personel here, filing paperwork on
someone.
Records worker is in excellent condition.

<<20>>
```

</details>

### Step 1266: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1267: `Harnessimp: load mob 10444`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1268: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's a jolly old man, with red cheeks and a roly-poly belly and a laugh
as jolly as you can get. Must be Santa Claus!
Santa Claus is in excellent condition.

<<20>>
```

</details>

### Step 1269: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1270: `Harnessimp: load mob 10445`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1271: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dark, black robes hide most of his features, but you can nearly make
out his emaciated face beneath the hood.
High Priest of Hell is in excellent condition.

<<20>>
```

</details>

### Step 1272: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1273: `Harnessimp: load mob 10446`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1274: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a wooden bowl filled with blood and bits of flesh.
A bowl of blood is in excellent condition.

<<20>>
```

</details>

### Step 1275: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1276: `Harnessimp: load mob 10447`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1277: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It seems to be a lesser demon disguised as mortal. Fair trial?  Not likely.
Jury member is in excellent condition.

<<20>>
```

</details>

### Step 1278: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1279: `Harnessimp: load mob 10448`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1280: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This is the High Judge of Hell. He has never found anyone innocent
and is notorious for his painful and harsh punishments.
Judge Whopper is in excellent condition.

<<20>>
```

</details>

### Step 1281: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1282: `Harnessimp: load mob 10449`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1283: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Slimy, sleezy, and with very sharp teeth... A lawyer all right...
Lawyer from Hell is in excellent condition.

<<20>>
```

</details>

### Step 1284: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1285: `Harnessimp: load mob 10450`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1286: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She seems not to notice you, but is absorbed in her favorite soap,
'As The Hell Burns'

Complaints Officer is in excellent condition.

<<20>>
```

</details>

### Step 1287: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1288: `Harnessimp: load mob 10451`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1289: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He looks at you and says, 'I think my Kung Fu is no good'
and then goes back to practicing.

He is known to buy anything, and to sell anything sold to him.
Bastard hiramoto is in excellent condition.

<<20>>
```

</details>

### Step 1290: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1291: `Harnessimp: load mob 10452`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1292: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He is in a yellow jumpsuit with a large nuclear-warning symbol on the back.
Maintenance worker is in excellent condition.

<<20>>
```

</details>

### Step 1293: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1294: `Harnessimp: load mob 10453`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1295: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a nasty yellow-and-purple weed.
Weeds is in excellent condition.

<<20>>
```

</details>

### Step 1296: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1297: `Harnessimp: load mob 10454`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1298: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a crafty old fart who looks about 1000 years old, but his figurines
are pretty well-known.  He was rumored to have disappeared around Solace 100
years ago.
Stanley is in excellent condition.

<<20>>
```

</details>

### Step 1299: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1300: `Harnessimp: load mob 10455`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This is what used to be a horse.  Hmm, maybe - it's hard to tell.  Half
of it has been digested already.
Horse carcass is in excellent condition.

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

### Step 1303: `Harnessimp: load mob 10456`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
A large, brown-and-green, slime-covered reptile, its function seems to be
to move to each food item and barf acid all over it.
Stomach dragon is in excellent condition.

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

### Step 1306: `Harnessimp: load mob 10457`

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
It's one of those really nasty pieces of food in the refrigerator that
disappears, and you wonder if it just walked away....
Rancid turkey leg is in excellent condition.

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

### Step 1309: `Harnessimp: load mob 10458`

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
He is dressed in a black jumpsuit with a large nuclear-warning symbol on
the back.
Reactor specialist is in excellent condition.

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

### Step 1312: `Harnessimp: load mob 10459`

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
He is dressed in a black jumpsuit with a large lighting bolt symbol on
the back.
Reactor worker is in excellent condition.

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

### Step 1315: `Harnessimp: load mob 10460`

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

Same on both (9 lines).

<details><summary>output</summary>

```text
A balding fat man with jelly stains on his uniform.

He suddenly spills his coffee and shouts out, 'DOH!'
Warning lights blink rapidly as the coffee shorts out the control panel.
Homer calmly stands up, unplugs the control panel, and sits down
for a nap.
Homer Simpson is in excellent condition.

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

### Step 1318: `Harnessimp: load mob 10461`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1319: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Mmmmmm...Don't you just want to take a bite?
Devil's food cake is in excellent condition.

<<20>>
```

</details>

### Step 1320: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1321: `Harnessimp: load mob 10462`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1322: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He spots you and screams, 'Git awa froom mi food!  I'll kill you!'
Mad cook is in excellent condition.

<<20>>
```

</details>

### Step 1323: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1324: `Harnessimp: load mob 10463`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1325: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about her.
Frantic lady is in excellent condition.

<<20>>
```

</details>

### Step 1326: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1327: `Harnessimp: load mob 10464`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1328: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
Nuclear technician is in excellent condition.

<<20>>
```

</details>

### Step 1329: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1330: `Harnessimp: load mob 10465`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1331: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
Stray proton is in excellent condition.

<<20>>
```

</details>

### Step 1332: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1333: `Harnessimp: load mob 10466`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1334: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about it.
Radiation is in excellent condition.

<<20>>
```

</details>

### Step 1335: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1336: `Harnessimp: load mob 10467`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1337: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
He kinda reminds you of an old Bart Simpson.  He seems to be enjoying
the panic button at the moment, chuckling happily as workers on the
reactor floor below frantically check dials and gauges, while lights
are flashing and sirens are screaming in the background.
The Chief Engineer of Hell is in excellent condition.

<<20>>
```

</details>

### Step 1338: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1339: `Harnessimp: load mob 10468`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1340: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
This large, black-scaled demon laughs merrily as he watches poor souls
scream out in pain. He pokes and picks at the flesh of the damned who
were unlucky enough to be tortured close to him.  His black-taloned
nails rip slowly through their flesh as he cackles with glee at the
sounds of their unending pain...
The Greater Fire Demon is in excellent condition.

<<20>>
```

</details>

### Step 1341: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1342: `Harnessimp: load mob 10469`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1343: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This enormous carcass looks as if it came from a small dragon or a very
large cow.
Side of frozen beef is in excellent condition.

<<20>>
```

</details>

### Step 1344: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1345: `Harnessimp: load mob 10470`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1346: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A vicious-looking pit bull / demon-dog mix is here, slobbering on the donuts.
Guard dog is in excellent condition.

<<20>>
```

</details>

### Step 1347: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1348: `Harnessimp: load mob 10471`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1349: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Mmmmmmm.....Steak....Mmmmmm...You feel your mouth start to water.
Juicy steak is in excellent condition.

<<20>>
```

</details>

### Step 1350: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1351: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7335, port 7335.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1352: `Harnessimp: rngseed 9049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9049.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1353: `Harnessimp: load mob 2800`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1354: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Jet black fur covers this beast.  You stare at his two huge red eyes.  You can
count at least 50 teeth on this monster.  You can't tell whether it is blood or
saliva dripping from the beast's jaw.  The guardian beast snarls again.
The guardian beast is in excellent condition.

<<20>>
```

</details>

### Step 1355: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1356: `Harnessimp: load mob 2801`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1357: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a tall, wiry, furry humanoid.
Your eyes lock with his.  He smiles, puts down his bone, and reaches for one
of yours!!
The young troll is in excellent condition.

<<20>>
```

</details>

### Step 1358: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1359: `Harnessimp: load mob 2802`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1360: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a tall, lean, furry humanoid.
He is busy licking the ticks off of his beast.
His eyes dart toward you, as he realizes you are one third his size.
The medium troll is in excellent condition.

<<20>>
```

</details>

### Step 1361: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1362: `Harnessimp: load mob 2803`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1363: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a large, chubby, furry humanoid.
He is trying to stuff an arm in a hole in the wall.
He notices you and gargles "WANNA JOIN?".
A baby troll is in excellent condition.

<<20>>
```

</details>

### Step 1364: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1365: `Harnessimp: load mob 2804`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1366: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a gigantic, muscular, furry humanoid.
He gasps as he notices your intrusion.
You gasp as you realize you have intruded upon his acts of passion!
The giant troll is in excellent condition.

<<20>>
```

</details>

### Step 1367: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1368: `Harnessimp: load mob 2805`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1369: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
She is a huge, grotesque, furry humanoid.
She moans in passion but gasps as she notices you.
Her smiles turn into snarls as she screams at you!
The large female troll is in excellent condition.

<<20>>
```

</details>

### Step 1370: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1371: `Harnessimp: load mob 2806`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1372: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is thick and long.  You can't find a head on this thing.
It moves quickly, from corpse to corpse.
A fat worm is in excellent condition.

<<20>>
```

</details>

### Step 1373: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1374: `Harnessimp: load mob 2807`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1375: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Jet black fur covers this beast.
You stare at his two huge red eyes.  You can count at least 50 teeth on this
beast.  You can't tell whether it is blood or saliva dripping from the beast's
jaw.  The roving beast snarls at you.
The roving beast is in excellent condition.

<<20>>
```

</details>

### Step 1376: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1377: `Harnessimp: load mob 2808`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1378: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
He is a tall, lean, furry humanoid.
He notices you, and is satisfied to find what he is looking for.
He advances toward you.
The medium troll is in excellent condition.

<<20>>
```

</details>

### Step 1379: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1380: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 180, port 180.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1381: `Harnessimp: rngseed 9050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9050.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1382: `Harnessimp: load mob 7800`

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

Same on both (6 lines).

<details><summary>output</summary>

```text
A beast is the size of the largest common dog.  It has a greenish coat with
brown spots.  Its shape, along with its colors, make this cooshee almost
undetectable as it moves.
A cooshee is in excellent condition.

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

### Step 1385: `Harnessimp: load mob 7801`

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

Same on both (7 lines).

<details><summary>output</summary>

```text
This elf is almost as tall as you are, but much slimmer and agile.  You see
hatred in his eyes, and you try to avoid his stare.  His tense body looks ready
to spring upon you, like a mountain lion stalking its prey.  He sees you
noticing him, and quietly disappears.
A valley elf is in excellent condition.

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

### Step 1388: `Harnessimp: load mob 7802`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This elf is almost as tall as you are, but much slimmer and more agile.
She glares at you, then quickly disappears before you see more of her.
A valley elf is in excellent condition.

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

### Step 1391: `Harnessimp: load mob 7803`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This elf is almost as tall as you are, but much slimmer and more agile.
He glares at your intrusion and attacks with menace.
A valley elf sentry is in excellent condition.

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

### Step 1394: `Harnessimp: load mob 7804`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This elf is almost as tall as you are, but much slimmer and more agile.
She glares at your intrusion and attacks with menace.
A valley elf sentry is in excellent condition.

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

### Step 1397: `Harnessimp: load mob 7805`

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
The elf notices your intrusion and attacks with determination.
A valley elf scout is in excellent condition.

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

### Step 1400: `Harnessimp: load mob 7806`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
She is currently doing some menial chores, and ignores your intrusion except
when you are in her way.
A valley elf is in excellent condition.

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

### Step 1403: `Harnessimp: load mob 7807`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This elf looks quite old, probably twenty or more times your age.  He looks
quite potent, though.
A valley elf elder is in excellent condition.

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

### Step 1406: `Harnessimp: load mob 7808`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This elf looks quite old, probably twenty or more times your age.  She looks
quite potent, though.
A valley elf elder is in excellent condition.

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

### Step 1409: `Harnessimp: load mob 7809`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This big beast looks like a small red dragon, but has many more heads than a
regular dragon, too.  It doesn't look happy.
The pyrohydra is in excellent condition.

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

### Step 1412: `Harnessimp: load mob 7810`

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

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks old and feeble.
An old hermit is in excellent condition.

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

### Step 1415: `Harnessimp: load mob 7811`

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
Talemon looks harmless, but the fireballs he throws at you don't.
Talemon is in excellent condition.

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

### Step 1418: `Harnessimp: load mob 7812`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
This daemon is unhappy with its summoned job, and is willing to take out it's
anger at you!
The guardian daemon is in excellent condition.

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

### Step 1421: `Harnessimp: load mob 7813`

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
The wolf is covered with brown hair.  It looks at you with fright.
A wolf is in excellent condition.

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

### Step 1424: `Harnessimp: load mob 7814`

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

Same on both (5 lines).

<details><summary>output</summary>

```text
With horns and spots over coarse, brown hair, this beast is the spit and
image of ... an antelope.
An antelope is in excellent condition.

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

### Step 1427: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 370, port 370.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1428: `Harnessimp: rngseed 9051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9051.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1429: `Harnessimp: load mob 1601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1430: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The killer frog looks ravenous.
A killer frog is in excellent condition.

<<20>>
```

</details>

### Step 1431: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1432: `Harnessimp: load mob 1602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1433: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you look, the figure seems to shift and move ...
The stone gargoyle is in excellent condition.

<<20>>
```

</details>

### Step 1434: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1435: `Harnessimp: load mob 1603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1436: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks ready to attack!
An angry gargoyle is in excellent condition.

<<20>>
```

</details>

### Step 1437: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1438: `Harnessimp: load mob 1604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1439: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He snarls at you and says LEAVE OR DIE!
The elite gargoyle is in excellent condition.

<<20>>
```

</details>

### Step 1440: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1441: `Harnessimp: load mob 1605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1442: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
She says 'I can SEE you! I have been waiting ...'.
The gargoyle shaman is in excellent condition.

<<20>>
```

</details>

### Step 1443: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1444: `Harnessimp: load mob 1606`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1445: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The plant looks something like a Venus fly-trap, only MUCH larger.
A carnivorous plant is in excellent condition.

<<20>>
```

</details>

### Step 1446: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1447: `Harnessimp: load mob 1607`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1448: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It thinks that perhaps you would make a better meal.
A gruesome ogre is in excellent condition.

<<20>>
```

</details>

### Step 1449: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1450: `Harnessimp: load mob 1608`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1451: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The Shadow is vaguely humanoid. Two glowing pinpoints look at you.
A shadow is in excellent condition.

<<20>>
```

</details>

### Step 1452: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1453: `Harnessimp: load mob 1609`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1454: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He glares at you savagely and charges!
An evil wight is in excellent condition.

<<20>>
```

</details>

### Step 1455: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1456: `Harnessimp: load mob 1610`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1457: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This powerful creature wonders whether to kill you or not ...
A burly minotaur is in excellent condition.

<<20>>
```

</details>

### Step 1458: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1459: `Harnessimp: load mob 1612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1460: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks up at you and screams 'SO! Coming to steal my hoard!'
The savage minotaur is in excellent condition.

<<20>>
```

</details>

### Step 1461: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1462: `Harnessimp: load mob 1613`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1463: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He looks at you, and a sinister grin slowly spreads on his face ...
The captain is in excellent condition.

<<20>>
```

</details>

### Step 1464: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1465: `Harnessimp: load mob 1614`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1466: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a huge black blob that oozes about the room. Its heading toward YOU!
The black pudding is in excellent condition.

<<20>>
```

</details>

### Step 1467: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1468: `Harnessimp: load mob 1615`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1469: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The golem appears to be made of some kind of clay, enchanted to come to life!
A lesser golem is in excellent condition.

<<20>>
```

</details>

### Step 1470: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1471: `Harnessimp: load mob 1616`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1472: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It thunders loudly 'I must protect my Master's wealth!'
The ancient wyvern is in excellent condition.

<<20>>
```

</details>

### Step 1473: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1474: `Harnessimp: load mob 1617`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1475: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Terror fills your heart as you view this master of the undead.
The spectre is in excellent condition.

<<20>>
```

</details>

### Step 1476: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1477: `Harnessimp: load mob 1702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1478: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The trapper is clad mostly in the fur of various animals he's caught.
A trapper is in excellent condition.

<<20>>
```

</details>

### Step 1479: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1480: `Harnessimp: load mob 1704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1481: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The hunter is rugged and sturdy from his occupation.
A hunter is in excellent condition.

<<20>>
```

</details>

### Step 1482: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1483: `Harnessimp: load mob 1706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1484: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The years of wanderings have left the ranger hardened and strong.
A ranger is in excellent condition.

<<20>>
```

</details>

### Step 1485: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1486: `Harnessimp: load mob 1707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1487: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This individual has quite a reputation at the local trading posts!
A ranger leader is in excellent condition.

<<20>>
```

</details>

### Step 1488: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1489: `Harnessimp: load mob 1708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1490: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see nothing special about him.
The Lord of the Rangers is in excellent condition.

<<20>>
```

</details>

### Step 1491: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1492: `Harnessimp: load mob 1710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1493: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The centaur has the upper torso of a man and lower body of a horse.
A centaur is in excellent condition.

<<20>>
```

</details>

### Step 1494: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1495: `Harnessimp: load mob 1711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1496: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The centaur has the upper torso of a woman and lower body of a horse.
A centaur is in excellent condition.

<<20>>
```

</details>

### Step 1497: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1498: `Harnessimp: load mob 1712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1499: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This centaur has lived a full life.
An old centaur is in excellent condition.

<<20>>
```

</details>

### Step 1500: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1501: `Harnessimp: load mob 1714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1502: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The elders act as counselors and advisors to the chief.
An elder centaur is in excellent condition.

<<20>>
```

</details>

### Step 1503: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1504: `Harnessimp: load mob 1715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1505: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
He appears to be blocking entrance to the next room.
A centaur guard is in excellent condition.

<<20>>
```

</details>

### Step 1506: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1507: `Harnessimp: load mob 1716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1508: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
He has been the leader of this tribe for many years, and has acquired much
wisdom.
The centaur chief is in excellent condition.

<<20>>
```

</details>

### Step 1509: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1510: `Harnessimp: load mob 1720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1511: `Harnessimp: look oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
As you watch this strange creature, its position seems to flicker and shift.
A displacer beast is in excellent condition.

<<20>>
```

</details>

### Step 1512: `Harnessimp: purge oldstyle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1513: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 620, port 620.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1514: `final drain`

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

- **No DRIFT START.** 21 rngcheck steps, and stock and port agree in every one.
- **Coverage (fix round 1, M1).** 488 mob indexes from 23 areas, reseeded per area, in room 1: load mob, `look <mob>` (its description, its condition and its equipment), purge.
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** Port and runner at 686e7ab (the round-5 runner, 8860fb0). The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches.
- 1514 steps, 1591 passes on each server.
