# Differential run: `census_descs_objs`

| | |
|---|---|
| Scenario | `census_descs_objs` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 686e7ab |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 1: 8 hunks not allowed (1 timing), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4 |
| Steps | 1594, 1671 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | 4 hunks, telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 2 (closed) |  | 1 hunk, timing |
| 4 | login Harnessimp | 6 / 6 |  | 3 hunks, telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 302 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 8 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 9 | Harnessimp: goto 1 | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 9001 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: load obj 600 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Harnessimp: look handaxe | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: load obj 601 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: look meat | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: drop meat | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16 / 16 | same |
| 20 | Harnessimp: rngseed 9002 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: load obj 1102 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: look sign | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 25 | Harnessimp: rngseed 9003 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: load obj 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: look scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: drop scimitar | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: load obj 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: look pit | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load obj 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: look lantern | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: drop lantern | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load obj 3039 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load obj 3040 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: load obj 3041 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load obj 3042 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: load obj 3044 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: look wand | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load obj 3050 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: look raft | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: drop raft | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: load obj 3051 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: look canoe | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: drop canoe | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load obj 3100 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: look cup | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: drop tea | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: load obj 3101 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: look cup | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: drop coffee | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: load obj 3102 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: look cup | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: drop water | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: load obj 3120 | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: load obj 3121 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: load obj 3122 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: load obj 3123 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: load obj 3124 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: load obj 3130 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: look drawer | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: load obj 3131 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: look safe | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: load obj 3132 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: look silver | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: drop silver | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: load obj 3133 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: look city | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: drop city | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: load obj 3134 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: look bench | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: look fountain | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: load obj 3137 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: load obj 3139 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: look letter | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: load obj 3140 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: look notice | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: load obj 3150 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: look coffee | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: drop coffee | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: load obj 3151 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: look soup | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: drop soup | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: load obj 3152 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: look stew | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: drop bowl | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: load obj 3153 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: look biscuit | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: drop biscuit | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: load obj 3154 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: look beer | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: drop beer | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: load obj 3162 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: load obj 3163 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: load obj 3164 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: load obj 3165 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: load obj 3166 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: load obj 3167 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: load obj 3168 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: load obj 3240 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: load obj 3241 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: load obj 3242 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: load obj 3349 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: look long | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: drop long | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: load obj 3350 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: load obj 3351 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: load obj 3352 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: look mace | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: load obj 3353 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: look vest | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: drop vest | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: load obj 3354 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: load obj 3355 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: load obj 3356 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: look helmet | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: drop helmet | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: load obj 3357 | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: look leggings | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: drop leggings | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: load obj 3358 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: look boots | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: load obj 3359 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: look gloves | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: drop gloves | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: load obj 3360 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: look sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: drop sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: load obj 3361 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: look cape | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: drop cape | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: load obj 3362 | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: look belt | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: drop belt | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: load obj 3363 | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: look bracer | 1 (prompt) / 1 (prompt) |  | same |
| 250 | Harnessimp: drop bracer | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 252 | Harnessimp: load obj 3365 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: look banner | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: drop banner | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: load obj 3371 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: load obj 3372 | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: look band | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: drop band | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 282 / 282 | same |
| 265 | Harnessimp: rngseed 9004 | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: load obj 300 | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: look herbs | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: drop herbs | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: load obj 301 | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: look herbs | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: drop herbs | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: load obj 302 | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: look plant | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: drop plant | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: load obj 303 | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: look blood | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: drop blood | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: load obj 304 | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: look wild | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: drop wild | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: load obj 307 | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: look amulet | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: drop amulet | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: load obj 308 | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: load obj 309 | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: look roast | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: drop rabbit | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: load obj 310 | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: look template | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: drop template | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: load obj 311 | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: look leather | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: load obj 312 | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: look ritual | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 53 / 53 | same |
| 313 | Harnessimp: rngseed 9005 | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: load obj 6000 | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: look axe | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: load obj 6001 | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: look shirt | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: drop shirt | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: load obj 6002 | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: look boots | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: load obj 6003 | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: look fireplace | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: load obj 6005 | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: look chest | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: drop chest | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: load obj 6006 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: load obj 6007 | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: look coins | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: drop coins | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: load obj 6010 | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: look blackberries | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: drop blackberries | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: load obj 6011 | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: look mushroom | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: drop mushroom | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: load obj 6102 | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: look opening | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: look tree | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: load obj 6106 | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: look toadstool | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: drop toadstool | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: load obj 6107 | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: look toadstool | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: drop toadstool | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: load obj 6110 | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: load obj 6111 | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: load obj 6112 | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: look crown | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: drop crown | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: load obj 6114 | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 70 / 70 | same |
| 378 | Harnessimp: rngseed 9006 | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: load obj 1001 | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: look rose | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: drop rose | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 384 | Harnessimp: rngseed 9007 | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: load obj 6309 | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 390 | Harnessimp: rngseed 9008 | 1 (prompt) / 1 (prompt) |  | same |
| 391 | Harnessimp: load obj 7700 | 1 (prompt) / 1 (prompt) |  | same |
| 392 | Harnessimp: look hammer | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Harnessimp: drop hammer | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 395 | Harnessimp: load obj 7701 | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Harnessimp: load obj 7702 | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Harnessimp: look tablet | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Harnessimp: drop tablet | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Harnessimp: load obj 7703 | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Harnessimp: load obj 7704 | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Harnessimp: look amulet | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Harnessimp: drop amulet | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Harnessimp: load obj 7705 | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Harnessimp: look talisman | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Harnessimp: drop talisman | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Harnessimp: load obj 7706 | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Harnessimp: look knife | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Harnessimp: drop knife | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Harnessimp: load obj 7707 | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Harnessimp: load obj 7708 | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Harnessimp: load obj 7709 | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Harnessimp: load obj 7710 | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Harnessimp: load obj 7711 | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Harnessimp: look flail | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Harnessimp: drop flail | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Harnessimp: load obj 7712 | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Harnessimp: load obj 7713 | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Harnessimp: drop stone | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Harnessimp: load obj 7714 | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Harnessimp: look powder | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Harnessimp: drop powder | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Harnessimp: load obj 7715 | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Harnessimp: look vest | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Harnessimp: drop vest | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Harnessimp: load obj 7716 | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Harnessimp: look skirt | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Harnessimp: drop skirt | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Harnessimp: load obj 7717 | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Harnessimp: look sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Harnessimp: drop sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 463 | Harnessimp: load obj 7718 | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Harnessimp: look gauntlets | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Harnessimp: drop gauntlets | 1 (prompt) / 1 (prompt) |  | same |
| 466 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 467 | Harnessimp: load obj 7719 | 1 (prompt) / 1 (prompt) |  | same |
| 468 | Harnessimp: look vest | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Harnessimp: drop vest | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 471 | Harnessimp: load obj 7720 | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Harnessimp: load obj 7721 | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Harnessimp: load obj 7722 | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Harnessimp: load obj 7723 | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Harnessimp: look mint | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Harnessimp: drop mint | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Harnessimp: load obj 7724 | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Harnessimp: look pentagram | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Harnessimp: drop pentagram | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Harnessimp: load obj 7725 | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Harnessimp: look pouch | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Harnessimp: drop pouch | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 138 / 138 | same |
| 496 | Harnessimp: rngseed 9011 | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Harnessimp: load obj 3400 | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Harnessimp: look candlestick | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Harnessimp: drop candlestick | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Harnessimp: load obj 3402 | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Harnessimp: look tickler | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Harnessimp: drop tickler | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Harnessimp: load obj 3403 | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Harnessimp: look plasma | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Harnessimp: drop plasma | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Harnessimp: load obj 3410 | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Harnessimp: look rod | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Harnessimp: drop rod | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Harnessimp: load obj 3411 | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Harnessimp: look large | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Harnessimp: drop large | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Harnessimp: load obj 3412 | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Harnessimp: look head | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Harnessimp: drop head | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Harnessimp: load obj 3413 | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Harnessimp: look black | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Harnessimp: load obj 3414 | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Harnessimp: look thin | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Harnessimp: drop rapier | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Harnessimp: load obj 3415 | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Harnessimp: look sarcophagus | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Harnessimp: load obj 3416 | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Harnessimp: drop iron | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Harnessimp: load obj 3417 | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Harnessimp: look wineflask | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Harnessimp: drop flask | 1 (prompt) / 1 (prompt) |  | same |
| 539 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 540 | Harnessimp: load obj 3419 | 1 (prompt) / 1 (prompt) |  | same |
| 541 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 542 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 543 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 544 | Harnessimp: load obj 3420 | 1 (prompt) / 1 (prompt) |  | same |
| 545 | Harnessimp: look rathcor | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Harnessimp: load obj 3421 | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Harnessimp: look rusty | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Harnessimp: drop rusty | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Harnessimp: load obj 3422 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Harnessimp: drop piece | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Harnessimp: load obj 3423 | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Harnessimp: look smock | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Harnessimp: drop smock | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Harnessimp: load obj 3424 | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Harnessimp: load obj 3425 | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Harnessimp: look auburn | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Harnessimp: drop auburn | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Harnessimp: load obj 3426 | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Harnessimp: look bar | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Harnessimp: drop bar | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Harnessimp: load obj 3427 | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Harnessimp: look dark | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Harnessimp: drop cape | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Harnessimp: load obj 3428 | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Harnessimp: look flaming | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Harnessimp: drop flaming | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Harnessimp: load obj 3429 | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Harnessimp: look breast | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Harnessimp: drop breast | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Harnessimp: load obj 3430 | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 121 / 121 | same |
| 588 | Harnessimp: rngseed 9012 | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Harnessimp: load obj 6600 | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Harnessimp: look axe | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Harnessimp: load obj 6601 | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Harnessimp: load obj 6621 | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Harnessimp: look robe | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Harnessimp: drop robe | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Harnessimp: load obj 6622 | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Harnessimp: look broom | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Harnessimp: drop broom | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Harnessimp: load obj 6646 | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Harnessimp: load obj 6647 | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Harnessimp: look gun | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Harnessimp: drop gun | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 45 / 45 | same |
| 614 | Harnessimp: rngseed 9014 | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Harnessimp: load obj 8600 | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Harnessimp: look motto | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Harnessimp: look bells | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Harnessimp: drop bells | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Harnessimp: load obj 8601 | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Harnessimp: look handkerchief | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Harnessimp: drop handkerchief | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Harnessimp: load obj 8602 | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Harnessimp: look sash | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Harnessimp: drop sash | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Harnessimp: load obj 8603 | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Harnessimp: look stick | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 633 | Harnessimp: rngseed 9017 | 1 (prompt) / 1 (prompt) |  | same |
| 634 | Harnessimp: load obj 6513 | 1 (prompt) / 1 (prompt) |  | same |
| 635 | Harnessimp: look note | 1 (prompt) / 1 (prompt) |  | same |
| 636 | Harnessimp: drop note | 1 (prompt) / 1 (prompt) |  | same |
| 637 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Harnessimp: load obj 6519 | 1 (prompt) / 1 (prompt) |  | same |
| 639 | Harnessimp: look birth | 1 (prompt) / 1 (prompt) |  | same |
| 640 | Harnessimp: drop pills | 1 (prompt) / 1 (prompt) |  | same |
| 641 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 642 | Harnessimp: load obj 6520 | 1 (prompt) / 1 (prompt) |  | same |
| 643 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 644 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 645 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 646 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 21 / 21 | same |
| 647 | Harnessimp: rngseed 9020 | 1 (prompt) / 1 (prompt) |  | same |
| 648 | Harnessimp: load obj 9302 | 1 (prompt) / 1 (prompt) |  | same |
| 649 | Harnessimp: look arm | 1 (prompt) / 1 (prompt) |  | same |
| 650 | Harnessimp: drop arm | 1 (prompt) / 1 (prompt) |  | same |
| 651 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 652 | Harnessimp: load obj 9304 | 1 (prompt) / 1 (prompt) |  | same |
| 653 | Harnessimp: look belt | 1 (prompt) / 1 (prompt) |  | same |
| 654 | Harnessimp: drop belt | 1 (prompt) / 1 (prompt) |  | same |
| 655 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 656 | Harnessimp: load obj 9306 | 1 (prompt) / 1 (prompt) |  | same |
| 657 | Harnessimp: look fleece | 1 (prompt) / 1 (prompt) |  | same |
| 658 | Harnessimp: drop fleece | 1 (prompt) / 1 (prompt) |  | same |
| 659 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 660 | Harnessimp: load obj 9307 | 1 (prompt) / 1 (prompt) |  | same |
| 661 | Harnessimp: look hoof | 1 (prompt) / 1 (prompt) |  | same |
| 662 | Harnessimp: drop hoof | 1 (prompt) / 1 (prompt) |  | same |
| 663 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 664 | Harnessimp: load obj 9308 | 1 (prompt) / 1 (prompt) |  | same |
| 665 | Harnessimp: look mask | 1 (prompt) / 1 (prompt) |  | same |
| 666 | Harnessimp: drop mask | 1 (prompt) / 1 (prompt) |  | same |
| 667 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 668 | Harnessimp: load obj 9309 | 1 (prompt) / 1 (prompt) |  | same |
| 669 | Harnessimp: look shell | 1 (prompt) / 1 (prompt) |  | same |
| 670 | Harnessimp: drop shell | 1 (prompt) / 1 (prompt) |  | same |
| 671 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 672 | Harnessimp: load obj 9310 | 1 (prompt) / 1 (prompt) |  | same |
| 673 | Harnessimp: look skin | 1 (prompt) / 1 (prompt) |  | same |
| 674 | Harnessimp: drop skin | 1 (prompt) / 1 (prompt) |  | same |
| 675 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 676 | Harnessimp: load obj 9311 | 1 (prompt) / 1 (prompt) |  | same |
| 677 | Harnessimp: look bracelet | 1 (prompt) / 1 (prompt) |  | same |
| 678 | Harnessimp: drop bracelet | 1 (prompt) / 1 (prompt) |  | same |
| 679 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 680 | Harnessimp: load obj 9312 | 1 (prompt) / 1 (prompt) |  | same |
| 681 | Harnessimp: look scale | 1 (prompt) / 1 (prompt) |  | same |
| 682 | Harnessimp: drop scale | 1 (prompt) / 1 (prompt) |  | same |
| 683 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 684 | Harnessimp: load obj 9313 | 1 (prompt) / 1 (prompt) |  | same |
| 685 | Harnessimp: look scale | 1 (prompt) / 1 (prompt) |  | same |
| 686 | Harnessimp: drop scale | 1 (prompt) / 1 (prompt) |  | same |
| 687 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 688 | Harnessimp: load obj 9314 | 1 (prompt) / 1 (prompt) |  | same |
| 689 | Harnessimp: look sting | 1 (prompt) / 1 (prompt) |  | same |
| 690 | Harnessimp: drop sting | 1 (prompt) / 1 (prompt) |  | same |
| 691 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 692 | Harnessimp: load obj 9315 | 1 (prompt) / 1 (prompt) |  | same |
| 693 | Harnessimp: look arrow | 1 (prompt) / 1 (prompt) |  | same |
| 694 | Harnessimp: drop arrow | 1 (prompt) / 1 (prompt) |  | same |
| 695 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 696 | Harnessimp: load obj 9316 | 1 (prompt) / 1 (prompt) |  | same |
| 697 | Harnessimp: look bow | 1 (prompt) / 1 (prompt) |  | same |
| 698 | Harnessimp: drop bow | 1 (prompt) / 1 (prompt) |  | same |
| 699 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 700 | Harnessimp: load obj 9317 | 1 (prompt) / 1 (prompt) |  | same |
| 701 | Harnessimp: look horn | 1 (prompt) / 1 (prompt) |  | same |
| 702 | Harnessimp: drop horns | 1 (prompt) / 1 (prompt) |  | same |
| 703 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: load obj 9318 | 1 (prompt) / 1 (prompt) |  | same |
| 705 | Harnessimp: look vessel | 1 (prompt) / 1 (prompt) |  | same |
| 706 | Harnessimp: drop vessel | 1 (prompt) / 1 (prompt) |  | same |
| 707 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 708 | Harnessimp: load obj 9319 | 1 (prompt) / 1 (prompt) |  | same |
| 709 | Harnessimp: look tail | 1 (prompt) / 1 (prompt) |  | same |
| 710 | Harnessimp: drop tail | 1 (prompt) / 1 (prompt) |  | same |
| 711 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 712 | Harnessimp: load obj 9320 | 1 (prompt) / 1 (prompt) |  | same |
| 713 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 714 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 715 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 716 | Harnessimp: load obj 9321 | 1 (prompt) / 1 (prompt) |  | same |
| 717 | Harnessimp: look sceptre | 1 (prompt) / 1 (prompt) |  | same |
| 718 | Harnessimp: drop sceptre | 1 (prompt) / 1 (prompt) |  | same |
| 719 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 720 | Harnessimp: load obj 9322 | 1 (prompt) / 1 (prompt) |  | same |
| 721 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 722 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 723 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 724 | Harnessimp: load obj 9328 | 1 (prompt) / 1 (prompt) |  | same |
| 725 | Harnessimp: look chains | 1 (prompt) / 1 (prompt) |  | same |
| 726 | Harnessimp: drop chains | 1 (prompt) / 1 (prompt) |  | same |
| 727 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 728 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 123 / 123 | same |
| 729 | Harnessimp: rngseed 9022 | 1 (prompt) / 1 (prompt) |  | same |
| 730 | Harnessimp: load obj 3600 | 1 (prompt) / 1 (prompt) |  | same |
| 731 | Harnessimp: look candlestick | 1 (prompt) / 1 (prompt) |  | same |
| 732 | Harnessimp: drop candlestick | 1 (prompt) / 1 (prompt) |  | same |
| 733 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 734 | Harnessimp: load obj 3601 | 1 (prompt) / 1 (prompt) |  | same |
| 735 | Harnessimp: look brandy | 1 (prompt) / 1 (prompt) |  | same |
| 736 | Harnessimp: drop brandy | 1 (prompt) / 1 (prompt) |  | same |
| 737 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 738 | Harnessimp: load obj 3602 | 1 (prompt) / 1 (prompt) |  | same |
| 739 | Harnessimp: look brandy | 1 (prompt) / 1 (prompt) |  | same |
| 740 | Harnessimp: drop brandy | 1 (prompt) / 1 (prompt) |  | same |
| 741 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 742 | Harnessimp: load obj 3603 | 1 (prompt) / 1 (prompt) |  | same |
| 743 | Harnessimp: look wheelbarrow | 1 (prompt) / 1 (prompt) |  | same |
| 744 | Harnessimp: drop wheelbarrow | 1 (prompt) / 1 (prompt) |  | same |
| 745 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 746 | Harnessimp: load obj 3604 | 1 (prompt) / 1 (prompt) |  | same |
| 747 | Harnessimp: look shovel | 1 (prompt) / 1 (prompt) |  | same |
| 748 | Harnessimp: drop shovel | 1 (prompt) / 1 (prompt) |  | same |
| 749 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 750 | Harnessimp: load obj 3605 | 1 (prompt) / 1 (prompt) |  | same |
| 751 | Harnessimp: look rake | 1 (prompt) / 1 (prompt) |  | same |
| 752 | Harnessimp: drop rake | 1 (prompt) / 1 (prompt) |  | same |
| 753 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 754 | Harnessimp: load obj 3610 | 1 (prompt) / 1 (prompt) |  | same |
| 755 | Harnessimp: look skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 756 | Harnessimp: drop skeleton | 1 (prompt) / 1 (prompt) |  | same |
| 757 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 758 | Harnessimp: load obj 3611 | 1 (prompt) / 1 (prompt) |  | same |
| 759 | Harnessimp: look amethyst | 1 (prompt) / 1 (prompt) |  | same |
| 760 | Harnessimp: drop amethyst | 1 (prompt) / 1 (prompt) |  | same |
| 761 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 762 | Harnessimp: load obj 3612 | 1 (prompt) / 1 (prompt) |  | same |
| 763 | Harnessimp: look pendant | 1 (prompt) / 1 (prompt) |  | same |
| 764 | Harnessimp: drop pendant | 1 (prompt) / 1 (prompt) |  | same |
| 765 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 766 | Harnessimp: load obj 3613 | 1 (prompt) / 1 (prompt) |  | same |
| 767 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 768 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 769 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 770 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 74 / 74 | same |
| 771 | Harnessimp: rngseed 9023 | 1 (prompt) / 1 (prompt) |  | same |
| 772 | Harnessimp: load obj 8901 | 1 (prompt) / 1 (prompt) |  | same |
| 773 | Harnessimp: look closet | 1 (prompt) / 1 (prompt) |  | same |
| 774 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 775 | Harnessimp: load obj 8903 | 1 (prompt) / 1 (prompt) |  | same |
| 776 | Harnessimp: look powder | 1 (prompt) / 1 (prompt) |  | same |
| 777 | Harnessimp: drop powder | 1 (prompt) / 1 (prompt) |  | same |
| 778 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 779 | Harnessimp: load obj 8904 | 1 (prompt) / 1 (prompt) |  | same |
| 780 | Harnessimp: look kernel | 1 (prompt) / 1 (prompt) |  | same |
| 781 | Harnessimp: drop kernel | 1 (prompt) / 1 (prompt) |  | same |
| 782 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 783 | Harnessimp: load obj 8905 | 1 (prompt) / 1 (prompt) |  | same |
| 784 | Harnessimp: look paper | 1 (prompt) / 1 (prompt) |  | same |
| 785 | Harnessimp: drop paper | 1 (prompt) / 1 (prompt) |  | same |
| 786 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 787 | Harnessimp: load obj 8910 | 1 (prompt) / 1 (prompt) |  | same |
| 788 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 789 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 790 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 791 | Harnessimp: load obj 8911 | 1 (prompt) / 1 (prompt) |  | same |
| 792 | Harnessimp: look robe | 1 (prompt) / 1 (prompt) |  | same |
| 793 | Harnessimp: drop robe | 1 (prompt) / 1 (prompt) |  | same |
| 794 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 795 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 24 / 24 | same |
| 796 | Harnessimp: rngseed 9025 | 1 (prompt) / 1 (prompt) |  | same |
| 797 | Harnessimp: load obj 1302 | 1 (prompt) / 1 (prompt) |  | same |
| 798 | Harnessimp: look locker | 1 (prompt) / 1 (prompt) |  | same |
| 799 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 800 | Harnessimp: load obj 1304 | 1 (prompt) / 1 (prompt) |  | same |
| 801 | Harnessimp: look pizza | 1 (prompt) / 1 (prompt) |  | same |
| 802 | Harnessimp: drop pizza | 1 (prompt) / 1 (prompt) |  | same |
| 803 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 804 | Harnessimp: load obj 1306 | 1 (prompt) / 1 (prompt) |  | same |
| 805 | Harnessimp: look sandwich | 1 (prompt) / 1 (prompt) |  | same |
| 806 | Harnessimp: drop sandwich | 1 (prompt) / 1 (prompt) |  | same |
| 807 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 808 | Harnessimp: load obj 1307 | 1 (prompt) / 1 (prompt) |  | same |
| 809 | Harnessimp: look broom | 1 (prompt) / 1 (prompt) |  | same |
| 810 | Harnessimp: drop broom | 1 (prompt) / 1 (prompt) |  | same |
| 811 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 812 | Harnessimp: load obj 1369 | 1 (prompt) / 1 (prompt) |  | same |
| 813 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 814 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 815 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 816 | Harnessimp: load obj 1401 | 1 (prompt) / 1 (prompt) |  | same |
| 817 | Harnessimp: look green | 1 (prompt) / 1 (prompt) |  | same |
| 818 | Harnessimp: drop green | 1 (prompt) / 1 (prompt) |  | same |
| 819 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 820 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 48 / 48 | same |
| 821 | Harnessimp: rngseed 9026 | 1 (prompt) / 1 (prompt) |  | same |
| 822 | Harnessimp: load obj 2117 | 1 (prompt) / 1 (prompt) |  | same |
| 823 | Harnessimp: look pants | 1 (prompt) / 1 (prompt) |  | same |
| 824 | Harnessimp: drop pants | 1 (prompt) / 1 (prompt) |  | same |
| 825 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 826 | Harnessimp: load obj 2119 | 1 (prompt) / 1 (prompt) |  | same |
| 827 | Harnessimp: look bottle | 1 (prompt) / 1 (prompt) |  | same |
| 828 | Harnessimp: drop bottle | 1 (prompt) / 1 (prompt) |  | same |
| 829 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 830 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 831 | Harnessimp: rngseed 9028 | 1 (prompt) / 1 (prompt) |  | same |
| 832 | Harnessimp: load obj 2300 | 1 (prompt) / 1 (prompt) |  | same |
| 833 | Harnessimp: look gloves | 1 (prompt) / 1 (prompt) |  | same |
| 834 | Harnessimp: drop gloves | 1 (prompt) / 1 (prompt) |  | same |
| 835 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 836 | Harnessimp: load obj 2305 | 1 (prompt) / 1 (prompt) |  | same |
| 837 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 838 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 839 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 840 | Harnessimp: load obj 2307 | 1 (prompt) / 1 (prompt) |  | same |
| 841 | Harnessimp: look spiked | 1 (prompt) / 1 (prompt) |  | same |
| 842 | Harnessimp: drop spiked | 1 (prompt) / 1 (prompt) |  | same |
| 843 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 844 | Harnessimp: load obj 2308 | 1 (prompt) / 1 (prompt) |  | same |
| 845 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 846 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 847 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 848 | Harnessimp: load obj 2309 | 1 (prompt) / 1 (prompt) |  | same |
| 849 | Harnessimp: look nightbringer | 1 (prompt) / 1 (prompt) |  | same |
| 850 | Harnessimp: drop nightbringer | 1 (prompt) / 1 (prompt) |  | same |
| 851 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 852 | Harnessimp: load obj 2313 | 1 (prompt) / 1 (prompt) |  | same |
| 853 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 854 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 855 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 856 | Harnessimp: load obj 2314 | 1 (prompt) / 1 (prompt) |  | same |
| 857 | Harnessimp: look dawnbringer | 1 (prompt) / 1 (prompt) |  | same |
| 858 | Harnessimp: drop dawnbringer | 1 (prompt) / 1 (prompt) |  | same |
| 859 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 860 | Harnessimp: load obj 2315 | 1 (prompt) / 1 (prompt) |  | same |
| 861 | Harnessimp: look spectacles | 1 (prompt) / 1 (prompt) |  | same |
| 862 | Harnessimp: drop spectacles | 1 (prompt) / 1 (prompt) |  | same |
| 863 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 864 | Harnessimp: load obj 2316 | 1 (prompt) / 1 (prompt) |  | same |
| 865 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 866 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 867 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 868 | Harnessimp: load obj 2317 | 1 (prompt) / 1 (prompt) |  | same |
| 869 | Harnessimp: look globe | 1 (prompt) / 1 (prompt) |  | same |
| 870 | Harnessimp: drop globe | 1 (prompt) / 1 (prompt) |  | same |
| 871 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 872 | Harnessimp: load obj 2318 | 1 (prompt) / 1 (prompt) |  | same |
| 873 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 874 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 875 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 876 | Harnessimp: load obj 2319 | 1 (prompt) / 1 (prompt) |  | same |
| 877 | Harnessimp: look girdle | 1 (prompt) / 1 (prompt) |  | same |
| 878 | Harnessimp: drop girdle | 1 (prompt) / 1 (prompt) |  | same |
| 879 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 880 | Harnessimp: load obj 2322 | 1 (prompt) / 1 (prompt) |  | same |
| 881 | Harnessimp: look manual | 1 (prompt) / 1 (prompt) |  | same |
| 882 | Harnessimp: drop manual | 1 (prompt) / 1 (prompt) |  | same |
| 883 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 884 | Harnessimp: load obj 2327 | 1 (prompt) / 1 (prompt) |  | same |
| 885 | Harnessimp: look boots | 1 (prompt) / 1 (prompt) |  | same |
| 886 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 887 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 888 | Harnessimp: load obj 2328 | 1 (prompt) / 1 (prompt) |  | same |
| 889 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 890 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 891 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 892 | Harnessimp: load obj 2329 | 1 (prompt) / 1 (prompt) |  | same |
| 893 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 894 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 895 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 896 | Harnessimp: load obj 2331 | 1 (prompt) / 1 (prompt) |  | same |
| 897 | Harnessimp: look horn | 1 (prompt) / 1 (prompt) |  | same |
| 898 | Harnessimp: drop horn | 1 (prompt) / 1 (prompt) |  | same |
| 899 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 900 | Harnessimp: load obj 2333 | 1 (prompt) / 1 (prompt) |  | same |
| 901 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 902 | Harnessimp: drop stone | 1 (prompt) / 1 (prompt) |  | same |
| 903 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 904 | Harnessimp: load obj 2335 | 1 (prompt) / 1 (prompt) |  | same |
| 905 | Harnessimp: look pack | 1 (prompt) / 1 (prompt) |  | same |
| 906 | Harnessimp: drop pack | 1 (prompt) / 1 (prompt) |  | same |
| 907 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 908 | Harnessimp: load obj 2338 | 1 (prompt) / 1 (prompt) |  | same |
| 909 | Harnessimp: look pants | 1 (prompt) / 1 (prompt) |  | same |
| 910 | Harnessimp: drop pants | 1 (prompt) / 1 (prompt) |  | same |
| 911 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 912 | Harnessimp: load obj 2339 | 1 (prompt) / 1 (prompt) |  | same |
| 913 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 914 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 915 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 916 | Harnessimp: load obj 2340 | 1 (prompt) / 1 (prompt) |  | same |
| 917 | Harnessimp: look globe | 1 (prompt) / 1 (prompt) |  | same |
| 918 | Harnessimp: drop globe | 1 (prompt) / 1 (prompt) |  | same |
| 919 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 920 | Harnessimp: load obj 2345 | 1 (prompt) / 1 (prompt) |  | same |
| 921 | Harnessimp: look axe | 1 (prompt) / 1 (prompt) |  | same |
| 922 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 923 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 924 | Harnessimp: load obj 2346 | 1 (prompt) / 1 (prompt) |  | same |
| 925 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 926 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 927 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 928 | Harnessimp: load obj 2347 | 1 (prompt) / 1 (prompt) |  | same |
| 929 | Harnessimp: look helm | 1 (prompt) / 1 (prompt) |  | same |
| 930 | Harnessimp: drop helm | 1 (prompt) / 1 (prompt) |  | same |
| 931 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 932 | Harnessimp: load obj 2348 | 1 (prompt) / 1 (prompt) |  | same |
| 933 | Harnessimp: look blade | 1 (prompt) / 1 (prompt) |  | same |
| 934 | Harnessimp: drop blade | 1 (prompt) / 1 (prompt) |  | same |
| 935 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 936 | Harnessimp: load obj 2359 | 1 (prompt) / 1 (prompt) |  | same |
| 937 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 938 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 939 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 940 | Harnessimp: load obj 2362 | 1 (prompt) / 1 (prompt) |  | same |
| 941 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 942 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 943 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 944 | Harnessimp: load obj 2380 | 1 (prompt) / 1 (prompt) |  | same |
| 945 | Harnessimp: look star | 1 (prompt) / 1 (prompt) |  | same |
| 946 | Harnessimp: drop star | 1 (prompt) / 1 (prompt) |  | same |
| 947 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 948 | Harnessimp: load obj 2381 | 1 (prompt) / 1 (prompt) |  | same |
| 949 | Harnessimp: look spiked | 1 (prompt) / 1 (prompt) |  | same |
| 950 | Harnessimp: drop spiked | 1 (prompt) / 1 (prompt) |  | same |
| 951 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 952 | Harnessimp: load obj 2382 | 1 (prompt) / 1 (prompt) |  | same |
| 953 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 954 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 955 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 956 | Harnessimp: load obj 2390 | 1 (prompt) / 1 (prompt) |  | same |
| 957 | Harnessimp: look gauntlets | 1 (prompt) / 1 (prompt) |  | same |
| 958 | Harnessimp: drop gauntlets | 1 (prompt) / 1 (prompt) |  | same |
| 959 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 960 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 225 / 225 | same |
| 961 | Harnessimp: rngseed 9029 | 1 (prompt) / 1 (prompt) |  | same |
| 962 | Harnessimp: load obj 8302 | 1 (prompt) / 1 (prompt) |  | same |
| 963 | Harnessimp: look horns | 1 (prompt) / 1 (prompt) |  | same |
| 964 | Harnessimp: drop horned | 1 (prompt) / 1 (prompt) |  | same |
| 965 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 966 | Harnessimp: load obj 8307 | 1 (prompt) / 1 (prompt) |  | same |
| 967 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 968 | Harnessimp: drop green | 1 (prompt) / 1 (prompt) |  | same |
| 969 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 970 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 971 | Harnessimp: rngseed 9030 | 1 (prompt) / 1 (prompt) |  | same |
| 972 | Harnessimp: load obj 8000 | 1 (prompt) / 1 (prompt) |  | same |
| 973 | Harnessimp: look spit | 1 (prompt) / 1 (prompt) |  | same |
| 974 | Harnessimp: drop spitgun | 1 (prompt) / 1 (prompt) |  | same |
| 975 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 976 | Harnessimp: load obj 8001 | 1 (prompt) / 1 (prompt) |  | same |
| 977 | Harnessimp: look knee | 1 (prompt) / 1 (prompt) |  | same |
| 978 | Harnessimp: drop knee | 1 (prompt) / 1 (prompt) |  | same |
| 979 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 980 | Harnessimp: load obj 8002 | 1 (prompt) / 1 (prompt) |  | same |
| 981 | Harnessimp: look stooky | 1 (prompt) / 1 (prompt) |  | same |
| 982 | Harnessimp: drop stooky | 1 (prompt) / 1 (prompt) |  | same |
| 983 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 984 | Harnessimp: load obj 8003 | 1 (prompt) / 1 (prompt) |  | same |
| 985 | Harnessimp: look lawgiver | 1 (prompt) / 1 (prompt) |  | same |
| 986 | Harnessimp: drop lawgiver | 1 (prompt) / 1 (prompt) |  | same |
| 987 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 988 | Harnessimp: load obj 8004 | 1 (prompt) / 1 (prompt) |  | same |
| 989 | Harnessimp: look safe | 1 (prompt) / 1 (prompt) |  | same |
| 990 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 991 | Harnessimp: load obj 8005 | 1 (prompt) / 1 (prompt) |  | same |
| 992 | Harnessimp: look code | 1 (prompt) / 1 (prompt) |  | same |
| 993 | Harnessimp: drop code | 1 (prompt) / 1 (prompt) |  | same |
| 994 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 995 | Harnessimp: load obj 8006 | 1 (prompt) / 1 (prompt) |  | same |
| 996 | Harnessimp: look bashball | 1 (prompt) / 1 (prompt) |  | same |
| 997 | Harnessimp: drop bashball | 1 (prompt) / 1 (prompt) |  | same |
| 998 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 999 | Harnessimp: load obj 8007 | 1 (prompt) / 1 (prompt) |  | same |
| 1000 | Harnessimp: look vibroblade | 1 (prompt) / 1 (prompt) |  | same |
| 1001 | Harnessimp: drop vibroblade | 1 (prompt) / 1 (prompt) |  | same |
| 1002 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1003 | Harnessimp: load obj 8008 | 1 (prompt) / 1 (prompt) |  | same |
| 1004 | Harnessimp: look vacuum | 1 (prompt) / 1 (prompt) |  | same |
| 1005 | Harnessimp: drop vacuum | 1 (prompt) / 1 (prompt) |  | same |
| 1006 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1007 | Harnessimp: load obj 8009 | 1 (prompt) / 1 (prompt) |  | same |
| 1008 | Harnessimp: look knife | 1 (prompt) / 1 (prompt) |  | same |
| 1009 | Harnessimp: drop knife | 1 (prompt) / 1 (prompt) |  | same |
| 1010 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1011 | Harnessimp: load obj 8010 | 1 (prompt) / 1 (prompt) |  | same |
| 1012 | Harnessimp: look noodle | 1 (prompt) / 1 (prompt) |  | same |
| 1013 | Harnessimp: drop wet | 1 (prompt) / 1 (prompt) |  | same |
| 1014 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1015 | Harnessimp: load obj 8011 | 1 (prompt) / 1 (prompt) |  | same |
| 1016 | Harnessimp: look judge | 1 (prompt) / 1 (prompt) |  | same |
| 1017 | Harnessimp: drop judge | 1 (prompt) / 1 (prompt) |  | same |
| 1018 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1019 | Harnessimp: load obj 8012 | 1 (prompt) / 1 (prompt) |  | same |
| 1020 | Harnessimp: look vault | 1 (prompt) / 1 (prompt) |  | same |
| 1021 | Harnessimp: drop vault | 1 (prompt) / 1 (prompt) |  | same |
| 1022 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1023 | Harnessimp: load obj 8013 | 1 (prompt) / 1 (prompt) |  | same |
| 1024 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 1025 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 1026 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1027 | Harnessimp: load obj 8014 | 1 (prompt) / 1 (prompt) |  | same |
| 1028 | Harnessimp: look judge | 1 (prompt) / 1 (prompt) |  | same |
| 1029 | Harnessimp: drop judge | 1 (prompt) / 1 (prompt) |  | same |
| 1030 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1031 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 99 / 99 | same |
| 1032 | Harnessimp: rngseed 9031 | 1 (prompt) / 1 (prompt) |  | same |
| 1033 | Harnessimp: load obj 3500 | 1 (prompt) / 1 (prompt) |  | same |
| 1034 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1035 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1036 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1037 | Harnessimp: load obj 3501 | 1 (prompt) / 1 (prompt) |  | same |
| 1038 | Harnessimp: look spear | 1 (prompt) / 1 (prompt) |  | same |
| 1039 | Harnessimp: drop spear | 1 (prompt) / 1 (prompt) |  | same |
| 1040 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1041 | Harnessimp: load obj 3504 | 1 (prompt) / 1 (prompt) |  | same |
| 1042 | Harnessimp: look bracer | 1 (prompt) / 1 (prompt) |  | same |
| 1043 | Harnessimp: drop bracer | 1 (prompt) / 1 (prompt) |  | same |
| 1044 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1045 | Harnessimp: load obj 3505 | 1 (prompt) / 1 (prompt) |  | same |
| 1046 | Harnessimp: look knife | 1 (prompt) / 1 (prompt) |  | same |
| 1047 | Harnessimp: drop knife | 1 (prompt) / 1 (prompt) |  | same |
| 1048 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1049 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 1050 | Harnessimp: rngseed 9032 | 1 (prompt) / 1 (prompt) |  | same |
| 1051 | Harnessimp: load obj 5306 | 1 (prompt) / 1 (prompt) |  | same |
| 1052 | Harnessimp: look fountain | 1 (prompt) / 1 (prompt) |  | same |
| 1053 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1054 | Harnessimp: load obj 5307 | 1 (prompt) / 1 (prompt) |  | same |
| 1055 | Harnessimp: look desk | 1 (prompt) / 1 (prompt) |  | same |
| 1056 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1057 | Harnessimp: load obj 5308 | 1 (prompt) / 1 (prompt) |  | same |
| 1058 | Harnessimp: look cabinet | 1 (prompt) / 1 (prompt) |  | same |
| 1059 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1060 | Harnessimp: load obj 5317 | 1 (prompt) / 1 (prompt) |  | same |
| 1061 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1062 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1063 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1064 | Harnessimp: load obj 5318 | 1 (prompt) / 1 (prompt) |  | same |
| 1065 | Harnessimp: look mace | 1 (prompt) / 1 (prompt) |  | same |
| 1066 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 1067 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1068 | Harnessimp: load obj 5319 | 1 (prompt) / 1 (prompt) |  | same |
| 1069 | Harnessimp: look chest | 1 (prompt) / 1 (prompt) |  | same |
| 1070 | Harnessimp: drop chest | 1 (prompt) / 1 (prompt) |  | same |
| 1071 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1072 | Harnessimp: load obj 5320 | 1 (prompt) / 1 (prompt) |  | same |
| 1073 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 1074 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 1075 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1076 | Harnessimp: load obj 5321 | 1 (prompt) / 1 (prompt) |  | same |
| 1077 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1078 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1079 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1080 | Harnessimp: load obj 5322 | 1 (prompt) / 1 (prompt) |  | same |
| 1081 | Harnessimp: look helm | 1 (prompt) / 1 (prompt) |  | same |
| 1082 | Harnessimp: drop helm | 1 (prompt) / 1 (prompt) |  | same |
| 1083 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1084 | Harnessimp: load obj 5323 | 1 (prompt) / 1 (prompt) |  | same |
| 1085 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1086 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 1087 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1088 | Harnessimp: load obj 5324 | 1 (prompt) / 1 (prompt) |  | same |
| 1089 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1090 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 1091 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1092 | Harnessimp: load obj 5325 | 1 (prompt) / 1 (prompt) |  | same |
| 1093 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1094 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 1095 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1096 | Harnessimp: load obj 5326 | 1 (prompt) / 1 (prompt) |  | same |
| 1097 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1098 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 1099 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1100 | Harnessimp: load obj 5327 | 1 (prompt) / 1 (prompt) |  | same |
| 1101 | Harnessimp: look cape | 1 (prompt) / 1 (prompt) |  | same |
| 1102 | Harnessimp: drop cape | 1 (prompt) / 1 (prompt) |  | same |
| 1103 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1104 | Harnessimp: load obj 5328 | 1 (prompt) / 1 (prompt) |  | same |
| 1105 | Harnessimp: look belt | 1 (prompt) / 1 (prompt) |  | same |
| 1106 | Harnessimp: drop belt | 1 (prompt) / 1 (prompt) |  | same |
| 1107 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1108 | Harnessimp: load obj 5329 | 1 (prompt) / 1 (prompt) |  | same |
| 1109 | Harnessimp: look metal | 1 (prompt) / 1 (prompt) |  | same |
| 1110 | Harnessimp: drop metal | 1 (prompt) / 1 (prompt) |  | same |
| 1111 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1112 | Harnessimp: load obj 5331 | 1 (prompt) / 1 (prompt) |  | same |
| 1113 | Harnessimp: look banner | 1 (prompt) / 1 (prompt) |  | same |
| 1114 | Harnessimp: drop imperial | 1 (prompt) / 1 (prompt) |  | same |
| 1115 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1116 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 102 / 102 | same |
| 1117 | Harnessimp: rngseed 9034 | 1 (prompt) / 1 (prompt) |  | same |
| 1118 | Harnessimp: load obj 4000 | 1 (prompt) / 1 (prompt) |  | same |
| 1119 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 1120 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 1121 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1122 | Harnessimp: load obj 4001 | 1 (prompt) / 1 (prompt) |  | same |
| 1123 | Harnessimp: look corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1124 | Harnessimp: drop corpse | 1 (prompt) / 1 (prompt) |  | same |
| 1125 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1126 | Harnessimp: load obj 4003 | 1 (prompt) / 1 (prompt) |  | same |
| 1127 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1128 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1129 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1130 | Harnessimp: load obj 4005 | 1 (prompt) / 1 (prompt) |  | same |
| 1131 | Harnessimp: look club | 1 (prompt) / 1 (prompt) |  | same |
| 1132 | Harnessimp: drop club | 1 (prompt) / 1 (prompt) |  | same |
| 1133 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1134 | Harnessimp: load obj 4006 | 1 (prompt) / 1 (prompt) |  | same |
| 1135 | Harnessimp: look furs | 1 (prompt) / 1 (prompt) |  | same |
| 1136 | Harnessimp: drop furs | 1 (prompt) / 1 (prompt) |  | same |
| 1137 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1138 | Harnessimp: load obj 4050 | 1 (prompt) / 1 (prompt) |  | same |
| 1139 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 1140 | Harnessimp: drop potion | 1 (prompt) / 1 (prompt) |  | same |
| 1141 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1142 | Harnessimp: load obj 4052 | 1 (prompt) / 1 (prompt) |  | same |
| 1143 | Harnessimp: look mushroom | 1 (prompt) / 1 (prompt) |  | same |
| 1144 | Harnessimp: drop mushroom | 1 (prompt) / 1 (prompt) |  | same |
| 1145 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1146 | Harnessimp: load obj 4053 | 1 (prompt) / 1 (prompt) |  | same |
| 1147 | Harnessimp: look dirk | 1 (prompt) / 1 (prompt) |  | same |
| 1148 | Harnessimp: drop dirk | 1 (prompt) / 1 (prompt) |  | same |
| 1149 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1150 | Harnessimp: load obj 4054 | 1 (prompt) / 1 (prompt) |  | same |
| 1151 | Harnessimp: look axe | 1 (prompt) / 1 (prompt) |  | same |
| 1152 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 1153 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1154 | Harnessimp: load obj 4055 | 1 (prompt) / 1 (prompt) |  | same |
| 1155 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1156 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1157 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1158 | Harnessimp: load obj 4056 | 1 (prompt) / 1 (prompt) |  | same |
| 1159 | Harnessimp: look flail | 1 (prompt) / 1 (prompt) |  | same |
| 1160 | Harnessimp: drop flail | 1 (prompt) / 1 (prompt) |  | same |
| 1161 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1162 | Harnessimp: load obj 4057 | 1 (prompt) / 1 (prompt) |  | same |
| 1163 | Harnessimp: look mace | 1 (prompt) / 1 (prompt) |  | same |
| 1164 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 1165 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1166 | Harnessimp: load obj 4058 | 1 (prompt) / 1 (prompt) |  | same |
| 1167 | Harnessimp: look falchion | 1 (prompt) / 1 (prompt) |  | same |
| 1168 | Harnessimp: drop falchion | 1 (prompt) / 1 (prompt) |  | same |
| 1169 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1170 | Harnessimp: load obj 4059 | 1 (prompt) / 1 (prompt) |  | same |
| 1171 | Harnessimp: look voulge | 1 (prompt) / 1 (prompt) |  | same |
| 1172 | Harnessimp: drop voulge | 1 (prompt) / 1 (prompt) |  | same |
| 1173 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1174 | Harnessimp: load obj 4100 | 1 (prompt) / 1 (prompt) |  | same |
| 1175 | Harnessimp: look blade | 1 (prompt) / 1 (prompt) |  | same |
| 1176 | Harnessimp: drop blade | 1 (prompt) / 1 (prompt) |  | same |
| 1177 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1178 | Harnessimp: load obj 4102 | 1 (prompt) / 1 (prompt) |  | same |
| 1179 | Harnessimp: look scroll | 1 (prompt) / 1 (prompt) |  | same |
| 1180 | Harnessimp: drop scroll | 1 (prompt) / 1 (prompt) |  | same |
| 1181 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1182 | Harnessimp: load obj 4103 | 1 (prompt) / 1 (prompt) |  | same |
| 1183 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1184 | Harnessimp: drop slime | 1 (prompt) / 1 (prompt) |  | same |
| 1185 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1186 | Harnessimp: load obj 4104 | 1 (prompt) / 1 (prompt) |  | same |
| 1187 | Harnessimp: look slime | 1 (prompt) / 1 (prompt) |  | same |
| 1188 | Harnessimp: drop slime | 1 (prompt) / 1 (prompt) |  | same |
| 1189 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1190 | Harnessimp: load obj 4105 | 1 (prompt) / 1 (prompt) |  | same |
| 1191 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 1192 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 1193 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1194 | Harnessimp: load obj 4150 | 1 (prompt) / 1 (prompt) |  | same |
| 1195 | Harnessimp: look potion | 1 (prompt) / 1 (prompt) |  | same |
| 1196 | Harnessimp: drop black | 1 (prompt) / 1 (prompt) |  | same |
| 1197 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1198 | Harnessimp: load obj 4151 | 1 (prompt) / 1 (prompt) |  | same |
| 1199 | Harnessimp: look runes | 1 (prompt) / 1 (prompt) |  | same |
| 1200 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 1201 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 1202 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1203 | Harnessimp: load obj 4152 | 1 (prompt) / 1 (prompt) |  | same |
| 1204 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1205 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1206 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1207 | Harnessimp: load obj 4153 | 1 (prompt) / 1 (prompt) |  | same |
| 1208 | Harnessimp: look star | 1 (prompt) / 1 (prompt) |  | same |
| 1209 | Harnessimp: drop star | 1 (prompt) / 1 (prompt) |  | same |
| 1210 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1211 | Harnessimp: load obj 4154 | 1 (prompt) / 1 (prompt) |  | same |
| 1212 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 1213 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 1214 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1215 | Harnessimp: load obj 4155 | 1 (prompt) / 1 (prompt) |  | same |
| 1216 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 1217 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 1218 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1219 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 188 / 188 | same |
| 1220 | Harnessimp: rngseed 9035 | 1 (prompt) / 1 (prompt) |  | same |
| 1221 | Harnessimp: load obj 9579 | 1 (prompt) / 1 (prompt) |  | same |
| 1222 | Harnessimp: look wand | 1 (prompt) / 1 (prompt) |  | same |
| 1223 | Harnessimp: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 1224 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1225 | Harnessimp: load obj 9580 | 1 (prompt) / 1 (prompt) |  | same |
| 1226 | Harnessimp: look wand | 1 (prompt) / 1 (prompt) |  | same |
| 1227 | Harnessimp: drop wand | 1 (prompt) / 1 (prompt) |  | same |
| 1228 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1229 | Harnessimp: load obj 9585 | 1 (prompt) / 1 (prompt) |  | same |
| 1230 | Harnessimp: look fountain | 1 (prompt) / 1 (prompt) |  | same |
| 1231 | Harnessimp: drop fountain | 1 (prompt) / 1 (prompt) |  | same |
| 1232 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1233 | Harnessimp: load obj 9602 | 1 (prompt) / 1 (prompt) |  | same |
| 1234 | Harnessimp: look pearl | 1 (prompt) / 1 (prompt) |  | same |
| 1235 | Harnessimp: drop pearl | 1 (prompt) / 1 (prompt) |  | same |
| 1236 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1237 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1238 | Harnessimp: rngseed 9036 | 1 (prompt) / 1 (prompt) |  | same |
| 1239 | Harnessimp: load obj 9000 | 1 (prompt) / 1 (prompt) |  | same |
| 1240 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1241 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1242 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1243 | Harnessimp: load obj 9001 | 1 (prompt) / 1 (prompt) |  | same |
| 1244 | Harnessimp: look moonstone | 1 (prompt) / 1 (prompt) |  | same |
| 1245 | Harnessimp: drop moonstone | 1 (prompt) / 1 (prompt) |  | same |
| 1246 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1248 | Harnessimp: rngseed 9038 | 1 (prompt) / 1 (prompt) |  | same |
| 1249 | Harnessimp: load obj 928 | 1 (prompt) / 1 (prompt) |  | same |
| 1250 | Harnessimp: look map | 1 (prompt) / 1 (prompt) |  | same |
| 1251 | Harnessimp: drop map | 1 (prompt) / 1 (prompt) |  | same |
| 1252 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 0 / 0 | same |
| 1254 | Harnessimp: rngseed 9039 | 1 (prompt) / 1 (prompt) |  | same |
| 1255 | Harnessimp: load obj 8700 | 1 (prompt) / 1 (prompt) |  | same |
| 1256 | Harnessimp: look egyptian | 1 (prompt) / 1 (prompt) |  | same |
| 1257 | Harnessimp: drop egyptian | 1 (prompt) / 1 (prompt) |  | same |
| 1258 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1259 | Harnessimp: load obj 8701 | 1 (prompt) / 1 (prompt) |  | same |
| 1260 | Harnessimp: look sand | 1 (prompt) / 1 (prompt) |  | same |
| 1261 | Harnessimp: drop sand | 1 (prompt) / 1 (prompt) |  | same |
| 1262 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1263 | Harnessimp: load obj 8702 | 1 (prompt) / 1 (prompt) |  | same |
| 1264 | Harnessimp: look obsidian | 1 (prompt) / 1 (prompt) |  | same |
| 1265 | Harnessimp: drop obsidian | 1 (prompt) / 1 (prompt) |  | same |
| 1266 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1267 | Harnessimp: load obj 8703 | 1 (prompt) / 1 (prompt) |  | same |
| 1268 | Harnessimp: look cloth | 1 (prompt) / 1 (prompt) |  | same |
| 1269 | Harnessimp: drop cloth | 1 (prompt) / 1 (prompt) |  | same |
| 1270 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1271 | Harnessimp: load obj 8704 | 1 (prompt) / 1 (prompt) |  | same |
| 1272 | Harnessimp: look cloth | 1 (prompt) / 1 (prompt) |  | same |
| 1273 | Harnessimp: drop cloth | 1 (prompt) / 1 (prompt) |  | same |
| 1274 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1275 | Harnessimp: load obj 8705 | 1 (prompt) / 1 (prompt) |  | same |
| 1276 | Harnessimp: look bottle | 1 (prompt) / 1 (prompt) |  | same |
| 1277 | Harnessimp: drop bottle | 1 (prompt) / 1 (prompt) |  | same |
| 1278 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1279 | Harnessimp: load obj 8706 | 1 (prompt) / 1 (prompt) |  | same |
| 1280 | Harnessimp: look jar | 1 (prompt) / 1 (prompt) |  | same |
| 1281 | Harnessimp: drop jar | 1 (prompt) / 1 (prompt) |  | same |
| 1282 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1283 | Harnessimp: load obj 8707 | 1 (prompt) / 1 (prompt) |  | same |
| 1284 | Harnessimp: look ball | 1 (prompt) / 1 (prompt) |  | same |
| 1285 | Harnessimp: drop ball | 1 (prompt) / 1 (prompt) |  | same |
| 1286 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1287 | Harnessimp: load obj 8708 | 1 (prompt) / 1 (prompt) |  | same |
| 1288 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 1289 | Harnessimp: drop stone | 1 (prompt) / 1 (prompt) |  | same |
| 1290 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1291 | Harnessimp: load obj 8709 | 1 (prompt) / 1 (prompt) |  | same |
| 1292 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 1293 | Harnessimp: drop stone | 1 (prompt) / 1 (prompt) |  | same |
| 1294 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1295 | Harnessimp: load obj 8710 | 1 (prompt) / 1 (prompt) |  | same |
| 1296 | Harnessimp: look stone | 1 (prompt) / 1 (prompt) |  | same |
| 1297 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1298 | Harnessimp: load obj 8711 | 1 (prompt) / 1 (prompt) |  | same |
| 1299 | Harnessimp: look dust | 1 (prompt) / 1 (prompt) |  | same |
| 1300 | Harnessimp: drop dust | 1 (prompt) / 1 (prompt) |  | same |
| 1301 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1302 | Harnessimp: load obj 8712 | 1 (prompt) / 1 (prompt) |  | same |
| 1303 | Harnessimp: look scarab | 1 (prompt) / 1 (prompt) |  | same |
| 1304 | Harnessimp: drop scarab | 1 (prompt) / 1 (prompt) |  | same |
| 1305 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1306 | Harnessimp: load obj 8713 | 1 (prompt) / 1 (prompt) |  | same |
| 1307 | Harnessimp: look lamp | 1 (prompt) / 1 (prompt) |  | same |
| 1308 | Harnessimp: drop lamp | 1 (prompt) / 1 (prompt) |  | same |
| 1309 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1310 | Harnessimp: load obj 8714 | 1 (prompt) / 1 (prompt) |  | same |
| 1311 | Harnessimp: look ankh | 1 (prompt) / 1 (prompt) |  | same |
| 1312 | Harnessimp: drop ankh | 1 (prompt) / 1 (prompt) |  | same |
| 1313 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1314 | Harnessimp: load obj 8715 | 1 (prompt) / 1 (prompt) |  | same |
| 1315 | Harnessimp: look book | 1 (prompt) / 1 (prompt) |  | same |
| 1316 | Harnessimp: drop book | 1 (prompt) / 1 (prompt) |  | same |
| 1317 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1318 | Harnessimp: load obj 8716 | 1 (prompt) / 1 (prompt) |  | same |
| 1319 | Harnessimp: look lion | 1 (prompt) / 1 (prompt) |  | same |
| 1320 | Harnessimp: drop lion | 1 (prompt) / 1 (prompt) |  | same |
| 1321 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1322 | Harnessimp: load obj 8717 | 1 (prompt) / 1 (prompt) |  | same |
| 1323 | Harnessimp: look answer | 1 (prompt) / 1 (prompt) |  | same |
| 1324 | Harnessimp: drop answer | 1 (prompt) / 1 (prompt) |  | same |
| 1325 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1326 | Harnessimp: load obj 8718 | 1 (prompt) / 1 (prompt) |  | same |
| 1327 | Harnessimp: look treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1328 | Harnessimp: drop treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1329 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1330 | Harnessimp: load obj 8719 | 1 (prompt) / 1 (prompt) |  | same |
| 1331 | Harnessimp: look pile | 1 (prompt) / 1 (prompt) |  | same |
| 1332 | Harnessimp: drop pile | 1 (prompt) / 1 (prompt) |  | same |
| 1333 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1334 | Harnessimp: load obj 8720 | 1 (prompt) / 1 (prompt) |  | same |
| 1335 | Harnessimp: look curse | 1 (prompt) / 1 (prompt) |  | same |
| 1336 | Harnessimp: drop curse | 1 (prompt) / 1 (prompt) |  | same |
| 1337 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1338 | Harnessimp: load obj 8721 | 1 (prompt) / 1 (prompt) |  | same |
| 1339 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 1340 | Harnessimp: drop small | 1 (prompt) / 1 (prompt) |  | same |
| 1341 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1342 | Harnessimp: load obj 8722 | 1 (prompt) / 1 (prompt) |  | same |
| 1343 | Harnessimp: look golden | 1 (prompt) / 1 (prompt) |  | same |
| 1344 | Harnessimp: drop golden | 1 (prompt) / 1 (prompt) |  | same |
| 1345 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1346 | Harnessimp: load obj 8723 | 1 (prompt) / 1 (prompt) |  | same |
| 1347 | Harnessimp: look diamond | 1 (prompt) / 1 (prompt) |  | same |
| 1348 | Harnessimp: drop diamond | 1 (prompt) / 1 (prompt) |  | same |
| 1349 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1350 | Harnessimp: load obj 8724 | 1 (prompt) / 1 (prompt) |  | same |
| 1351 | Harnessimp: look sun | 1 (prompt) / 1 (prompt) |  | same |
| 1352 | Harnessimp: drop sun | 1 (prompt) / 1 (prompt) |  | same |
| 1353 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1354 | Harnessimp: load obj 8725 | 1 (prompt) / 1 (prompt) |  | same |
| 1355 | Harnessimp: look sandy | 1 (prompt) / 1 (prompt) |  | same |
| 1356 | Harnessimp: drop sandy | 1 (prompt) / 1 (prompt) |  | same |
| 1357 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1358 | Harnessimp: load obj 8726 | 1 (prompt) / 1 (prompt) |  | same |
| 1359 | Harnessimp: look golden | 1 (prompt) / 1 (prompt) |  | same |
| 1360 | Harnessimp: drop golden | 1 (prompt) / 1 (prompt) |  | same |
| 1361 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1362 | Harnessimp: load obj 8727 | 1 (prompt) / 1 (prompt) |  | same |
| 1363 | Harnessimp: look sphinxian | 1 (prompt) / 1 (prompt) |  | same |
| 1364 | Harnessimp: drop spinhxian | 1 (prompt) / 1 (prompt) |  | same |
| 1365 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1366 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 178 / 178 | same |
| 1367 | Harnessimp: rngseed 9041 | 1 (prompt) / 1 (prompt) |  | same |
| 1368 | Harnessimp: load obj 7200 | 1 (prompt) / 1 (prompt) |  | same |
| 1369 | Harnessimp: look devil | 1 (prompt) / 1 (prompt) |  | same |
| 1370 | Harnessimp: drop rod | 1 (prompt) / 1 (prompt) |  | same |
| 1371 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1372 | Harnessimp: load obj 7201 | 1 (prompt) / 1 (prompt) |  | same |
| 1373 | Harnessimp: look large | 1 (prompt) / 1 (prompt) |  | same |
| 1374 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 1375 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1376 | Harnessimp: load obj 7202 | 1 (prompt) / 1 (prompt) |  | same |
| 1377 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 1378 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 1379 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1380 | Harnessimp: load obj 7206 | 1 (prompt) / 1 (prompt) |  | same |
| 1381 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1382 | Harnessimp: look white | 1 (prompt) / 1 (prompt) |  | same |
| 1383 | Harnessimp: drop skull | 1 (prompt) / 1 (prompt) |  | same |
| 1384 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1385 | Harnessimp: load obj 7208 | 1 (prompt) / 1 (prompt) |  | same |
| 1386 | Harnessimp: look letters | 1 (prompt) / 1 (prompt) |  | same |
| 1387 | Harnessimp: look small | 1 (prompt) / 1 (prompt) |  | same |
| 1388 | Harnessimp: drop stick | 1 (prompt) / 1 (prompt) |  | same |
| 1389 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1390 | Harnessimp: load obj 7209 | 1 (prompt) / 1 (prompt) |  | same |
| 1391 | Harnessimp: look The | 1 (prompt) / 1 (prompt) |  | same |
| 1392 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 1393 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1394 | Harnessimp: load obj 7210 | 1 (prompt) / 1 (prompt) |  | same |
| 1395 | Harnessimp: look treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1396 | Harnessimp: drop treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1397 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1398 | Harnessimp: load obj 7216 | 1 (prompt) / 1 (prompt) |  | same |
| 1399 | Harnessimp: look claw | 1 (prompt) / 1 (prompt) |  | same |
| 1400 | Harnessimp: drop claw | 1 (prompt) / 1 (prompt) |  | same |
| 1401 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1402 | Harnessimp: load obj 7217 | 1 (prompt) / 1 (prompt) |  | same |
| 1403 | Harnessimp: look plate | 1 (prompt) / 1 (prompt) |  | same |
| 1404 | Harnessimp: drop plate | 1 (prompt) / 1 (prompt) |  | same |
| 1405 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1406 | Harnessimp: load obj 7218 | 1 (prompt) / 1 (prompt) |  | same |
| 1407 | Harnessimp: look leg | 1 (prompt) / 1 (prompt) |  | same |
| 1408 | Harnessimp: drop plates | 1 (prompt) / 1 (prompt) |  | same |
| 1409 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1410 | Harnessimp: load obj 7219 | 1 (prompt) / 1 (prompt) |  | same |
| 1411 | Harnessimp: look gloves | 1 (prompt) / 1 (prompt) |  | same |
| 1412 | Harnessimp: drop gloves | 1 (prompt) / 1 (prompt) |  | same |
| 1413 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1414 | Harnessimp: load obj 7220 | 1 (prompt) / 1 (prompt) |  | same |
| 1415 | Harnessimp: look helmet | 1 (prompt) / 1 (prompt) |  | same |
| 1416 | Harnessimp: drop helmet | 1 (prompt) / 1 (prompt) |  | same |
| 1417 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1418 | Harnessimp: load obj 7221 | 1 (prompt) / 1 (prompt) |  | same |
| 1419 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 1420 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 1421 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1422 | Harnessimp: load obj 7222 | 1 (prompt) / 1 (prompt) |  | same |
| 1423 | Harnessimp: look boots | 1 (prompt) / 1 (prompt) |  | same |
| 1424 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 1425 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1426 | Harnessimp: load obj 7223 | 1 (prompt) / 1 (prompt) |  | same |
| 1427 | Harnessimp: look plates | 1 (prompt) / 1 (prompt) |  | same |
| 1428 | Harnessimp: drop plates | 1 (prompt) / 1 (prompt) |  | same |
| 1429 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1430 | Harnessimp: load obj 7224 | 1 (prompt) / 1 (prompt) |  | same |
| 1431 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1432 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1433 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1434 | Harnessimp: load obj 7298 | 1 (prompt) / 1 (prompt) |  | same |
| 1435 | Harnessimp: look treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1436 | Harnessimp: drop treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1437 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1438 | Harnessimp: load obj 7299 | 1 (prompt) / 1 (prompt) |  | same |
| 1439 | Harnessimp: look short | 1 (prompt) / 1 (prompt) |  | same |
| 1440 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1441 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1442 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 137 / 137 | same |
| 1443 | Harnessimp: rngseed 9042 | 1 (prompt) / 1 (prompt) |  | same |
| 1444 | Harnessimp: load obj 7909 | 1 (prompt) / 1 (prompt) |  | same |
| 1445 | Harnessimp: look writing | 1 (prompt) / 1 (prompt) |  | same |
| 1446 | Harnessimp: look treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1447 | Harnessimp: drop treasure | 1 (prompt) / 1 (prompt) |  | same |
| 1448 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1449 | Harnessimp: load obj 7910 | 1 (prompt) / 1 (prompt) |  | same |
| 1450 | Harnessimp: look chest | 1 (prompt) / 1 (prompt) |  | same |
| 1451 | Harnessimp: drop chest | 1 (prompt) / 1 (prompt) |  | same |
| 1452 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1453 | Harnessimp: load obj 7911 | 1 (prompt) / 1 (prompt) |  | same |
| 1454 | Harnessimp: look key | 1 (prompt) / 1 (prompt) |  | same |
| 1455 | Harnessimp: drop key | 1 (prompt) / 1 (prompt) |  | same |
| 1456 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1457 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 28 / 28 | same |
| 1458 | Harnessimp: rngseed 9045 | 1 (prompt) / 1 (prompt) |  | same |
| 1459 | Harnessimp: load obj 3700 | 1 (prompt) / 1 (prompt) |  | same |
| 1460 | Harnessimp: look mace | 1 (prompt) / 1 (prompt) |  | same |
| 1461 | Harnessimp: drop mace | 1 (prompt) / 1 (prompt) |  | same |
| 1462 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1463 | Harnessimp: load obj 3701 | 1 (prompt) / 1 (prompt) |  | same |
| 1464 | Harnessimp: look dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1465 | Harnessimp: drop dagger | 1 (prompt) / 1 (prompt) |  | same |
| 1466 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1467 | Harnessimp: load obj 3702 | 1 (prompt) / 1 (prompt) |  | same |
| 1468 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1469 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1470 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1471 | Harnessimp: load obj 3703 | 1 (prompt) / 1 (prompt) |  | same |
| 1472 | Harnessimp: look vest | 1 (prompt) / 1 (prompt) |  | same |
| 1473 | Harnessimp: drop vest | 1 (prompt) / 1 (prompt) |  | same |
| 1474 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1475 | Harnessimp: load obj 3704 | 1 (prompt) / 1 (prompt) |  | same |
| 1476 | Harnessimp: look shield | 1 (prompt) / 1 (prompt) |  | same |
| 1477 | Harnessimp: drop shield | 1 (prompt) / 1 (prompt) |  | same |
| 1478 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1479 | Harnessimp: load obj 3705 | 1 (prompt) / 1 (prompt) |  | same |
| 1480 | Harnessimp: look cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1481 | Harnessimp: drop cloak | 1 (prompt) / 1 (prompt) |  | same |
| 1482 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1483 | Harnessimp: load obj 3706 | 1 (prompt) / 1 (prompt) |  | same |
| 1484 | Harnessimp: look helmet | 1 (prompt) / 1 (prompt) |  | same |
| 1485 | Harnessimp: drop helmet | 1 (prompt) / 1 (prompt) |  | same |
| 1486 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1487 | Harnessimp: load obj 3707 | 1 (prompt) / 1 (prompt) |  | same |
| 1488 | Harnessimp: look leggings | 1 (prompt) / 1 (prompt) |  | same |
| 1489 | Harnessimp: drop leggings | 1 (prompt) / 1 (prompt) |  | same |
| 1490 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1491 | Harnessimp: load obj 3708 | 1 (prompt) / 1 (prompt) |  | same |
| 1492 | Harnessimp: look boots | 1 (prompt) / 1 (prompt) |  | same |
| 1493 | Harnessimp: drop boots | 1 (prompt) / 1 (prompt) |  | same |
| 1494 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1495 | Harnessimp: load obj 3709 | 1 (prompt) / 1 (prompt) |  | same |
| 1496 | Harnessimp: look gloves | 1 (prompt) / 1 (prompt) |  | same |
| 1497 | Harnessimp: drop gloves | 1 (prompt) / 1 (prompt) |  | same |
| 1498 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1499 | Harnessimp: load obj 3710 | 1 (prompt) / 1 (prompt) |  | same |
| 1500 | Harnessimp: look sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 1501 | Harnessimp: drop sleeves | 1 (prompt) / 1 (prompt) |  | same |
| 1502 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1503 | Harnessimp: load obj 3711 | 1 (prompt) / 1 (prompt) |  | same |
| 1504 | Harnessimp: look cape | 1 (prompt) / 1 (prompt) |  | same |
| 1505 | Harnessimp: drop cape | 1 (prompt) / 1 (prompt) |  | same |
| 1506 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1507 | Harnessimp: load obj 3712 | 1 (prompt) / 1 (prompt) |  | same |
| 1508 | Harnessimp: look belt | 1 (prompt) / 1 (prompt) |  | same |
| 1509 | Harnessimp: drop belt | 1 (prompt) / 1 (prompt) |  | same |
| 1510 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1511 | Harnessimp: load obj 3713 | 1 (prompt) / 1 (prompt) |  | same |
| 1512 | Harnessimp: look bracer | 1 (prompt) / 1 (prompt) |  | same |
| 1513 | Harnessimp: drop bracer | 1 (prompt) / 1 (prompt) |  | same |
| 1514 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1515 | Harnessimp: load obj 3715 | 1 (prompt) / 1 (prompt) |  | same |
| 1516 | Harnessimp: look diploma | 1 (prompt) / 1 (prompt) |  | same |
| 1517 | Harnessimp: drop diploma | 1 (prompt) / 1 (prompt) |  | same |
| 1518 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1519 | Harnessimp: load obj 3716 | 1 (prompt) / 1 (prompt) |  | same |
| 1520 | Harnessimp: look banner | 1 (prompt) / 1 (prompt) |  | same |
| 1521 | Harnessimp: drop banner | 1 (prompt) / 1 (prompt) |  | same |
| 1522 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1523 | Harnessimp: load obj 3717 | 1 (prompt) / 1 (prompt) |  | same |
| 1524 | Harnessimp: look spear | 1 (prompt) / 1 (prompt) |  | same |
| 1525 | Harnessimp: drop spear | 1 (prompt) / 1 (prompt) |  | same |
| 1526 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1527 | Harnessimp: load obj 3718 | 1 (prompt) / 1 (prompt) |  | same |
| 1528 | Harnessimp: look staff | 1 (prompt) / 1 (prompt) |  | same |
| 1529 | Harnessimp: drop staff | 1 (prompt) / 1 (prompt) |  | same |
| 1530 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1531 | Harnessimp: load obj 3719 | 1 (prompt) / 1 (prompt) |  | same |
| 1532 | Harnessimp: look axe | 1 (prompt) / 1 (prompt) |  | same |
| 1533 | Harnessimp: drop axe | 1 (prompt) / 1 (prompt) |  | same |
| 1534 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1535 | Harnessimp: load obj 3720 | 1 (prompt) / 1 (prompt) |  | same |
| 1536 | Harnessimp: look flail | 1 (prompt) / 1 (prompt) |  | same |
| 1537 | Harnessimp: drop flail | 1 (prompt) / 1 (prompt) |  | same |
| 1538 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1539 | Harnessimp: load obj 3721 | 1 (prompt) / 1 (prompt) |  | same |
| 1540 | Harnessimp: look whip | 1 (prompt) / 1 (prompt) |  | same |
| 1541 | Harnessimp: drop whip | 1 (prompt) / 1 (prompt) |  | same |
| 1542 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1543 | Harnessimp: load obj 3722 | 1 (prompt) / 1 (prompt) |  | same |
| 1544 | Harnessimp: look glaive | 1 (prompt) / 1 (prompt) |  | same |
| 1545 | Harnessimp: drop glaive | 1 (prompt) / 1 (prompt) |  | same |
| 1546 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1547 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 136 / 136 | same |
| 1548 | Harnessimp: rngseed 9048 | 1 (prompt) / 1 (prompt) |  | same |
| 1549 | Harnessimp: load obj 10404 | 1 (prompt) / 1 (prompt) |  | same |
| 1550 | Harnessimp: look sword | 1 (prompt) / 1 (prompt) |  | same |
| 1551 | Harnessimp: drop sword | 1 (prompt) / 1 (prompt) |  | same |
| 1552 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1553 | Harnessimp: load obj 10449 | 1 (prompt) / 1 (prompt) |  | same |
| 1554 | Harnessimp: look fire | 1 (prompt) / 1 (prompt) |  | same |
| 1555 | Harnessimp: drop fire | 1 (prompt) / 1 (prompt) |  | same |
| 1556 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1557 | Harnessimp: load obj 10450 | 1 (prompt) / 1 (prompt) |  | same |
| 1558 | Harnessimp: look hellstone | 1 (prompt) / 1 (prompt) |  | same |
| 1559 | Harnessimp: drop hellstone | 1 (prompt) / 1 (prompt) |  | same |
| 1560 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1561 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 27 / 27 | same |
| 1562 | Harnessimp: rngseed 9049 | 1 (prompt) / 1 (prompt) |  | same |
| 1563 | Harnessimp: load obj 2802 | 1 (prompt) / 1 (prompt) |  | same |
| 1564 | Harnessimp: look troll | 1 (prompt) / 1 (prompt) |  | same |
| 1565 | Harnessimp: drop trollskin | 1 (prompt) / 1 (prompt) |  | same |
| 1566 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1567 | Harnessimp: load obj 2803 | 1 (prompt) / 1 (prompt) |  | same |
| 1568 | Harnessimp: look ring | 1 (prompt) / 1 (prompt) |  | same |
| 1569 | Harnessimp: drop ring | 1 (prompt) / 1 (prompt) |  | same |
| 1570 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1571 | Harnessimp: load obj 2804 | 1 (prompt) / 1 (prompt) |  | same |
| 1572 | Harnessimp: look leather | 1 (prompt) / 1 (prompt) |  | same |
| 1573 | Harnessimp: drop leather | 1 (prompt) / 1 (prompt) |  | same |
| 1574 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1575 | Harnessimp: load obj 2805 | 1 (prompt) / 1 (prompt) |  | same |
| 1576 | Harnessimp: look bone | 1 (prompt) / 1 (prompt) |  | same |
| 1577 | Harnessimp: drop bone | 1 (prompt) / 1 (prompt) |  | same |
| 1578 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1579 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 29 / 29 | same |
| 1580 | Harnessimp: rngseed 9051 | 1 (prompt) / 1 (prompt) |  | same |
| 1581 | Harnessimp: load obj 1614 | 1 (prompt) / 1 (prompt) |  | same |
| 1582 | Harnessimp: look helm | 1 (prompt) / 1 (prompt) |  | same |
| 1583 | Harnessimp: drop helm | 1 (prompt) / 1 (prompt) |  | same |
| 1584 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1585 | Harnessimp: load obj 1692 | 1 (prompt) / 1 (prompt) |  | same |
| 1586 | Harnessimp: look strange | 1 (prompt) / 1 (prompt) |  | same |
| 1587 | Harnessimp: drop strange | 1 (prompt) / 1 (prompt) |  | same |
| 1588 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1589 | Harnessimp: load obj 1701 | 1 (prompt) / 1 (prompt) |  | same |
| 1590 | Harnessimp: look short | 1 (prompt) / 1 (prompt) |  | same |
| 1591 | Harnessimp: drop short | 1 (prompt) / 1 (prompt) |  | same |
| 1592 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 1593 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 25 / 25 | same |
| 1594 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 302.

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

### Step 10: `Harnessimp: rngseed 9001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: load obj 600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 12: `Harnessimp: look handaxe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a finely made axe.  Iron, with a nice wooden shaft, this axe can
withstand years of use.

<<20>>
```

</details>

### Step 13: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a hand axe.

<<20>>
```

</details>

### Step 14: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 15: `Harnessimp: load obj 601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 16: `Harnessimp: look meat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This meat cleaver is made of good steel.

<<20>>
```

</details>

### Step 17: `Harnessimp: drop meat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a meat cleaver.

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

### Step 19: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16, port 16.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 20: `Harnessimp: rngseed 9002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: load obj 1102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 22: `Harnessimp: look sign`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Welcome to the Shire.  As you enter the Shire from Haon-Dor you come under
the jurisdiction of the Thain, the peacekeeper of the Shire.  Consequently,
by entering these lands you agree to obey our laws.  If you break these laws,
you will be severely punished.  We do not like riff raff in our peaceful
town.

					The Thain
					Peacekeeper of the Shire


<<20>>
```

</details>

### Step 23: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 24: `Harnessimp: rngstat`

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

### Step 25: `Harnessimp: rngseed 9003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 26: `Harnessimp: load obj 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 27: `Harnessimp: look scimitar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is quite heavy.  The blade is made of some metal that you can't even
spell.  The edge of the blade looks as if it could cut through anything
or anyone.

<<20>>
```

</details>

### Step 28: `Harnessimp: drop scimitar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop Hassan's scimitar.

<<20>>
```

</details>

### Step 29: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 30: `Harnessimp: load obj 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 31: `Harnessimp: look pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is where you put money and items to help Doz expand this shrine and
convert more people to the belief of Mota, lord of the gods.

<<20>>
```

</details>

### Step 32: `Harnessimp: load obj 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 33: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They say, "Use 'hold lantern' to activate."

<<20>>
```

</details>

### Step 34: `Harnessimp: look lantern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a large and robust but somewhat battered oil lantern made from brass,
equipped with a handle to make it handy and a hood to protect its flame.
Some letters have been scratched on its bottom.

<<20>>
```

</details>

### Step 35: `Harnessimp: drop lantern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a hooded brass lantern.

<<20>>
```

</details>

### Step 36: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 37: `Harnessimp: load obj 3039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 38: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Use this scroll to remove magical curses.

<<20>>
```

</details>

### Step 39: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll of cancellation.

<<20>>
```

</details>

### Step 40: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 41: `Harnessimp: load obj 3040`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 42: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The scroll has a magic formula drawn upon it:
     ???
    ?   ?
       ?
      ?
      ?
      *

<<20>>
```

</details>

### Step 43: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll of identify.

<<20>>
```

</details>

### Step 44: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 45: `Harnessimp: load obj 3041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 46: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The potion has a small label 'Detect The Invisible'.

<<20>>
```

</details>

### Step 47: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a yellow potion of see invisible.

<<20>>
```

</details>

### Step 48: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 49: `Harnessimp: load obj 3042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 50: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The scroll has written a formula of 'Word of Recall' upon it.

<<20>>
```

</details>

### Step 51: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll of recall.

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

### Step 53: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 54: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's a silver ring set with a gleaming moonstone.

<<20>>
```

</details>

### Step 55: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a ring of protection.

<<20>>
```

</details>

### Step 56: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 57: `Harnessimp: load obj 3044`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 58: `Harnessimp: look wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has a little note that says 'point this end at target'.

<<20>>
```

</details>

### Step 59: `Harnessimp: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wand of magic missiles.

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

### Step 61: `Harnessimp: load obj 3050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 62: `Harnessimp: look raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The raft looks very primitive.

<<20>>
```

</details>

### Step 63: `Harnessimp: drop raft`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a raft.

<<20>>
```

</details>

### Step 64: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 65: `Harnessimp: load obj 3051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 66: `Harnessimp: look canoe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The canoe is fairly light.

<<20>>
```

</details>

### Step 67: `Harnessimp: drop canoe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a canoe.

<<20>>
```

</details>

### Step 68: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 69: `Harnessimp: load obj 3100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 70: `Harnessimp: look cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a small simple cup.

<<20>>
```

</details>

### Step 71: `Harnessimp: drop tea`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of tea.

<<20>>
```

</details>

### Step 72: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 73: `Harnessimp: load obj 3101`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 74: `Harnessimp: look cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a small simple cup.

<<20>>
```

</details>

### Step 75: `Harnessimp: drop coffee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of coffee.

<<20>>
```

</details>

### Step 76: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 77: `Harnessimp: load obj 3102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 78: `Harnessimp: look cup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a large simple cup.

<<20>>
```

</details>

### Step 79: `Harnessimp: drop water`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of water.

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

### Step 81: `Harnessimp: load obj 3120`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 82: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The iron key is not special.

<<20>>
```

</details>

### Step 83: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a key.

<<20>>
```

</details>

### Step 84: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 85: `Harnessimp: load obj 3121`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 86: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The key is a fairly large rusty key.  You notice some fresh dirt on it.

<<20>>
```

</details>

### Step 87: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a key.

<<20>>
```

</details>

### Step 88: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 89: `Harnessimp: load obj 3122`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 90: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The wooden key is not special.

<<20>>
```

</details>

### Step 91: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a key.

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

### Step 93: `Harnessimp: load obj 3123`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 94: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The brass key is small and looks like it fits a very complicated lock.

<<20>>
```

</details>

### Step 95: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a key.

<<20>>
```

</details>

### Step 96: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 97: `Harnessimp: load obj 3124`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 98: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
This is the ceremonial sword of the Mayor of Midgaard.
A
13 20
A
12 20

<<20>>
```

</details>

### Step 99: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a long sword.

<<20>>
```

</details>

### Step 100: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 101: `Harnessimp: load obj 3130`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 102: `Harnessimp: look drawer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You notice a keyhole in the drawer.

<<20>>
```

</details>

### Step 103: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The desk looks very sparse, there is a drawer on the left side.

<<20>>
```

</details>

### Step 104: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 105: `Harnessimp: load obj 3131`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 106: `Harnessimp: look safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The safe is very heavy.

<<20>>
```

</details>

### Step 107: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 108: `Harnessimp: load obj 3132`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 109: `Harnessimp: look silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Looks like at least a thousand coins.

<<20>>
```

</details>

### Step 110: `Harnessimp: drop silver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the silver coins.

<<20>>
```

</details>

### Step 111: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 112: `Harnessimp: load obj 3133`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 113: `Harnessimp: look city`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is probably the biggest key you have seen in your life. It is made from
polished gold and has various patterns on it along with the Midgaard Coat of
Arms.

<<20>>
```

</details>

### Step 114: `Harnessimp: drop city`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the City Key.

<<20>>
```

</details>

### Step 115: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 116: `Harnessimp: load obj 3134`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 117: `Harnessimp: look bench`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a quite heavy but very comfortable bench.  It is placed with its front
towards the river so you can sit and watch the river and the houses on the
other side.

<<20>>
```

</details>

### Step 118: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 119: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 120: `Harnessimp: look fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is very nice.  Made from fine white marble.

<<20>>
```

</details>

### Step 121: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 122: `Harnessimp: load obj 3137`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 123: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A key of this size must fit a very strong lock.

<<20>>
```

</details>

### Step 124: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a steel key.

<<20>>
```

</details>

### Step 125: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 126: `Harnessimp: load obj 3139`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 127: `Harnessimp: look letter`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The letter is written in a bold and feminine Carolinian hand.

    To whom it may concern,

        Merc Industries has installed a new no-rent save and quit
        system.  Apparently one can now save and quit at any time
        from anywhere inside a town or out.  My services here are
        no longer required.

    Diana the Receptionist

<<20>>
```

</details>

### Step 128: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 129: `Harnessimp: load obj 3140`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 130: `Harnessimp: look notice`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
The letter is written in a reserved and dignified Spencer hand.

    To whom it may concern,

        Merc Industries has charmed your money.  Apparently one's
        gold will remain close, even beyond death. We are closing
        down our offices and ATM machines.  Our services here are
        no longer required.

    Midgaard City Bank

<<20>>
```

</details>

### Step 131: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 132: `Harnessimp: load obj 3150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Harnessimp: look coffee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's a nice flavorful blend, just right for late-night mudding sessions.

<<20>>
```

</details>

### Step 134: `Harnessimp: drop coffee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cup of cinnamon coffee.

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

### Step 136: `Harnessimp: load obj 3151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 137: `Harnessimp: look soup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This looks like just the thing for a cold!

<<20>>
```

</details>

### Step 138: `Harnessimp: drop soup`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bowl of chicken noodle soup.

<<20>>
```

</details>

### Step 139: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 140: `Harnessimp: load obj 3152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 141: `Harnessimp: look stew`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is Kate's special stew, guaranteed to keep hunger pangs away for many
hours.  Care for a bite?

<<20>>
```

</details>

### Step 142: `Harnessimp: drop bowl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bowl of beef stew.

<<20>>
```

</details>

### Step 143: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 144: `Harnessimp: load obj 3153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 145: `Harnessimp: look biscuit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A nice, soft biscuit with just enough butter.  Better buy two.

<<20>>
```

</details>

### Step 146: `Harnessimp: drop biscuit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a biscuit.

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

### Step 148: `Harnessimp: load obj 3154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 149: `Harnessimp: look beer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's a fine beer for serious drinkers, complete with the famous horse head
logo.  Worth every penny.

<<20>>
```

</details>

### Step 150: `Harnessimp: drop beer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bottle of George Killian's Irish Red.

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

### Step 152: `Harnessimp: load obj 3162`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 153: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (43 lines).

<details><summary>output</summary>

```text
.
                        * * * MIDGAARD * * *
                         = = ========== = =

                                     Rainbow Bridge (Asgard and Valhalla)
                                    /
          North            Temple Altar   Mud School <--- ** NEWBIES **
            |   /Up        (Healer, Pit)      |           ** GO HERE **
            | /                  |       /Entrance to
     West---+---East             |     /  Mud School
          / |                 Temple of       |
    Down/   |                   Mota        Arena
          South               (Recall)
                                 |
                                 |   /In the Air   /Defunct Reception
                  Cleric         | /             /
       Northern   Guild----Temple Square---Grunting---Bar    Northern
       Midgaard              (Fountain)    Boar Inn          Midgaard
     (Clan Road) Magic           |                          (Clan Road)
           |     Shop   Bakery   |    Grocer    Weaponsmith     |
           |       |      |      |       |           |          |
To    <---West---Main-Street---Market----Main-Street-+--------East--->Cross
Shire,    Gate     |      |    Square    |           |        Gate    Roads
Forest of  |     Mage  Armoury   |     Jeweler    Warrior       |
Haon-Dor   |     Guild           |                 Guild     Wall Road
          Wall                   |                              |
          Road  Leather  Map     |    Grebe's  Pet   Apothecary |
           |     Shop    Shop    |    Tavern   Shop  (Potions)  |
           |      |       |    Common   |       |       |       |
          Wall---Poor-Alley----Square---Dark-Alley------+----Wall Road
          Road    |       |      |      |       |       |       |
           |   Temple   Grubby   |   Thieves  Levee   Warehouse |
           |  Of Stupid  Inn     |    Guild   (Boats) (Sailor)  |
           |                    Dump            |               |
          Wall  Mob      Sewers/ |              |             Wall
          Road--Factory          |              |             Road
           |                   South         Midgaard           |         To the
         Bridge                Bridge         River---------> Bridge <--> Sands
           |                     |                              |           of
        Southern              Southern                       Southern     Sorrow
        Midgaard              Midgaard                       Midgaard

<<20>>
```

</details>

### Step 154: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the city of Midgaard.

<<20>>
```

</details>

### Step 155: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 156: `Harnessimp: load obj 3163`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 157: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (35 lines).

<details><summary>output</summary>

```text
.
                         * * * Northern Thera  * * *
                          = = ================== = =

                                                   Moria
                             Olympus          New    |    Dwarven--Mines
Mage            Elven Valley    |     Ofcol--Ofcol   +----Kingdom
Tower                       \   |       |            |       |    \Catacombs
  |    Dragon Tower          Plains-----+            |   Day-Care
  |   /                         |       |            |             Void---Old
Shadow                      Northern  Stones of      |   Nirvana\    |   Thalos
Grove---Galaxy              Midgaard   G'harne       |            \Holy
  |                             |                    |     Smurf   Grove
   \  Arachnos    Shire  Asgard | In the Air         |    Village    |
     \   |          |         \ | /                  |       |       |    Check
      Forest Of-----+-------Midgaard---------------Cross---Eastern Road---Point
      Haon Dor              / | | | \              Roads             |
     /     |     Mob Factory  | | |  Machine            \        Gnome Village
  Old    Troll               /  | |  Dreams               \
 Marsh    Den           Sewer   |  \            Ruins of---Dwarf---Frigid Waste
                                |    \Midgaard   Thalos    Forest         |
       Redferne's---Chain---Southern    River                |  \      Keep of
       Residence            Midgaard         \       Wyvern--+  Drow   Mahn-tor
           |                  / | \          Sands of Tower  |  City
         Clouds      Gang Land  | Graveyard  Sorrow          |
        (Harpies)               |      \           \       Elemental
                            Miden'nir   Church   Mega-City  Canyon
                            (Goblins)  Catacombs    One

This map shows just about all the major areas on ROM.  This map is NOT drawn
to scale, some of the directions were changed to make everything fit.  This
map shows the GENERAL location of an area with respect to the other areas.
Type "areas" for a complete list with suggested levels and the authors.

<<20>>
```

</details>

### Step 158: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of Thera.

<<20>>
```

</details>

### Step 159: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 160: `Harnessimp: load obj 3164`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 161: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (43 lines).

<details><summary>output</summary>

```text
.
                         * * * SOUTHERN MIDGAARD * * *
                          = = =================== = =

 West                          South             Kate's                   East
Bridge                         Bridge            Diner                   Bridge
  |                              |                 |                       |
Northwest                        |              Austral                Northeast
Concourse---Promenade--------Promenade----------Square-----------------Concourse
    |           |                |                 |                       |
    |           |                |                 |          Fountain     |
    |           |                |              Emerald           |        |
Concourse     Park              Park-----Park     Ave----Penny--Penny--Concourse
    |         Road            Entrance   Cafe      |     Lane   Lane       |
    |           |                |              Emerald                    |
    |           |                |                Ave                      |
    |           |                |                 |                       |
    |  Guard  Park     Park     The      Park   Emerald   Town             |
    |   HQ----Road---Entrance---Park---Entrance---Ave-----Hall             |
    |           |                                  |                       |
    |         Park              Emerald---------Emerald--------------Gang  |
    |         Road                Ave             Ave                |  |  |
    |           |                  |                                 |  |  |
    |         Park----------------Road----------Park            Elm--Land  |
    |         Road             /Crossing        Road           Street      |
    |                     Chain    |              |              |         |
Concourse                /         |            Park----Elm-----Elm----Concourse
    |       (Redferne's, Harpies)  |            Road   Street  Street      |
    |                              |              |              |         |
    |                Emerald--Emerald            Park        Graveyard     |
    |                  Ave      Ave             Road    (Church Catacombs) |
    |                   |                         |                        |
    |                Emerald                    Park                       |
    |                  Ave                      Road                       |
    |                   |                         |                        |
Concourse-----------Concourse------Inside-----Concourse----------------Concourse
                                 South Gate
                                     |
                                 Miden'Nir
                                 (Goblins)


<<20>>
```

</details>

### Step 162: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of southern Midgaard.

<<20>>
```

</details>

### Step 163: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 164: `Harnessimp: load obj 3165`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 165: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (39 lines).

<details><summary>output</summary>

```text
.
                         * * * The Dwarven Kingdom * * *
                          = = ===================== = =

                    Dwarven
                    Hospital
                       |                                              *Path to
         North of---Path by---Path by---Barracks     Guard--Door to----Castle
          Shops     Hospital  Barracks  Entrance     House  Kingdom  Strangelove
Granite     |                              |                   |
Head's---Path North                      First               Narrow
Bakery    of Shop                       Barracks              Path
            |                              |                   |
         Hide and    Turn               Back of     Bend in--Narrow
        Tooth Shop--in Road             Barracks     Path     Path
                       |                    \         |
                    Path to               Dwarven   Narrow
                    Village              Catacombs   Path
                       |                              |
             Store  *Inside    Entrance     Top of   Dark   *Mine
             Room---Entrance--To Mountain--Mountain--Path--Entrance
                \                             |                 \
               Wine                        Middle of          Dwarven
              Cellar                       Mountain            Mines
                  \                            |
                Dwarven                    Base of
               Catacombs    Moria          Mountain           North
                              |               |           Up\   |
                              |            Path to            \ |
                            Plains--Hills--Dwarven      West----+----East
                              |            Kingdom              | \
                              |               |                 |   \Down
              Midgaard <----Cross          Dwarven            South
                            Roads          Drop-off
                                          (Day-Care)

*key required

<<20>>
```

</details>

### Step 166: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the Dwarven Kingdom.

<<20>>
```

</details>

### Step 167: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 168: `Harnessimp: load obj 3166`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 169: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
* * * MORIA - Map 1 * * *                                           To Mahn-Tor
 = = =============== = =                                                 |
Talk about a mess!                                                   Foothills
                                                                         |
This is as far as our courageous, noble, brave           Light Cave    Valley
and apparently quite deceased cartographers                   |           |
could get.  Perhaps more maps could be found             Smelly Tunnel  Cave
in the depths of Moria itself.                                |           |
                                                  Cave---Many Tunnels---Tunnel
                                                    |         |           |
         West End--Large Cave--East End           Cave      Tunnel      *Hole
            |          |                            |         |        (Map 2)
            |        Tunnel---------Tunnel--------Tunnel----Tunnel
            |                                       |
 *Hole----Damp----Damp  Tunnel--Tunnel--Tunnel    Tunnel
(Map 3)  Tunnel  Tunnel   |               |         |
                   |      |            (*Map 3)  The Cave
                   |      |                         |
                   |    Tunnel--Light--Maze      End of
                   |            Cave    |        The Path
                   |                  Light         |
                   |                  Cave      The Hills--> Dwarven Kingdom
                   |                    |           |
                 Tunnel----Tunnel-----Light     The Plains
                                      Cave          |
                                                 The Lane
                                                    |
                                      Midgaard <--Cross--> Eastern Road
                                                  Roads
                                                    |
                                               Dwarf Forest

<<20>>
```

</details>

### Step 170: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the first level of Moria.

<<20>>
```

</details>

### Step 171: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 172: `Harnessimp: load obj 3167`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 173: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (55 lines).

<details><summary>output</summary>

```text
.
           * * * **************** New Thalos ***************** * * *
                   "Not Thalos or Old Thalos but New Thalos"
            = = =============================================== = =

                                   Plains
                                     |
Northwest--West Casbah-------------North-----------------Casbah--------Northeast
  Tower     |                       Gate                    |            Tower
          Alley                      |                      |              |
            |    Guard            Sultan's                  |  Library----Kali
          Alley  House              Walk                    |             Row
                   |                 |      Dancing         |              |
     Sultan's----Grand----Palace--Sultan's--Daemon          |   Dance-----Kali
      Palace    Entrance   Gate     Walk      Inn           |   Hall      Row
                   |                 |                      |
                 Guard               |         Bowyer--Guildsman's--Mason's
                 House               |         Guild       Row      Guild
 High                                |                      |
Priest                               |         Weaver--Guildsman's--Craftsman
Chamber  Altar                    Sultan's     Guild       Row        Guild
  |        |                        Walk                    |
Inside--Inside--Donation             |         Tanner--Guildsman's--Museum
Temple  Temple    Room               |         Guild       Row      of the
  |        |                         |                      |       Greater
Cleric     |                         |                 Guildsman's---Gods
Guild     /                          |                     Row
        /                            |                      |
     Temple             Ahkeem's  Sultan's  Vera's     Guildsman's         Mage
     Gates                Stuff     Walk   Veggies         Row             Tower
       |     Alley--Alley    |       |       |              |                |
     Temple    |           Market--Market--Market           | Witch's  Magic |
     Square  Alley   Bank--Square  Square  Square--Butchery |  Brew    Shop  |
       |       |             |       |       |              |    |      |    |
West--West---West---West---Market--Center--Market---East--East--East--East--East
Gate  Main   Main   Main   Square  Square  Square   Main  Main  Main  Main  Gate
  |    |       |             |       |       |              |    |
  |  Repair  Alley  Store--Market--Market--Market--Abdul's  | Mercenary--Thieves
  |   Shop     |           Square  Square  Sqaure   Armor   |   Guild     Guild
  |          Alley--Alley    |       |       |             Alley
Warrior's                  Bread   Medina  Igor's  Leather  |           Smuggler
  Guild                    Stand     |    Weapons   Shop---Alley--Alley---Inn
                                   Medina                        /
      Warehouse    Shipwright        |     Forge  Stables      /    Cass's  Dump
       |     |          |          Common    |       |        |       |      |
       +-----West Ishtar Drive-----Square----+---East Ishtar Drive----+------+
                        |            |
                    Boat Ramp        |
                        |          South
===================Ishtar River====Bridge======================> To Dragon Sea
                                     |
                                   South
                                   Gate

<<20>>
```

</details>

### Step 174: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of New Thalos .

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

### Step 176: `Harnessimp: load obj 3168`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 177: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (37 lines).

<details><summary>output</summary>

```text
.
                               *****OLYMPUS*****
                               =================

                                   Bedroom
                                      |
                                   Northern
                                     Hall
                        Western       |         Eastern
              Bedroom----Hall----Second Floor----Hall----Bedroom
                                /     |
                         Stairway  Southern
                             |       Hall                    North
                        Throne Room   |                        |  /Up
                             |      Bedroom                    |/
                             |                          West---+---East
                  Kitchen    |     Stable                     /|
                     |       |       |                  Down/  |
        Guest     Western  Castle  Eastern   Guest           South
       Quarters----Wing----Entry----Wing----Quarters
                     |       |       |
                  Storage   Z|    Storage
                   Room     e|S    Room   Smithy
                            u|t             |
                            s+--Ares Street-+--Weapon
                    Mystery  |              |   Shop
                    Shop-----+           Armoury
                             |
                   Residence-+-Residence
                             |
                     Bakery--+
                             |
                       **Entrance**
                            /
                      Mountain

<<20>>
```

</details>

### Step 178: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of Olympus.

<<20>>
```

</details>

### Step 179: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 180: `Harnessimp: load obj 3240`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 181: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The scroll has a magic formula drawn upon it:
     ???
    ?   ?
       ?
      ?
      ?
      *

<<20>>
```

</details>

### Step 182: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll of identify.

<<20>>
```

</details>

### Step 183: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 184: `Harnessimp: load obj 3241`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 185: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The potion has a small label 'Detect The Invisible'.

<<20>>
```

</details>

### Step 186: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a yellow potion of see invisible.

<<20>>
```

</details>

### Step 187: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 188: `Harnessimp: load obj 3242`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 189: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The scroll has written a formula of 'Word of Recall' upon it.

<<20>>
```

</details>

### Step 190: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll of recall.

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

### Step 192: `Harnessimp: load obj 3349`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 193: `Harnessimp: look long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks exceptionally sharp and well-balanced. Maybe you should keep it.

<<20>>
```

</details>

### Step 194: `Harnessimp: drop long`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a glowing long sword.

<<20>>
```

</details>

### Step 195: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 196: `Harnessimp: load obj 3350`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 197: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a sword of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 198: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue sword.

<<20>>
```

</details>

### Step 199: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 200: `Harnessimp: load obj 3351`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 201: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a dagger of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 202: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue dagger.

<<20>>
```

</details>

### Step 203: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 204: `Harnessimp: load obj 3352`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 205: `Harnessimp: look mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a mace of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 206: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue mace.

<<20>>
```

</details>

### Step 207: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 208: `Harnessimp: load obj 3353`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 209: `Harnessimp: look vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a vest of great craftsmanship.  Stamped on the side is:
Merc Industries

<<20>>
```

</details>

### Step 210: `Harnessimp: drop vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue vest.

<<20>>
```

</details>

### Step 211: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 212: `Harnessimp: load obj 3354`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 213: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a shield of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 214: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue shield.

<<20>>
```

</details>

### Step 215: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 216: `Harnessimp: load obj 3355`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 217: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cloak of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 218: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue cloak.

<<20>>
```

</details>

### Step 219: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 220: `Harnessimp: load obj 3356`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 221: `Harnessimp: look helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a helmet of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 222: `Harnessimp: drop helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue helmet.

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

### Step 224: `Harnessimp: load obj 3357`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 225: `Harnessimp: look leggings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see leggings of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 226: `Harnessimp: drop leggings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of standard issue leggings.

<<20>>
```

</details>

### Step 227: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 228: `Harnessimp: load obj 3358`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 229: `Harnessimp: look boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see boots of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 230: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of standard issue boots.

<<20>>
```

</details>

### Step 231: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 232: `Harnessimp: load obj 3359`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 233: `Harnessimp: look gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see gloves of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 234: `Harnessimp: drop gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of standard issue gloves.

<<20>>
```

</details>

### Step 235: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 236: `Harnessimp: load obj 3360`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: look sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see sleeves of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 238: `Harnessimp: drop sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of standard issue sleeves.

<<20>>
```

</details>

### Step 239: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Harnessimp: load obj 3361`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 241: `Harnessimp: look cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cape of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 242: `Harnessimp: drop cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue cape.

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

### Step 244: `Harnessimp: load obj 3362`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 245: `Harnessimp: look belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a bronze belt of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 246: `Harnessimp: drop belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue belt.

<<20>>
```

</details>

### Step 247: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 248: `Harnessimp: load obj 3363`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 249: `Harnessimp: look bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a bracer of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 250: `Harnessimp: drop bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a standard issue bracer.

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

### Step 252: `Harnessimp: load obj 3365`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 253: `Harnessimp: look banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is the official Merc war banner to see you through the darkest realm!

<<20>>
```

</details>

### Step 254: `Harnessimp: drop banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a war banner.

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

### Step 256: `Harnessimp: load obj 3371`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 257: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A slender gold band set with a marquise-cut four carat blue-white solitaire.
Inscribed on the inside of the band is: 'Your loving husband, House'.

<<20>>
```

</details>

### Step 258: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a diamond wedding ring.

<<20>>
```

</details>

### Step 259: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 260: `Harnessimp: load obj 3372`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 261: `Harnessimp: look band`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A wide, plain circle of gold inscribed: 'Your loving wife, Vanya'.

<<20>>
```

</details>

### Step 262: `Harnessimp: drop band`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a gold wedding band.

<<20>>
```

</details>

### Step 263: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 264: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 282, port 282.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 265: `Harnessimp: rngseed 9004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 266: `Harnessimp: load obj 300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 267: `Harnessimp: look herbs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This herb smells rather spicy; maybe you should try it?

<<20>>
```

</details>

### Step 268: `Harnessimp: drop herbs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small dusk of timian herbs.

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

### Step 270: `Harnessimp: load obj 301`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 271: `Harnessimp: look herbs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This herb smells rather special, but is it poisonous?

<<20>>
```

</details>

### Step 272: `Harnessimp: drop herbs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small dusk of black gyvel.

<<20>>
```

</details>

### Step 273: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 274: `Harnessimp: load obj 302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 275: `Harnessimp: look plant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This plant has dark green juicy leaves.
You notice some small white thorns on it.
<<20>>
```

</details>

### Step 276: `Harnessimp: drop plant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small dusk of poison ivy.

<<20>>
```

</details>

### Step 277: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 278: `Harnessimp: load obj 303`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 279: `Harnessimp: look blood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The jar is made of dry clay, covered with markings suggesting its
occult origin.

<<20>>
```

</details>

### Step 280: `Harnessimp: drop blood`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dark red jar.

<<20>>
```

</details>

### Step 281: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 282: `Harnessimp: load obj 304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 283: `Harnessimp: look wild`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
These wild flowers are really pretty.
Just like the flowers you would wear in your hair.
<<20>>
```

</details>

### Step 284: `Harnessimp: drop wild`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop wild flowers.

<<20>>
```

</details>

### Step 285: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 286: `Harnessimp: load obj 307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 287: `Harnessimp: look amulet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Judging from the signs inscripted in the amulet, you gather it must
have belonged to a druid.  It is weird looking with symbols from nature
dominating it.

<<20>>
```

</details>

### Step 288: `Harnessimp: drop amulet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a strange amulet.

<<20>>
```

</details>

### Step 289: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 290: `Harnessimp: load obj 308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 291: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Then staff is about 5 ft long, engraved with mythical signs and figures.
Otherwise the staff seems of no real interest.

<<20>>
```

</details>

### Step 292: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a druish staff.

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

### Step 294: `Harnessimp: load obj 309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 295: `Harnessimp: look roast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Well the rabbit looks rather dead.
You guess that this once was a ferocious rabbit who's life now has
changed to that of a tasty wabbit woast.

<<20>>
```

</details>

### Step 296: `Harnessimp: drop rabbit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rabbit roast.

<<20>>
```

</details>

### Step 297: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 298: `Harnessimp: load obj 310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 299: `Harnessimp: look template`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The template is made of an exotic green metal and looks
centuries old.
Inscripted upon is the words 'Ep ep fi'hur G'harne
                             G'harne fhtagn Shudde-M'ell hyas Negg'h'
And beneath the inscription you see horrifying death scenes depicted.

<<20>>
```

</details>

### Step 300: `Harnessimp: drop template`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a strange template.

<<20>>
```

</details>

### Step 301: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 302: `Harnessimp: load obj 311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 303: `Harnessimp: look leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The leather wrapped around the potion is old and decayed, originating
from an, to you, unknown creature.
<<20>>
```

</details>

### Step 304: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
As you examine the potion more, you notice the oddities of this
potion. When you look through it you notice strange things...
The clear potion is certainly not of this world.

<<20>>
```

</details>

### Step 305: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a clear potion.

<<20>>
```

</details>

### Step 306: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 307: `Harnessimp: load obj 312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 308: `Harnessimp: look ritual`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The drawing pictures people gathered round giant stone formations,
worshipping a giant worm like creature.
It seems they are sacrificing some of their own species.

<<20>>
```

</details>

### Step 309: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The scroll is titled 'jhyfrdow' and looks very old.
As you examine it closer you notice primitive drawings of
men doing some kind of a ritual.

<<20>>
```

</details>

### Step 310: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll titled 'jhyfrdow'.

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

### Step 312: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 53, port 53.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 313: `Harnessimp: rngseed 9005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 314: `Harnessimp: load obj 6000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 315: `Harnessimp: look axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a heavy axe of the kind lumberjacks use to chop down trees.

<<20>>
```

</details>

### Step 316: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a lumber axe.

<<20>>
```

</details>

### Step 317: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 318: `Harnessimp: load obj 6001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 319: `Harnessimp: look shirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is an extra large, chequered shirt made from heavy cloth.

<<20>>
```

</details>

### Step 320: `Harnessimp: drop shirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a chequered shirt.

<<20>>
```

</details>

### Step 321: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 322: `Harnessimp: load obj 6002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 323: `Harnessimp: look boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
They are fashioned from rough leather that has been oiled frequently to make
it stay waterproof.  They look worn but quite functional.

<<20>>
```

</details>

### Step 324: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of leather boots.

<<20>>
```

</details>

### Step 325: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 326: `Harnessimp: load obj 6003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 327: `Harnessimp: look fireplace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is fashioned from stones of various sizes that have been stacked on top of
each other and fastened with mortar.  Its chimney is constructed likewise and
leads the smoke out through the low cabin ceiling.

<<20>>
```

</details>

### Step 328: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 329: `Harnessimp: load obj 6005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 330: `Harnessimp: look chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a robust chest made from short, heavy planks that have been fastened
together with tenons.  It is equipped with a simple brass lock.

<<20>>
```

</details>

### Step 331: `Harnessimp: drop chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wooden chest.

<<20>>
```

</details>

### Step 332: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 333: `Harnessimp: load obj 6006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 334: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a small, simple brass key with no inscriptions or marks of any kind.

<<20>>
```

</details>

### Step 335: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small brass key.

<<20>>
```

</details>

### Step 336: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 337: `Harnessimp: load obj 6007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 338: `Harnessimp: look coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The coins seem to be gold.  They are obviously valuable.

<<20>>
```

</details>

### Step 339: `Harnessimp: drop coins`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a heap of silver coins.

<<20>>
```

</details>

### Step 340: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 341: `Harnessimp: load obj 6010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 342: `Harnessimp: look blackberries`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look very tasty indeed.

<<20>>
```

</details>

### Step 343: `Harnessimp: drop blackberries`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some blackberries.

<<20>>
```

</details>

### Step 344: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 345: `Harnessimp: load obj 6011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 346: `Harnessimp: look mushroom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a tasty little thing.

<<20>>
```

</details>

### Step 347: `Harnessimp: drop mushroom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a mushroom.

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

### Step 349: `Harnessimp: load obj 6102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 350: `Harnessimp: look opening`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The opening is far too narrow for you to squeeze through but it looks as if the
tree is hollow.

<<20>>
```

</details>

### Step 351: `Harnessimp: look tree`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This enormous tree must be a thousand years old.  Its rough bark looks grey
and pale and is decorated with scratches and claw marks.  On its west side is a
small opening just above ground level.

<<20>>
```

</details>

### Step 352: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 353: `Harnessimp: load obj 6106`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 354: `Harnessimp: look toadstool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a large, brown boletus that must weigh nearly five pounds.  The top
surface is covered in a thin layer of transparent slime that emits a weak,
musty smell.  Not the most delicious thing you have seen.

<<20>>
```

</details>

### Step 355: `Harnessimp: drop toadstool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a toadstool.

<<20>>
```

</details>

### Step 356: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 357: `Harnessimp: load obj 6107`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 358: `Harnessimp: look toadstool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It is a large, brown boletus that must weigh nearly five pounds.  It has small
white spots and the top surface is covered in a thin layer of transparent slime
that emits a weak, musty smell.  Not the most delicious thing you have seen.

<<20>>
```

</details>

### Step 359: `Harnessimp: drop toadstool`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a toadstool.

<<20>>
```

</details>

### Step 360: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 361: `Harnessimp: load obj 6110`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 362: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has a deep yellow colour and and a strong spicy smell.

<<20>>
```

</details>

### Step 363: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a yellow potion.

<<20>>
```

</details>

### Step 364: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 365: `Harnessimp: load obj 6111`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 366: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is made from hard wood that has been reinforced with heavy iron bands.

<<20>>
```

</details>

### Step 367: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a large round shield.

<<20>>
```

</details>

### Step 368: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 369: `Harnessimp: load obj 6112`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 370: `Harnessimp: look crown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a heavy human-sized crown made from solid iron.

<<20>>
```

</details>

### Step 371: `Harnessimp: drop crown`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an iron crown.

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

### Step 373: `Harnessimp: load obj 6114`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 374: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a quite heavy human-sized ring made from solid iron.  It lacks
decorations of any kind.

<<20>>
```

</details>

### Step 375: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an iron ring.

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

### Step 377: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 70, port 70.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 378: `Harnessimp: rngseed 9006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 379: `Harnessimp: load obj 1001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 380: `Harnessimp: look rose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's a beautiful red rose, with a soft and romantic fragrance.

<<20>>
```

</details>

### Step 381: `Harnessimp: drop rose`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a red rose.

<<20>>
```

</details>

### Step 382: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 383: `Harnessimp: rngstat`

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

### Step 384: `Harnessimp: rngseed 9007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9007.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 385: `Harnessimp: load obj 6309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 386: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has a nice sky blue colour and a smell like peppermint.

<<20>>
```

</details>

### Step 387: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a blue potion.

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

### Step 389: `Harnessimp: rngstat`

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

### Step 390: `Harnessimp: rngseed 9008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9008.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 391: `Harnessimp: load obj 7700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 392: `Harnessimp: look hammer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This massive hammer is incredibly hard, heavy, and utterly grey and featureless.

<<20>>
```

</details>

### Step 393: `Harnessimp: drop hammer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a massive slate-grey sledgehammer.

<<20>>
```

</details>

### Step 394: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 395: `Harnessimp: load obj 7701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 396: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The scroll is written on soft violet parchment that has a pleasing smell to it.

<<20>>
```

</details>

### Step 397: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a violet scroll.

<<20>>
```

</details>

### Step 398: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 399: `Harnessimp: load obj 7702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 400: `Harnessimp: look tablet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The tablet is an unreflective black rectangular piece of stone, with strange
writings etched deep into its surface.

<<20>>
```

</details>

### Step 401: `Harnessimp: drop tablet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a black etched tablet.

<<20>>
```

</details>

### Step 402: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 403: `Harnessimp: load obj 7703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 404: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The scroll has writings on it that you cannot comprehend.

<<20>>
```

</details>

### Step 405: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll with githyanki writings on it.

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

### Step 407: `Harnessimp: load obj 7704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 408: `Harnessimp: look amulet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text
The amulet is a small circular object made from some bizarre metallic alloy.
It is inscribed with various symbols and raised images of snakes, tortured
victims, and other things too horrible to describe.

Stenciled in the center is an unpronounceable name which it would behoove you
not to utter aloud.

<<20>>
```

</details>

### Step 409: `Harnessimp: drop amulet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small demon's amulet.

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

### Step 411: `Harnessimp: load obj 7705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 412: `Harnessimp: look talisman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
The talisman is a red circular stone object hanging from a metallic chain.  It
seems to pulse with a life of its own, and you feel uncomfortable being anywhere
near it.

Engraved in the center is one word.  Merely reading the word induces fright.

<<20>>
```

</details>

### Step 413: `Harnessimp: drop talisman`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a devilish talisman.

<<20>>
```

</details>

### Step 414: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 415: `Harnessimp: load obj 7706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 416: `Harnessimp: look knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The knife is forged from a strange silvery metal the likes of which you have
never seen in your own world.  It is incredibly sharp and hard, yet feels almost
fluid to the touch.

<<20>>
```

</details>

### Step 417: `Harnessimp: drop knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery knife.

<<20>>
```

</details>

### Step 418: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 419: `Harnessimp: load obj 7707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 420: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dagger is forged from a strange silvery metal the likes of which you have
never seen in your own world.  It is incredibly sharp and hard, yet feels almost
fluid to the touch.

<<20>>
```

</details>

### Step 421: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery dagger.

<<20>>
```

</details>

### Step 422: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 423: `Harnessimp: load obj 7708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 424: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sword is forged from a strange silvery metal.  It barely measures an inch
across at its widest point, yet it is totally inflexible and razor-sharp.  It
could probably cut through stone.

<<20>>
```

</details>

### Step 425: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an extremely sharp and thin sword.

<<20>>
```

</details>

### Step 426: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 427: `Harnessimp: load obj 7709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 428: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sword is forged from a strange silvery metal.  It barely measures two inches
across at its widest point, yet it is totally inflexible and razor sharp.  It
could probably cut through stone.

<<20>>
```

</details>

### Step 429: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a thin two-handed sword.

<<20>>
```

</details>

### Step 430: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 431: `Harnessimp: load obj 7710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 432: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The sword is forged from a strange silvery metal the likes of which you have
never seen in your own world.  It is incredibly sharp and hard, yet feels almost
fluid to the touch.

<<20>>
```

</details>

### Step 433: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery sword.

<<20>>
```

</details>

### Step 434: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 435: `Harnessimp: load obj 7711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 436: `Harnessimp: look flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This hideous weapon has claimed many lives.  You can tell from the bloodstains
dried into the iron and from the residue of flesh that hangs from the many
barbs on it.

<<20>>
```

</details>

### Step 437: `Harnessimp: drop flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an iron barbed flail.

<<20>>
```

</details>

### Step 438: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 439: `Harnessimp: load obj 7712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 440: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
The blade of this sword is a featureless gray.  As you touch it you feel an
evil presence reaching out to consume your soul.

Maybe picking it up wasn't such a good idea.

<<20>>
```

</details>

### Step 441: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the unholy sword of the githyanki.

<<20>>
```

</details>

### Step 442: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 443: `Harnessimp: load obj 7713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 444: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This stone burns with an flame that emits great heat, yet it can be held with
ease.  The flame creates a light that allows you to see for miles.

<<20>>
```

</details>

### Step 445: `Harnessimp: drop stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a brightly flaming stone.

<<20>>
```

</details>

### Step 446: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 447: `Harnessimp: load obj 7714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 448: `Harnessimp: look powder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see the residue of the astral plane.

<<20>>
```

</details>

### Step 449: `Harnessimp: drop powder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some astral powder.

<<20>>
```

</details>

### Step 450: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 451: `Harnessimp: load obj 7715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 452: `Harnessimp: look vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This splint mail has been expertly and ornately fashioned from the highest
quality of steels.

<<20>>
```

</details>

### Step 453: `Harnessimp: drop vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a splint mail vest.

<<20>>
```

</details>

### Step 454: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 455: `Harnessimp: load obj 7716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 456: `Harnessimp: look skirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This splint mail has been expertly and ornately fashioned from the highest
quality of steels.

<<20>>
```

</details>

### Step 457: `Harnessimp: drop skirt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a splint mail skirt.

<<20>>
```

</details>

### Step 458: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 459: `Harnessimp: load obj 7717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 460: `Harnessimp: look sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This splint mail has been expertly and ornately fashioned from the highest
quality of steels.

<<20>>
```

</details>

### Step 461: `Harnessimp: drop sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of splint mail sleeves.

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

### Step 463: `Harnessimp: load obj 7718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 464: `Harnessimp: look gauntlets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These gauntlets have been expertly and ornately fashioned from the highest
quality of steels.

<<20>>
```

</details>

### Step 465: `Harnessimp: drop gauntlets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of ornately designed gauntlets.

<<20>>
```

</details>

### Step 466: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 467: `Harnessimp: load obj 7719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 468: `Harnessimp: look vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ancient vest is barely intact.  All of the leather has cracked and dried
to a husk.  It is covered with stains, burns, scorch marks, and blood.

<<20>>
```

</details>

### Step 469: `Harnessimp: drop vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a decaying vest made from cracked leather.

<<20>>
```

</details>

### Step 470: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 471: `Harnessimp: load obj 7720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 472: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The violet fluid inside shifts and swirls.

<<20>>
```

</details>

### Step 473: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a violet potion.

<<20>>
```

</details>

### Step 474: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 475: `Harnessimp: load obj 7721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 476: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The murky liquid inside this vial looks a lot like sewer water.

<<20>>
```

</details>

### Step 477: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a vial of murky fluid.

<<20>>
```

</details>

### Step 478: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 479: `Harnessimp: load obj 7722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 480: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The octagonal vial contains a silvery-colored liquid that shimmers in the light.

<<20>>
```

</details>

### Step 481: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery-colored potion.

<<20>>
```

</details>

### Step 482: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 483: `Harnessimp: load obj 7723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 484: `Harnessimp: look mint`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This mint is made from the finest of chocolates, surrounding a cool peppermint
interior that must be savored, not swallowed.

<<20>>
```

</details>

### Step 485: `Harnessimp: drop mint`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a tasty-looking chocolate mint.

<<20>>
```

</details>

### Step 486: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 487: `Harnessimp: load obj 7724`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 488: `Harnessimp: look pentagram`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The pentagram is a small circular hoop that surrounds a five-pointed star.
Inscribed on its exterior loop are markings in an alien tongue.

<<20>>
```

</details>

### Step 489: `Harnessimp: drop pentagram`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a black pentagram.

<<20>>
```

</details>

### Step 490: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 491: `Harnessimp: load obj 7725`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 492: `Harnessimp: look pouch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You think you see glints of metal through the holes...

<<20>>
```

</details>

### Step 493: `Harnessimp: drop pouch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rotting pouch.

<<20>>
```

</details>

### Step 494: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 495: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 138, port 138.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 496: `Harnessimp: rngseed 9011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9011.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 497: `Harnessimp: load obj 3400`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 498: `Harnessimp: look candlestick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a rather old-looking three-armed candlestick made from pewter.  Its
candles are a yellowish white colour.

<<20>>
```

</details>

### Step 499: `Harnessimp: drop candlestick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a candlestick.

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

### Step 501: `Harnessimp: load obj 3402`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 502: `Harnessimp: look tickler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A horrid black mass of gooey tentacles obviously ripped from the corpse
of a nightgaunt ... disgusting.

<<20>>
```

</details>

### Step 503: `Harnessimp: drop tickler`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a nightgaunt's tickler.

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

### Step 505: `Harnessimp: load obj 3403`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 506: `Harnessimp: look plasma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Yuck, mossy and wet.  It looks like some sort of webbing.

<<20>>
```

</details>

### Step 507: `Harnessimp: drop plasma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop disgusting pinkish plasma webbing.

<<20>>
```

</details>

### Step 508: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 509: `Harnessimp: load obj 3410`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 510: `Harnessimp: look rod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This rod looks sort of octagonal, and sort of like a key and crowbar.  You
recognize that it will probably fit the lock at the entrance of the tombs.

<<20>>
```

</details>

### Step 511: `Harnessimp: drop rod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a queerly shaped rod.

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

### Step 513: `Harnessimp: load obj 3411`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 514: `Harnessimp: look large`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
One of those traditional old lock type keys ... except huge, black and
filthy ... hmm ... like it has been buried for some time ...

<<20>>
```

</details>

### Step 515: `Harnessimp: drop large`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a large black dirty key.

<<20>>
```

</details>

### Step 516: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 517: `Harnessimp: load obj 3412`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 518: `Harnessimp: look head`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
ACK! It's half eaten away ... yet it is whole ... in fact I think it can be
opened and closed ... is there something in its teeth!?!?!? ACK you do it!

<<20>>
```

</details>

### Step 519: `Harnessimp: drop head`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the mummified head of Jubal the Benevolent.

<<20>>
```

</details>

### Step 520: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 521: `Harnessimp: load obj 3413`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 522: `Harnessimp: look black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is pitch black and has beautiful swirls characteristic of marble all
through it.

<<20>>
```

</details>

### Step 523: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a black marble ring.

<<20>>
```

</details>

### Step 524: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 525: `Harnessimp: load obj 3414`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 526: `Harnessimp: look thin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It seems so thin that it would be useless but at the same time it looks deadly.

<<20>>
```

</details>

### Step 527: `Harnessimp: drop rapier`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a whisper thin rapier.

<<20>>
```

</details>

### Step 528: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 529: `Harnessimp: load obj 3415`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 530: `Harnessimp: look sarcophagus`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A well crafted, if dusty and ancient, home for the afterworld, it seems
to be able to be opened but needs a key.

<<20>>
```

</details>

### Step 531: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 532: `Harnessimp: load obj 3416`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 533: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks to be a very heavy old iron key.

<<20>>
```

</details>

### Step 534: `Harnessimp: drop iron`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a heavy iron key.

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

### Step 536: `Harnessimp: load obj 3417`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 537: `Harnessimp: look wineflask`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A nice leather wineflask that has somehow survived the ages in a coffin.
The wine should be nicely aged.

<<20>>
```

</details>

### Step 538: `Harnessimp: drop flask`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wineflask.

<<20>>
```

</details>

### Step 539: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 540: `Harnessimp: load obj 3419`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 541: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Neat you have the key to the coffin...is is a soft orange color
and burns in your hand a bit.

<<20>>
```

</details>

### Step 542: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop key to the coffin.

<<20>>
```

</details>

### Step 543: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 544: `Harnessimp: load obj 3420`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 545: `Harnessimp: look rathcor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ah HA!  A hidden compartment!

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

### Step 547: `Harnessimp: load obj 3421`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 548: `Harnessimp: look rusty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Very rusty and old...it has a wide blade and chunks missing from
its cutting edge.

<<20>>
```

</details>

### Step 549: `Harnessimp: drop rusty`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rusty curved scimitar.

<<20>>
```

</details>

### Step 550: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 551: `Harnessimp: load obj 3422`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 552: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
ICK! This is a piece of slug-like brownish green slime...
Blech!

<<20>>
```

</details>

### Step 553: `Harnessimp: drop piece`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a piece of slime.

<<20>>
```

</details>

### Step 554: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 555: `Harnessimp: load obj 3423`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 556: `Harnessimp: look smock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It has paint and little shavings of different materials all over it.
It is very old an smells of paint, mildew, and rot.

<<20>>
```

</details>

### Step 557: `Harnessimp: drop smock`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an artist's smock.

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

### Step 559: `Harnessimp: load obj 3424`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 560: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
It is tightly wound. The writing on the inside when opened up is very
unreadable but the scroll has a seal on it with a grey :

    88
    88
8888  8888
    88
    88


<<20>>
```

</details>

### Step 561: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a tightly rolled scroll.

<<20>>
```

</details>

### Step 562: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 563: `Harnessimp: load obj 3425`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 564: `Harnessimp: look auburn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You gaze into the orb and are almost lost in the swirling mists of color
inside of this rare and beautiful object.

<<20>>
```

</details>

### Step 565: `Harnessimp: drop auburn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an auburn-colored orb.

<<20>>
```

</details>

### Step 566: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 567: `Harnessimp: load obj 3426`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 568: `Harnessimp: look bar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A nice little brick of gold...very dusty and old... it has some emblem
on it...The emblem is a large 'J'

<<20>>
```

</details>

### Step 569: `Harnessimp: drop bar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bar of gold.

<<20>>
```

</details>

### Step 570: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 571: `Harnessimp: load obj 3427`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 572: `Harnessimp: look dark`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The cape is gently flows and pulls in the light so evenly and perfectly
that the cape seems to be simply a void of blackness. It is quite beautiful

<<20>>
```

</details>

### Step 573: `Harnessimp: drop cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dark black cape.

<<20>>
```

</details>

### Step 574: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 575: `Harnessimp: load obj 3428`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 576: `Harnessimp: look flaming`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This sword is amazing! It almost wields itself! As you test it out, the
flames seems to roar brighter as you go thru basic swordsman routines.
it is obviously a great find!

<<20>>
```

</details>

### Step 577: `Harnessimp: drop flaming`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the pitch-black flaming longsword.

<<20>>
```

</details>

### Step 578: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 579: `Harnessimp: load obj 3429`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 580: `Harnessimp: look breast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Though this piece of armour is worn and dented it looks very usable.

<<20>>
```

</details>

### Step 581: `Harnessimp: drop breast`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a worn and dented breast plate.

<<20>>
```

</details>

### Step 582: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 583: `Harnessimp: load obj 3430`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 584: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
for the altar...

<<20>>
```

</details>

### Step 585: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silver key.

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

### Step 587: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 121, port 121.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 588: `Harnessimp: rngseed 9012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9012.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 589: `Harnessimp: load obj 6600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 590: `Harnessimp: look axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A small label says 'made in Taiwan'.

<<20>>
```

</details>

### Step 591: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a toy axe.

<<20>>
```

</details>

### Step 592: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 593: `Harnessimp: load obj 6601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 594: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
How strange...it's made of ice, but it doesn't melt. It feels pleasantly
cool to the touch.

<<20>>
```

</details>

### Step 595: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pink ice ring.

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

### Step 597: `Harnessimp: load obj 6621`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 598: `Harnessimp: look robe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It radiates an aura of peace and wisdom.  The perfect garb for a teacher.

<<20>>
```

</details>

### Step 599: `Harnessimp: drop robe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a linen robe.

<<20>>
```

</details>

### Step 600: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 601: `Harnessimp: load obj 6622`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 602: `Harnessimp: look broom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's worn and tired, probably from swatting too many children.

<<20>>
```

</details>

### Step 603: `Harnessimp: drop broom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a broom.

<<20>>
```

</details>

### Step 604: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 605: `Harnessimp: load obj 6646`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 606: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's a tight-stoppered glass bottle with a thick amber liquid inside. It
tastes kind of like whiskey.

<<20>>
```

</details>

### Step 607: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an amber potion.

<<20>>
```

</details>

### Step 608: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 609: `Harnessimp: load obj 6647`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 610: `Harnessimp: look gun`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's just a toy...but the point looks kind of sharp.
You'll put your eye out, kid!

<<20>>
```

</details>

### Step 611: `Harnessimp: drop gun`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a toy gun.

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

### Step 613: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 45, port 45.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 614: `Harnessimp: rngseed 9014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9014.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 615: `Harnessimp: load obj 8600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 616: `Harnessimp: look motto`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
'Time on the ground is time wasted.'

<<20>>
```

</details>

### Step 617: `Harnessimp: look bells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These are a set of sturdy leather leggings with small brass bells sewn on.
They look like the leggings worn by Morris dancers.  There is a motto tooled
into the leather.

<<20>>
```

</details>

### Step 618: `Harnessimp: drop bells`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop morris bells.

<<20>>
```

</details>

### Step 619: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 620: `Harnessimp: load obj 8601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 621: `Harnessimp: look handkerchief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is a fine linen handkerchief used for ritual Morris dances.

<<20>>
```

</details>

### Step 622: `Harnessimp: drop handkerchief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a morris handkerchief.

<<20>>
```

</details>

### Step 623: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 624: `Harnessimp: load obj 8602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 625: `Harnessimp: look sash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is a fine linen sash used for ritual Morris dances.

<<20>>
```

</details>

### Step 626: `Harnessimp: drop sash`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a morris sash.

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

### Step 628: `Harnessimp: load obj 8603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 629: `Harnessimp: look stick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Made from the wood of a Yule Tree, this staff is about one meter long and
highly polished.  It looks more like a ritual device than a weapon.

<<20>>
```

</details>

### Step 630: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a morris staff.

<<20>>
```

</details>

### Step 631: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 632: `Harnessimp: rngstat`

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

### Step 634: `Harnessimp: load obj 6513`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 635: `Harnessimp: look note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It seems to be a hot love letter from the Queen.  Unfortunately,
it's not suitable for transmission across a public data network.

<<20>>
```

</details>

### Step 636: `Harnessimp: drop note`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a note.

<<20>>
```

</details>

### Step 637: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 638: `Harnessimp: load obj 6519`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 639: `Harnessimp: look birth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
They are in a circular container, and there are numbers corresponding
to the day that they are to be taken.  You can tell they haven't been
used for a while.

<<20>>
```

</details>

### Step 640: `Harnessimp: drop pills`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box of birth control pills.

<<20>>
```

</details>

### Step 641: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 642: `Harnessimp: load obj 6520`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 643: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (40 lines).

<details><summary>output</summary>

```text
.
* * * Castle Strangelove * * *       __________
 = = ==================== = =        \ Queen's \
      			              \ Bedroom \
                                       \_________\
                                                *
                               __________    ____\_____
     North  Up                 \  Top of \    \ Waiting \
        \   |                   \ Stairs  \----\  Room   \
          \ |                    \_________\    \_________\
  West ---- + ---- East             |
            | \                _____|____
            |   \              \         \
          Down  South           \ Stairs  \    [] - You need the Castle Key
                                 \_________\        to get beyond this point.
                                    |               The Castle Key can be
                               _____|____           found on the Grinning
                               \         \          Dwarves in the Barracks.
                                \ Stairs  \
                                 \_________\    * - You need the Deep Green
                                    |               Key to get beyond this
                __________     _____|____           point.  This key can be
                \ Door to \    \ Inside  \          found on the Wraith in
                 \ Castle  \-[]-\ Castle  \         the wine cellar or on one
                  \_________\    \_________\        of the Dwarven Guards on
                           \                        the Dark path.
                         ____\_____
                         \ Path to \
                          \ Castle  \
                           \_________\
                                    \
                   __________     ____\_____
                   \ Door to \    \ Path to \
                    \ Kingdom \----\ Castle  \
                     \_________\    \_________\
                              \
                           To Dwarven
                             Kingdom

<<20>>
```

</details>

### Step 644: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of Castle Strangelove.

<<20>>
```

</details>

### Step 645: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 646: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 21, port 21.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 647: `Harnessimp: rngseed 9020`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9020.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 648: `Harnessimp: load obj 9302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 649: `Harnessimp: look arm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
These mighty armors have been worn by this immortal, since the ancient time.

<<20>>
```

</details>

### Step 650: `Harnessimp: drop arm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Arm plates of Hercules.

<<20>>
```

</details>

### Step 651: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 652: `Harnessimp: load obj 9304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 653: `Harnessimp: look belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You can immediately see that it belongs to Orion, from the three stars
engraved on it.

<<20>>
```

</details>

### Step 654: `Harnessimp: drop belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Belt of Orion.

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

### Step 656: `Harnessimp: load obj 9306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 657: `Harnessimp: look fleece`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
From a look it resembles the Golden Fleece that exists in the Greek myths.

<<20>>
```

</details>

### Step 658: `Harnessimp: drop fleece`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Fleece of Aries.

<<20>>
```

</details>

### Step 659: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 660: `Harnessimp: load obj 9307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 661: `Harnessimp: look hoof`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is with these hooves that Taurus can stand against Orion's attacks.

<<20>>
```

</details>

### Step 662: `Harnessimp: drop hoof`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Hoof of Taurus.

<<20>>
```

</details>

### Step 663: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 664: `Harnessimp: load obj 9308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 665: `Harnessimp: look mask`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You notice the mask has got two faces, one smiling and the other crying.
You don't know which way you should wear it.

<<20>>
```

</details>

### Step 666: `Harnessimp: drop mask`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Mask of Gemini.

<<20>>
```

</details>

### Step 667: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 668: `Harnessimp: load obj 9309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 669: `Harnessimp: look shell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A shell which is dented in the middle, resulting from the Hercules' mighty
pound when the Crab was still an enemy of Hercules in ancient times.

<<20>>
```

</details>

### Step 670: `Harnessimp: drop shell`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Shell of Cancer.

<<20>>
```

</details>

### Step 671: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 672: `Harnessimp: load obj 9310`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 673: `Harnessimp: look skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A skin made of metal, which was worn by Hercules during his Ten Labours.

<<20>>
```

</details>

### Step 674: `Harnessimp: drop skin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Skin of Leo.

<<20>>
```

</details>

### Step 675: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 676: `Harnessimp: load obj 9311`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 677: `Harnessimp: look bracelet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A bracelet of purity and youth, only worn by selected virgins.

<<20>>
```

</details>

### Step 678: `Harnessimp: drop bracelet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Bracelet of Virgo.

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

### Step 680: `Harnessimp: load obj 9312`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 681: `Harnessimp: look scale`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a shield of justice, used in the ancient battle against injustice.

<<20>>
```

</details>

### Step 682: `Harnessimp: drop scale`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Scale of Libra.

<<20>>
```

</details>

### Step 683: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 684: `Harnessimp: load obj 9313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 685: `Harnessimp: look scale`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a shield of injustice, it picks on the innocent.

<<20>>
```

</details>

### Step 686: `Harnessimp: drop scale`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Scale of Libra.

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

### Step 688: `Harnessimp: load obj 9314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 689: `Harnessimp: look sting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This dreadful weapon put a lot of mortals to death before Scorpio was banished.

<<20>>
```

</details>

### Step 690: `Harnessimp: drop sting`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Sting of Scorpio.

<<20>>
```

</details>

### Step 691: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 692: `Harnessimp: load obj 9315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 693: `Harnessimp: look arrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's an arrow of lightning; it will never miss any target.

<<20>>
```

</details>

### Step 694: `Harnessimp: drop arrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Arrow of Sagittarius.

<<20>>
```

</details>

### Step 695: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 696: `Harnessimp: load obj 9316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 697: `Harnessimp: look bow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The gigantic bow used by the Archer; it is a very powerful weapon.

<<20>>
```

</details>

### Step 698: `Harnessimp: drop bow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Bow of Sagittarius.

<<20>>
```

</details>

### Step 699: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 700: `Harnessimp: load obj 9317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 701: `Harnessimp: look horn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These strange horns are the work of gods, shaped to fit on hands.
They look powerful indeed.

<<20>>
```

</details>

### Step 702: `Harnessimp: drop horns`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Horns of Capricorn.

<<20>>
```

</details>

### Step 703: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 704: `Harnessimp: load obj 9318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 705: `Harnessimp: look vessel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This vessel has been carried by the Water Bearer ever since she came to the
Zodiac.

<<20>>
```

</details>

### Step 706: `Harnessimp: drop vessel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Ancient Vessel of Aquarius.

<<20>>
```

</details>

### Step 707: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 708: `Harnessimp: load obj 9319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 709: `Harnessimp: look tail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This tail can actually be worn by mortals somehow as leggings ... another
work of the gods.

<<20>>
```

</details>

### Step 710: `Harnessimp: drop tail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Titanic Tail of Pisces.

<<20>>
```

</details>

### Step 711: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 712: `Harnessimp: load obj 9320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 713: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This ring belongs to Cassiopeia, queen of the Universe.
Mortals, do not touch!

<<20>>
```

</details>

### Step 714: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Ring of Dignity.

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

### Step 716: `Harnessimp: load obj 9321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 717: `Harnessimp: look sceptre`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You'd better give it back, or the king of the Universe will punish you.

<<20>>
```

</details>

### Step 718: `Harnessimp: drop sceptre`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the Sceptre of Might.

<<20>>
```

</details>

### Step 719: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 720: `Harnessimp: load obj 9322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 721: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It conceals the power of the universe.

<<20>>
```

</details>

### Step 722: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the ring of the universe.

<<20>>
```

</details>

### Step 723: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 724: `Harnessimp: load obj 9328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 725: `Harnessimp: look chains`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They certainly look important!

<<20>>
```

</details>

### Step 726: `Harnessimp: drop chains`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop chains of Andromeda.

<<20>>
```

</details>

### Step 727: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 728: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 123, port 123.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 729: `Harnessimp: rngseed 9022`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9022.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 730: `Harnessimp: load obj 3600`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 731: `Harnessimp: look candlestick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a rather old-looking three-armed candlestick made from pewter.  Its
candles are a yellowish white colour.

<<20>>
```

</details>

### Step 732: `Harnessimp: drop candlestick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a candlestick.

<<20>>
```

</details>

### Step 733: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 734: `Harnessimp: load obj 3601`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 735: `Harnessimp: look brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The bottle is a special 'Dragon Blood' brandy bottle.  Its neck is shaped
like a small dragon's head.  Bottles like these are often worth a small
amount money, even when empty.

<<20>>
```

</details>

### Step 736: `Harnessimp: drop brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a brandy bottle.

<<20>>
```

</details>

### Step 737: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 738: `Harnessimp: load obj 3602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 739: `Harnessimp: look brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The bottle is a special 'Dragon Blood' brandy bottle.  Its neck is shaped
like a small dragon's head.  Bottles like these are often worth some money,
even when empty.

<<20>>
```

</details>

### Step 740: `Harnessimp: drop brandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a brandy bottle.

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

### Step 742: `Harnessimp: load obj 3603`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 743: `Harnessimp: look wheelbarrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a heavy wheelbarrow made from solid oaken planks that have been painted
a dark, green colour.

<<20>>
```

</details>

### Step 744: `Harnessimp: drop wheelbarrow`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wheelbarrow.

<<20>>
```

</details>

### Step 745: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 746: `Harnessimp: load obj 3604`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 747: `Harnessimp: look shovel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a large metal shovel with a solid wooden handle.

<<20>>
```

</details>

### Step 748: `Harnessimp: drop shovel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a shovel.

<<20>>
```

</details>

### Step 749: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 750: `Harnessimp: load obj 3605`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 751: `Harnessimp: look rake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a large metal rake with a solid wooden handle.

<<20>>
```

</details>

### Step 752: `Harnessimp: drop rake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rake.

<<20>>
```

</details>

### Step 753: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 754: `Harnessimp: load obj 3610`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 755: `Harnessimp: look skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The dusty bones are almost brown.  It must have been buried for a very long
time.
A dusty skeleton is in an excellent condition.

<<20>>
```

</details>

### Step 756: `Harnessimp: drop skeleton`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dusty skeleton.

<<20>>
```

</details>

### Step 757: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 758: `Harnessimp: load obj 3611`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 759: `Harnessimp: look amethyst`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has a very deep purple colour.

<<20>>
```

</details>

### Step 760: `Harnessimp: drop amethyst`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a amethyst.

<<20>>
```

</details>

### Step 761: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 762: `Harnessimp: load obj 3612`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 763: `Harnessimp: look pendant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It resembles Thor's hammer and appears to be made of solid silver.

<<20>>
```

</details>

### Step 764: `Harnessimp: drop pendant`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silver pendant.

<<20>>
```

</details>

### Step 765: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 766: `Harnessimp: load obj 3613`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 767: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It has a long, sharp blade that is made entirely from silver.  A small rune
has been engraved on the blade next to the hilt.

<<20>>
```

</details>

### Step 768: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silver dagger.

<<20>>
```

</details>

### Step 769: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 770: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 74, port 74.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 771: `Harnessimp: rngseed 9023`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9023.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 772: `Harnessimp: load obj 8901`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 773: `Harnessimp: look closet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is large, yet gracefully made, obviously of Scandinavian design.

<<20>>
```

</details>

### Step 774: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 775: `Harnessimp: load obj 8903`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 776: `Harnessimp: look powder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
*        *         *
      *      *       *
****   AAAHHHH-TSHOU!   ****
      *      *       *
    *        *         *

<<20>>
```

</details>

### Step 777: `Harnessimp: drop powder`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some black powder.

<<20>>
```

</details>

### Step 778: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 779: `Harnessimp: load obj 8904`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 780: `Harnessimp: look kernel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Look fairly dull...

<<20>>
```

</details>

### Step 781: `Harnessimp: drop kernel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some small yellow kernels.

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

### Step 783: `Harnessimp: load obj 8905`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 784: `Harnessimp: look paper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (33 lines).

<details><summary>output</summary>

```text
It looks old and worn, but You can still make out a faint lettering on it,
written in a strange, alien hand:

o    WARNING! WARNING! WARNING! WARNING! WARNING! WARNING! WARNING!   o
o                                                                     o
o    MSGS: MATRIX CONTROL      TO   SUBSYSTEMS/<ALL>                  o
o    ACT : REQUIRED            T:   NOW                               o
o                                                                     o
o    RECENT DATAQUAKE EVALUATED... EVALUATION FOLLOWS...              o
o    MASSIVE SEGMENTATION HAS OCCURRED... ALL SUBSIDIARY SECTORS      o
o    SHUTDOWN... CENTRAL SHUTDOWN: AUTOMATICS ENGAGED...              o
o                                                                     o
o    DATALEAK DETECTED... DIRECTION:FOREIGN VIRTUAL REALITY, CODENAME o
o    ASSIGNED: 'Midgaard'...                                          o
o    SPECIFIC LOCATION: UNCERTAIN, BEING WITHIN 'Midgaard' SUBSECTOR  o
o    CODENAME ASSIGNED: 'Holy Grove'...                               o
o    BEWARE INTRUSIONS POSSIBLE. ADVISE EXTREME CAUTION...            o
o    .                                                                o
o    .                                                                o
o    .                                                                o
o                                                                     o
o    MSGS: MATRIX CONTROL      TO   SUBSYSTEMS/<Sark>                 o
o                                              <101110101101>         o
o                                              <1101111010101101>     o
o    ACT : URGENT              T:   IMMEDIATE                         o
o                                                                     o
o    INTRUDERS DETECTED IN MAIN MATRIX... DIRECTIVE SEARCH AND        o
o    ELIMINATE...                                                     o
o    .                                                                o
o    .                                                                o
o                                                                     o

<<20>>
```

</details>

### Step 785: `Harnessimp: drop paper`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a crumpled wad of paper.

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

### Step 787: `Harnessimp: load obj 8910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 788: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This oaken staff is very hefty but balanced.

<<20>>
```

</details>

### Step 789: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wooden staff.

<<20>>
```

</details>

### Step 790: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 791: `Harnessimp: load obj 8911`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 792: `Harnessimp: look robe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This robe is rough, but appears quite durable.

<<20>>
```

</details>

### Step 793: `Harnessimp: drop robe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a brown robe.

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

### Step 795: `Harnessimp: rngstat`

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

### Step 796: `Harnessimp: rngseed 9025`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9025.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 797: `Harnessimp: load obj 1302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 798: `Harnessimp: look locker`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You just had the horrid thought that a cadaver might be in there.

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

### Step 800: `Harnessimp: load obj 1304`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 801: `Harnessimp: look pizza`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ahh!  Round Table pizza!  How appropriate.  Any root beer?

<<20>>
```

</details>

### Step 802: `Harnessimp: drop pizza`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a slice of pizza.

<<20>>
```

</details>

### Step 803: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 804: `Harnessimp: load obj 1306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 805: `Harnessimp: look sandwich`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It would look quite tasty if someone had first removed the fingernails!

<<20>>
```

</details>

### Step 806: `Harnessimp: drop sandwich`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a finger sandwich.

<<20>>
```

</details>

### Step 807: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 808: `Harnessimp: load obj 1307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 809: `Harnessimp: look broom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A magical flying broomstick?  Nah!  Not here.

<<20>>
```

</details>

### Step 810: `Harnessimp: drop broom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a straw broom.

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

### Step 812: `Harnessimp: load obj 1369`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 813: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ahh!  Schwepes Sparkling Soda a refreshing drink.

<<20>>
```

</details>

### Step 814: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an effervescent potion.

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

### Step 816: `Harnessimp: load obj 1401`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 817: `Harnessimp: look green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Green dragon scale shirt was made from a poor unfortunate green dragon.

<<20>>
```

</details>

### Step 818: `Harnessimp: drop green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a tight fitting green dragon scale shirt.

<<20>>
```

</details>

### Step 819: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 820: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 48, port 48.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 821: `Harnessimp: rngseed 9026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 822: `Harnessimp: load obj 2117`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 823: `Harnessimp: look pants`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They're worn, but they look suprisingly tough.

<<20>>
```

</details>

### Step 824: `Harnessimp: drop pants`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of black leather pants.

<<20>>
```

</details>

### Step 825: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 826: `Harnessimp: load obj 2119`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 827: `Harnessimp: look bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to be a broken wine bottle, but what do you know about brewing?

<<20>>
```

</details>

### Step 828: `Harnessimp: drop bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a broken bottle.

<<20>>
```

</details>

### Step 829: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 830: `Harnessimp: rngstat`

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

### Step 831: `Harnessimp: rngseed 9028`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9028.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 832: `Harnessimp: load obj 2300`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 833: `Harnessimp: look gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
These gloves are plated with metal plates that provide strength and
protection.

<<20>>
```

</details>

### Step 834: `Harnessimp: drop gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of minotaur combat gloves.

<<20>>
```

</details>

### Step 835: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 836: `Harnessimp: load obj 2305`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 837: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to have pockets inside it.

<<20>>
```

</details>

### Step 838: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pitch black cloak.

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

### Step 840: `Harnessimp: load obj 2307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 841: `Harnessimp: look spiked`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look pretty damaging.

<<20>>
```

</details>

### Step 842: `Harnessimp: drop spiked`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of spiked gauntlets.

<<20>>
```

</details>

### Step 843: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 844: `Harnessimp: load obj 2308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 845: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You look into the depths of the shield and shiver at the evil it contains.

<<20>>
```

</details>

### Step 846: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the shadow shield.

<<20>>
```

</details>

### Step 847: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 848: `Harnessimp: load obj 2309`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 849: `Harnessimp: look nightbringer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The runes "NiGHtBrINgeR" are scrawled along the blade.

<<20>>
```

</details>

### Step 850: `Harnessimp: drop nightbringer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a shortsword named "Nightbringer".

<<20>>
```

</details>

### Step 851: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 852: `Harnessimp: load obj 2313`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 853: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A pure white shield with a gold cross emblazoned across it.

<<20>>
```

</details>

### Step 854: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge tower shield.

<<20>>
```

</details>

### Step 855: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 856: `Harnessimp: load obj 2314`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 857: `Harnessimp: look dawnbringer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The runes "DAwNbRIngER" are scrawled along the handle.

<<20>>
```

</details>

### Step 858: `Harnessimp: drop dawnbringer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge mace named "Dawnbringer".

<<20>>
```

</details>

### Step 859: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 860: `Harnessimp: load obj 2315`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 861: `Harnessimp: look spectacles`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They'll make you look smart.

<<20>>
```

</details>

### Step 862: `Harnessimp: drop spectacles`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of wire rimmed spectacles.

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

### Step 864: `Harnessimp: load obj 2316`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 865: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ring has entwined bands of gold and silver.

<<20>>
```

</details>

### Step 866: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a banded ring.

<<20>>
```

</details>

### Step 867: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 868: `Harnessimp: load obj 2317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 869: `Harnessimp: look globe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Shimmering colors move inside the globe.

<<20>>
```

</details>

### Step 870: `Harnessimp: drop globe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a minor globe of invulnerability.

<<20>>
```

</details>

### Step 871: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 872: `Harnessimp: load obj 2318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 873: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to be simply a gnarled old limb. It feels powerful though.

<<20>>
```

</details>

### Step 874: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a gnarled magius staff.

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

### Step 876: `Harnessimp: load obj 2319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 877: `Harnessimp: look girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to be full of tiny pockets.

<<20>>
```

</details>

### Step 878: `Harnessimp: drop girdle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a girdle of many pouches.

<<20>>
```

</details>

### Step 879: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 880: `Harnessimp: load obj 2322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 881: `Harnessimp: look manual`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It appears to be a book of anatomy and medicine.

<<20>>
```

</details>

### Step 882: `Harnessimp: drop manual`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a manual of healing arts.

<<20>>
```

</details>

### Step 883: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 884: `Harnessimp: load obj 2327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 885: `Harnessimp: look boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look comfortable to walk in.

<<20>>
```

</details>

### Step 886: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop boots of striding.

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

### Step 888: `Harnessimp: load obj 2328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 889: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Smoke rises from it almost like it's made of dry ice.

<<20>>
```

</details>

### Step 890: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an icy white cloak.

<<20>>
```

</details>

### Step 891: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 892: `Harnessimp: load obj 2329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 893: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The runes "FrIgID" are inscribed in the icy staff.

<<20>>
```

</details>

### Step 894: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an ice staff.

<<20>>
```

</details>

### Step 895: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 896: `Harnessimp: load obj 2331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 897: `Harnessimp: look horn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The horn is capped at both ends with gold. Unreadable runes are scrawled on it.

<<20>>
```

</details>

### Step 898: `Harnessimp: drop horn`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the horn of life.

<<20>>
```

</details>

### Step 899: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 900: `Harnessimp: load obj 2333`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 901: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The stone pulses with your own heart beat.

<<20>>
```

</details>

### Step 902: `Harnessimp: drop stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a blood red stone.

<<20>>
```

</details>

### Step 903: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 904: `Harnessimp: load obj 2335`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 905: `Harnessimp: look pack`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks pretty big on the inside.

<<20>>
```

</details>

### Step 906: `Harnessimp: drop pack`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small leather pack.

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

### Step 908: `Harnessimp: load obj 2338`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 909: `Harnessimp: look pants`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look sneaky.

<<20>>
```

</details>

### Step 910: `Harnessimp: drop pants`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of black leather pants.

<<20>>
```

</details>

### Step 911: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 912: `Harnessimp: load obj 2339`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 913: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks just perfect for backstabbing.

<<20>>
```

</details>

### Step 914: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wicked shortsword.

<<20>>
```

</details>

### Step 915: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 916: `Harnessimp: load obj 2340`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 917: `Harnessimp: look globe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Shimmering colors move inside the globe.

<<20>>
```

</details>

### Step 918: `Harnessimp: drop globe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a major globe of invulnerability.

<<20>>
```

</details>

### Step 919: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 920: `Harnessimp: load obj 2345`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 921: `Harnessimp: look axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The runes "DeAtH" are scrawled along the blade.

<<20>>
```

</details>

### Step 922: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop mahn-Tor's Great Axe.

<<20>>
```

</details>

### Step 923: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 924: `Harnessimp: load obj 2346`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 925: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can almost see through it.

<<20>>
```

</details>

### Step 926: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a suit of ethereal plate.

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

### Step 928: `Harnessimp: load obj 2347`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 929: `Harnessimp: look helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can almost see through it.

<<20>>
```

</details>

### Step 930: `Harnessimp: drop helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an ethereal helm.

<<20>>
```

</details>

### Step 931: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 932: `Harnessimp: load obj 2348`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 933: `Harnessimp: look blade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You can almost see through it.

<<20>>
```

</details>

### Step 934: `Harnessimp: drop blade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an ethereal blade.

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

### Step 936: `Harnessimp: load obj 2359`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 937: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The key looks like it was made for royalty.

<<20>>
```

</details>

### Step 938: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a runed key.

<<20>>
```

</details>

### Step 939: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 940: `Harnessimp: load obj 2362`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 941: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sword looks like it would be grasped so that the blade extended along the
forearm of the wielder.

<<20>>
```

</details>

### Step 942: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a kopesh sword.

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

### Step 944: `Harnessimp: load obj 2380`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 945: `Harnessimp: look star`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks damaging.

<<20>>
```

</details>

### Step 946: `Harnessimp: drop star`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge morningstar.

<<20>>
```

</details>

### Step 947: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 948: `Harnessimp: load obj 2381`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 949: `Harnessimp: look spiked`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A band held in the hand that has spikes on the front side.

<<20>>
```

</details>

### Step 950: `Harnessimp: drop spiked`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some huge spiked brass knuckles.

<<20>>
```

</details>

### Step 951: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 952: `Harnessimp: load obj 2382`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 953: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has several keys of different colors on it.

<<20>>
```

</details>

### Step 954: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a multi-colored key ring.

<<20>>
```

</details>

### Step 955: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 956: `Harnessimp: load obj 2390`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 957: `Harnessimp: look gauntlets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They look very "handy".

<<20>>
```

</details>

### Step 958: `Harnessimp: drop gauntlets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop gauntlets of ogre power.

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

### Step 960: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 225, port 225.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 961: `Harnessimp: rngseed 9029`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9029.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 962: `Harnessimp: load obj 8302`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 963: `Harnessimp: look horns`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
These horns appear to be made of adamantite.
<<20>>
```

</details>

### Step 964: `Harnessimp: drop horned`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dark horned helmet.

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

### Step 966: `Harnessimp: load obj 8307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 967: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
It looks really disgusting and doesn't smell very nice either.
<<20>>
```

</details>

### Step 968: `Harnessimp: drop green`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a murky green potion.

<<20>>
```

</details>

### Step 969: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 970: `Harnessimp: rngstat`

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

### Step 971: `Harnessimp: rngseed 9030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9030.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 972: `Harnessimp: load obj 8000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 973: `Harnessimp: look spit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A standard weapon in Mega-City One.  It uses general
purpose ammunition.

<<20>>
```

</details>

### Step 974: `Harnessimp: drop spitgun`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a spit gun.

<<20>>
```

</details>

### Step 975: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 976: `Harnessimp: load obj 8001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 977: `Harnessimp: look knee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a set of Grak Brothers knee pads.  They are currently
popular with the juve and punk gangs.

<<20>>
```

</details>

### Step 978: `Harnessimp: drop knee`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a set of knee pads.

<<20>>
```

</details>

### Step 979: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 980: `Harnessimp: load obj 8002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 981: `Harnessimp: look stooky`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Stooky glands are known for the restorative properties.

<<20>>
```

</details>

### Step 982: `Harnessimp: drop stooky`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a stooky gland.

<<20>>
```

</details>

### Step 983: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 984: `Harnessimp: load obj 8003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 985: `Harnessimp: look lawgiver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The standard weapon for the city's Judges.  It uses general
high explosive ammunition.

<<20>>
```

</details>

### Step 986: `Harnessimp: drop lawgiver`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a lawgiver.

<<20>>
```

</details>

### Step 987: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 988: `Harnessimp: load obj 8004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 989: `Harnessimp: look safe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This safe looks like not even a Sov-Cit Nuke could open it.
You better find the code box.

<<20>>
```

</details>

### Step 990: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 991: `Harnessimp: load obj 8005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 992: `Harnessimp: look code`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The box looks like some kind of access device.

<<20>>
```

</details>

### Step 993: `Harnessimp: drop code`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a code box.

<<20>>
```

</details>

### Step 994: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 995: `Harnessimp: load obj 8006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 996: `Harnessimp: look bashball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is the same type of bat used by the little spuggers
to play bashball.

<<20>>
```

</details>

### Step 997: `Harnessimp: drop bashball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bashball bat.

<<20>>
```

</details>

### Step 998: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 999: `Harnessimp: load obj 8007`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1000: `Harnessimp: look vibroblade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Obviously of alien manufacture, this blade enhances fighting
and survival skills.

<<20>>
```

</details>

### Step 1001: `Harnessimp: drop vibroblade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the vibroblade.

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

### Step 1003: `Harnessimp: load obj 8008`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1004: `Harnessimp: look vacuum`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This vacuum looks well built and will last you many years of
cleaning pleasure.

<<20>>
```

</details>

### Step 1005: `Harnessimp: drop vacuum`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a Hoover vacuum cleaner.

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

### Step 1007: `Harnessimp: load obj 8009`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1008: `Harnessimp: look knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a knife. 'Nuff said. (Marvel joke).

<<20>>
```

</details>

### Step 1009: `Harnessimp: drop knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a knife.

<<20>>
```

</details>

### Step 1010: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1011: `Harnessimp: load obj 8010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1012: `Harnessimp: look noodle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like a noodle freshly made at the Olive Garden.

<<20>>
```

</details>

### Step 1013: `Harnessimp: drop wet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wet noodle.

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

### Step 1015: `Harnessimp: load obj 8011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1016: `Harnessimp: look judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a standard Justice Hall issue club.  Many a Perp's
head has been bashed with this baby.

<<20>>
```

</details>

### Step 1017: `Harnessimp: drop judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a Judge's club.

<<20>>
```

</details>

### Step 1018: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1019: `Harnessimp: load obj 8012`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1020: `Harnessimp: look vault`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The key looks like it could be useful.

<<20>>
```

</details>

### Step 1021: `Harnessimp: drop vault`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a vault key.

<<20>>
```

</details>

### Step 1022: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1023: `Harnessimp: load obj 8013`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1024: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like it fits a slot somewhere.

<<20>>
```

</details>

### Step 1025: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a key card.

<<20>>
```

</details>

### Step 1026: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1027: `Harnessimp: load obj 8014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1028: `Harnessimp: look judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a head judge Justice Hall issue club.  Many a Perp's
head has been bashed with this baby.

<<20>>
```

</details>

### Step 1029: `Harnessimp: drop judge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a Judge's club.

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

### Step 1031: `Harnessimp: rngstat`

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

### Step 1032: `Harnessimp: rngseed 9031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9031.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1033: `Harnessimp: load obj 3500`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1034: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks heavier than your average short sword, but it could use some oiling.

<<20>>
```

</details>

### Step 1035: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a goblin's short sword.

<<20>>
```

</details>

### Step 1036: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1037: `Harnessimp: load obj 3501`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1038: `Harnessimp: look spear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This used to be a boar spear, but it has been used for more dangerous game.

<<20>>
```

</details>

### Step 1039: `Harnessimp: drop spear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a long spear.

<<20>>
```

</details>

### Step 1040: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1041: `Harnessimp: load obj 3504`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1042: `Harnessimp: look bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This bracer is covered with runes of protection and luck in combat.

<<20>>
```

</details>

### Step 1043: `Harnessimp: drop bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an enchanted leather bracer.

<<20>>
```

</details>

### Step 1044: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1045: `Harnessimp: load obj 3505`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1046: `Harnessimp: look knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's very sharp, you suspect this knife is more effective than many swords.
It appears to be of elvish origins, and is made of finely crafted mithril,
with a stylized ivory hilt.

<<20>>
```

</details>

### Step 1047: `Harnessimp: drop knife`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rune-covered knife.

<<20>>
```

</details>

### Step 1048: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1049: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1050: `Harnessimp: rngseed 9032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9032.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1051: `Harnessimp: load obj 5306`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1052: `Harnessimp: look fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
You see the most beautiful fountain in the world.  The white marble glistens
as sunlight hits its wet surfaces.  Fish swim around in the inner fountain, and
an exterior fountain is reserved just for drinking.

<<20>>
```

</details>

### Step 1053: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1054: `Harnessimp: load obj 5307`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1055: `Harnessimp: look desk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The sea shell desk here is just gorgeous.  The creamy white of the table
surface makes you dream of being in a pool swimming among mermaids.

<<20>>
```

</details>

### Step 1056: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1057: `Harnessimp: load obj 5308`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1058: `Harnessimp: look cabinet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
A cabinet made of oak and mahogany, this piece of woodmanship is just splendid
to view.  The wood is varnished with a very strong stain that looks as if it
would last longer than the cabinet itself.

<<20>>
```

</details>

### Step 1059: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1060: `Harnessimp: load obj 5317`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1061: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a sword of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1062: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial sword.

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

### Step 1064: `Harnessimp: load obj 5318`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1065: `Harnessimp: look mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a mace of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1066: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial mace.

<<20>>
```

</details>

### Step 1067: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1068: `Harnessimp: load obj 5319`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1069: `Harnessimp: look chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a chest plate of great craftsmanship.  Stamped on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1070: `Harnessimp: drop chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial chest plate.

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

### Step 1072: `Harnessimp: load obj 5320`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1073: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a shield of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1074: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial shield.

<<20>>
```

</details>

### Step 1075: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1076: `Harnessimp: load obj 5321`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1077: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cloak of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1078: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial cloak.

<<20>>
```

</details>

### Step 1079: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1080: `Harnessimp: load obj 5322`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1081: `Harnessimp: look helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a helm of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1082: `Harnessimp: drop helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial helm.

<<20>>
```

</details>

### Step 1083: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1084: `Harnessimp: load obj 5323`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1085: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see plate leggings of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1086: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of imperial plate leggings.

<<20>>
```

</details>

### Step 1087: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1088: `Harnessimp: load obj 5324`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1089: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see plate boots of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1090: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of imperial plate boots.

<<20>>
```

</details>

### Step 1091: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1092: `Harnessimp: load obj 5325`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1093: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see plate gloves of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1094: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of imperial plate gloves.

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

### Step 1096: `Harnessimp: load obj 5326`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1097: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see plate sleeves of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1098: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of imperial plate sleeves.

<<20>>
```

</details>

### Step 1099: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1100: `Harnessimp: load obj 5327`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1101: `Harnessimp: look cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cape of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1102: `Harnessimp: drop cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial cape.

<<20>>
```

</details>

### Step 1103: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1104: `Harnessimp: load obj 5328`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1105: `Harnessimp: look belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a belt of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1106: `Harnessimp: drop belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial belt.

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

### Step 1108: `Harnessimp: load obj 5329`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1109: `Harnessimp: look metal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a metal bracer of great craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1110: `Harnessimp: drop metal`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial metal bracer.

<<20>>
```

</details>

### Step 1111: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1112: `Harnessimp: load obj 5331`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1113: `Harnessimp: look banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is the official Merc war banner to see you through the darkest realm!

<<20>>
```

</details>

### Step 1114: `Harnessimp: drop imperial`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an imperial war banner.

<<20>>
```

</details>

### Step 1115: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1116: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 102, port 102.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1117: `Harnessimp: rngseed 9034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1118: `Harnessimp: load obj 4000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1119: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It feels heavy.

<<20>>
```

</details>

### Step 1120: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a yellow and green ring.

<<20>>
```

</details>

### Step 1121: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1122: `Harnessimp: load obj 4001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1123: `Harnessimp: look corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Ew.  This must have been the mapper that was lost in Moria.  His rotted hand
still clutches a partially digested map...

<<20>>
```

</details>

### Step 1124: `Harnessimp: drop corpse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a corpse.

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

### Step 1126: `Harnessimp: load obj 4003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1127: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's old and rusted, but it still has a good edge.

<<20>>
```

</details>

### Step 1128: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a rusty dagger.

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

### Step 1130: `Harnessimp: load obj 4005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1131: `Harnessimp: look club`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is the biggest club you have ever seen!  The giant didn't even bother to
trim the roots off the end.

<<20>>
```

</details>

### Step 1132: `Harnessimp: drop club`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge club.

<<20>>
```

</details>

### Step 1133: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1134: `Harnessimp: load obj 4006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1135: `Harnessimp: look furs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
They're heavy and smelly and would probably slow you down...but they do look
like good armor.

<<20>>
```

</details>

### Step 1136: `Harnessimp: drop furs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some smelly furs.

<<20>>
```

</details>

### Step 1137: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1138: `Harnessimp: load obj 4050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1139: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks rather strange!

<<20>>
```

</details>

### Step 1140: `Harnessimp: drop potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a purple potion.

<<20>>
```

</details>

### Step 1141: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1142: `Harnessimp: load obj 4052`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1143: `Harnessimp: look mushroom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Let's put it this way - I wouldn't eat it !

<<20>>
```

</details>

### Step 1144: `Harnessimp: drop mushroom`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a mushroom.

<<20>>
```

</details>

### Step 1145: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1146: `Harnessimp: load obj 4053`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1147: `Harnessimp: look dirk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
It's a medium sized, beautifully crafted dirk made from grey alloy.
Its blade is double-edged and very thin ... this looks like a good
thieves weapon.

<<20>>
```

</details>

### Step 1148: `Harnessimp: drop dirk`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a thieves dirk.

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

### Step 1150: `Harnessimp: load obj 4054`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1151: `Harnessimp: look axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It has an edge sharp enough to cut a passing thought. A good find, this.

<<20>>
```

</details>

### Step 1152: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a war axe.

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

### Step 1154: `Harnessimp: load obj 4055`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1155: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's much heavier than a long sword, but not as well balanced.

<<20>>
```

</details>

### Step 1156: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a broad sword.

<<20>>
```

</details>

### Step 1157: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1158: `Harnessimp: load obj 4056`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1159: `Harnessimp: look flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's a stout wooden rod with two spiked balls attached, each weighing over 2
pounds.  It's a little worn for wear, but looks most painful.

<<20>>
```

</details>

### Step 1160: `Harnessimp: drop flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a two-headed flail.

<<20>>
```

</details>

### Step 1161: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1162: `Harnessimp: load obj 4057`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1163: `Harnessimp: look mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
A metal shaft mounted with an iron head, shaped into armor-shattering form.

<<20>>
```

</details>

### Step 1164: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a heavy iron mace.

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

### Step 1166: `Harnessimp: load obj 4058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1167: `Harnessimp: look falchion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's curved like a scimitar, only with no recurved blade and a tip designed
for piercing as well as slashing.

<<20>>
```

</details>

### Step 1168: `Harnessimp: drop falchion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a falchion.

<<20>>
```

</details>

### Step 1169: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1170: `Harnessimp: load obj 4059`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1171: `Harnessimp: look voulge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It looks a lot like a staff with a pruning knife tied to the end, but it's
quite effective.

<<20>>
```

</details>

### Step 1172: `Harnessimp: drop voulge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a voulge.

<<20>>
```

</details>

### Step 1173: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1174: `Harnessimp: load obj 4100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1175: `Harnessimp: look blade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You'll become as evil as the weapon, if you use it!

<<20>>
```

</details>

### Step 1176: `Harnessimp: drop blade`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the black demon blade.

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

### Step 1178: `Harnessimp: load obj 4102`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1179: `Harnessimp: look scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks informative.

<<20>>
```

</details>

### Step 1180: `Harnessimp: drop scroll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a scroll which reads "ysafg".

<<20>>
```

</details>

### Step 1181: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1182: `Harnessimp: load obj 4103`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1183: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It wasn't meant to be food, - Certainly not for humans.

<<20>>
```

</details>

### Step 1184: `Harnessimp: drop slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a green slime mold.

<<20>>
```

</details>

### Step 1185: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1186: `Harnessimp: load obj 4104`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1187: `Harnessimp: look slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It wasn't meant to be food, - Certainly not for humans.

<<20>>
```

</details>

### Step 1188: `Harnessimp: drop slime`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a green slime mold.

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

### Step 1190: `Harnessimp: load obj 4105`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1191: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It's a superb weapon for warrior or mage.

<<20>>
```

</details>

### Step 1192: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an iron-shod staff.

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

### Step 1194: `Harnessimp: load obj 4150`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1195: `Harnessimp: look potion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks healthy.

<<20>>
```

</details>

### Step 1196: `Harnessimp: drop black`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a black potion.

<<20>>
```

</details>

### Step 1197: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1198: `Harnessimp: load obj 4151`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1199: `Harnessimp: look runes`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The runes says : Funthark.

<<20>>
```

</details>

### Step 1200: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see it has some sort of runes on it.

<<20>>
```

</details>

### Step 1201: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a heavy oak staff.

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

### Step 1203: `Harnessimp: load obj 4152`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1204: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like an excellent weapon for thieves.

<<20>>
```

</details>

### Step 1205: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a light silver dagger.

<<20>>
```

</details>

### Step 1206: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1207: `Harnessimp: load obj 4153`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1208: `Harnessimp: look star`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's a huge length of wood studded with iron spikes and bands. You wouldn't
want to meet this in a dark alley...

<<20>>
```

</details>

### Step 1209: `Harnessimp: drop star`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a morning star.

<<20>>
```

</details>

### Step 1210: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1211: `Harnessimp: load obj 4154`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1212: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text
.
    * * * MORIA - Map 2 * * *
     = = =============== = =

Maze--Maze
 |     |    (Map 1)
 |    Maze--Tunnel*
 |
Maze--Maze--Maze--Maze
              |
     Large--Large
     Cave   Cave
      |       |
     Large--Large--Tunnel--End of
     Cave    Cave    |     Tunnel
                   *Hole
                  (Map 3)

<<20>>
```

</details>

### Step 1213: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the second level of Moria.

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

### Step 1215: `Harnessimp: load obj 4155`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1216: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (35 lines).

<details><summary>output</summary>

```text
.
                                                   (Map 1*)
                             Long                     |
        Tunnel----Tunnel----Tunnel--Tunnel--Tunnel--Tunnel
          |                   |
          |                  Gold--Gold
          |                  Cave  Cave
          |                   |      |
          |                  Gold--Gold---Passage
          |                  Cave  Cave      |
          |                   |           Passage--Tunnel--Tunnel--Tunnel
          |          Dark*---Gold            |
          |         Passage  Cave            |     Secret
          |                               Passage  Chamber
          |                      Hole        |       |
          |                        |      Passage  Secret
        Large   Large   Large    Small       |     Chamber--Cave--Cave
        Tunnel--Tunnel--Tunnel--Passage      |                |      |
          |                        |      Passage-----------Cave--Cave
          |                       Long
          |                      Tunnel
         Wet    Small  Small       |
        Tunnel--Maze---Maze   Inscription
          |       |      |         |
         Wet    Small--Small-----Small
        Tunnel  Maze   Maze      Maze
          |       |                |
          |      Wet    Wet      End of
        Water    Maze---Maze-----Tunnel
          |       |      |
        Water---Water  End of
                       Maze*
                      (Map 2)

<<20>>
```

</details>

### Step 1217: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a map of the third level of Moria.

<<20>>
```

</details>

### Step 1218: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1219: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 188, port 188.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1220: `Harnessimp: rngseed 9035`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9035.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1221: `Harnessimp: load obj 9579`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1222: `Harnessimp: look wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a small engraved storm cloud at the base of this wand.

<<20>>
```

</details>

### Step 1223: `Harnessimp: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a grey-silver wand.

<<20>>
```

</details>

### Step 1224: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1225: `Harnessimp: load obj 9580`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1226: `Harnessimp: look wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You see a shape slowly fading into exsistance at the base of this wand.

<<20>>
```

</details>

### Step 1227: `Harnessimp: drop wand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wand of glinting yellow.

<<20>>
```

</details>

### Step 1228: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1229: `Harnessimp: load obj 9585`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1230: `Harnessimp: look fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Well, then pen IS mightier than the sword...

<<20>>
```

</details>

### Step 1231: `Harnessimp: drop fountain`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a fountain pen.

<<20>>
```

</details>

### Step 1232: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1233: `Harnessimp: load obj 9602`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1234: `Harnessimp: look pearl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It's a nicely-formed pearl, should be worth a fair amount at the jewellers.
You look around to see if there are any others nearby.

<<20>>
```

</details>

### Step 1235: `Harnessimp: drop pearl`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a beautiful white pearl.

<<20>>
```

</details>

### Step 1236: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1237: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27, port 27.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1238: `Harnessimp: rngseed 9036`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9036.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1239: `Harnessimp: load obj 9000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1240: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is an extremely long and heavy sword, with many magical runes inscribed
on it.  It glows with the power of Primus, Lord of the Plane of Nirvana.

<<20>>
```

</details>

### Step 1241: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop THE long sword.

<<20>>
```

</details>

### Step 1242: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1243: `Harnessimp: load obj 9001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1244: `Harnessimp: look moonstone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Looking into the smooth surface of this moonstone, you feel strangely at
peace and balance with the world around you.

<<20>>
```

</details>

### Step 1245: `Harnessimp: drop moonstone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a luminescent moonstone.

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

### Step 1247: `Harnessimp: rngstat`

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

### Step 1248: `Harnessimp: rngseed 9038`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9038.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1249: `Harnessimp: load obj 928`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1250: `Harnessimp: look map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (45 lines).

<details><summary>output</summary>

```text
.
                              The Secret Map Of
                               *****OLYMPUS*****

                                   (Hermes)
                                   Bedroom    The Portal
                                      |           |
                                   Northern  Hall of Gods
                                     Hall    /
                        Western       |    /    Eastern
              Bedroom----Hall----Second Floor----Hall----Bedroom
              (Hera)            /     |                 (Poseidon)
                         Stairway  Southern
          (Prometheus)       |       Hall                    North
              Cell    /Throne Room    |                        |  /Up
                |   /     (Zeus)   Bedroom                     |/
       Cell-Dungeon-Cell     |                          West---+---East
  (Chimera)(Jailor)(Chimera) |                                /|
                             |                          Down/  |
                  Kitchen    |     Stable                    South
        (Odin)       |       |       |       (Ra)
        Guest     Western  Castle  Eastern   Guest      ()Mob Location
       Quarters----Wing----Entry----Wing----Quarters
                     |       |       |
                  Storage   Z|   Storage Room
                   Room     e|
                            u|  Believer
                            s|     |    (Hephaestus)
                             |  Planning---Smithy
                            S|  Room(Ares)   |
                            t|               |  (Clive)
                 (Alchemist) +--Ares Street--+--Weapon
                    Mystery  |               |   Shop
                    Shop-----+               |
                             |            Armoury
                   Residence-+-Residence  (Samuel)
                   (Apollo)  |  (Athena)
                             |
             (Julius)Bakery--+
                             |
                       **Entrance**
                            /
                      Mountain

<<20>>
```

</details>

### Step 1251: `Harnessimp: drop map`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a secret map of Olympus.

<<20>>
```

</details>

### Step 1252: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1253: `Harnessimp: rngstat`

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

### Step 1254: `Harnessimp: rngseed 9039`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9039.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1255: `Harnessimp: load obj 8700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1256: `Harnessimp: look egyptian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The mace is formed from solid brass, and engraved in strange hieroglyphs.

<<20>>
```

</details>

### Step 1257: `Harnessimp: drop egyptian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an egyptian mace.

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

### Step 1259: `Harnessimp: load obj 8701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1260: `Harnessimp: look sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The robes are colored a sandy off-white, and are in fact caked and covered
with sand as well.  You don't seem to be able to remove all of the sand, no
matter how much you try.

<<20>>
```

</details>

### Step 1261: `Harnessimp: drop sand`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop sand-colored robes.

<<20>>
```

</details>

### Step 1262: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1263: `Harnessimp: load obj 8702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1264: `Harnessimp: look obsidian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The blade of the dirk is black, glassy obsidian, chipped razor sharp.

<<20>>
```

</details>

### Step 1265: `Harnessimp: drop obsidian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an obsidian dirk.

<<20>>
```

</details>

### Step 1266: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1267: `Harnessimp: load obj 8703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1268: `Harnessimp: look cloth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The turban used to be white cloth, now it is covered with oil and dirt from
the head and hair of its previous owner, who must not have bathed much.

<<20>>
```

</details>

### Step 1269: `Harnessimp: drop cloth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a dirty cloth turban.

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

### Step 1271: `Harnessimp: load obj 8704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1272: `Harnessimp: look cloth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The cloth wrappings are old, wrinkled, and stink of embalming fluid.

<<20>>
```

</details>

### Step 1273: `Harnessimp: drop cloth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some cloth wrappings.

<<20>>
```

</details>

### Step 1274: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1275: `Harnessimp: load obj 8705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1276: `Harnessimp: look bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The bottle is dusty and the fluid has a strange sickly-sweet smell to it.

<<20>>
```

</details>

### Step 1277: `Harnessimp: drop bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bottle of embalming fluid.

<<20>>
```

</details>

### Step 1278: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1279: `Harnessimp: load obj 8706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1280: `Harnessimp: look jar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The jar is sticky and smells really bad.

<<20>>
```

</details>

### Step 1281: `Harnessimp: drop jar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a jar of formaldehyde.

<<20>>
```

</details>

### Step 1282: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1283: `Harnessimp: load obj 8707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1284: `Harnessimp: look ball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The ball of fire is hot to the touch and very very bright.

<<20>>
```

</details>

### Step 1285: `Harnessimp: drop ball`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small hot ball of fire.

<<20>>
```

</details>

### Step 1286: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1287: `Harnessimp: load obj 8708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1288: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The scimitar is formed from solid stone, chipped and carved to perfection,
with a sharp, cold blade that is marred only by a few nicks here and there.

<<20>>
```

</details>

### Step 1289: `Harnessimp: drop stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a stone scimitar.

<<20>>
```

</details>

### Step 1290: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1291: `Harnessimp: load obj 8709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1292: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The key is made from stone, but is otherwise unremarkable.

<<20>>
```

</details>

### Step 1293: `Harnessimp: drop stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a stone key.

<<20>>
```

</details>

### Step 1294: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1295: `Harnessimp: load obj 8710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1296: `Harnessimp: look stone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
The sarcophagus is engraved on the sides with the images of pharoahs,
great wars fought long ago, mighty pyramids being constructed...

A raised image atop the sarcophagus is formed in the visage of one of
the mighty pharoahs, painted in gold and studded with precious gems.

You see a small keyhole in the side of the sarcophagus.

<<20>>
```

</details>

### Step 1297: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1298: `Harnessimp: load obj 8711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1299: `Harnessimp: look dust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The dust is old.  As you sift it through your hands you find tiny chips
of aged bone inside -- it must be the ancient remains of something.

<<20>>
```

</details>

### Step 1300: `Harnessimp: drop dust`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some ancient dust.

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

### Step 1302: `Harnessimp: load obj 8712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1303: `Harnessimp: look scarab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The scarab is intricately detailed, down to the tiny hairs on its
insectile legs and the faceting of the emeralds in its eyes.

<<20>>
```

</details>

### Step 1304: `Harnessimp: drop scarab`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small emerald scarab.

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

### Step 1306: `Harnessimp: load obj 8713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1307: `Harnessimp: look lamp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The lamp is quite old and tarnished.  You rub at it to get some of the
grime off, but it doesn't seem like anybody is home.

<<20>>
```

</details>

### Step 1308: `Harnessimp: drop lamp`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the lamp.

<<20>>
```

</details>

### Step 1309: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1310: `Harnessimp: load obj 8714`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1311: `Harnessimp: look ankh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ankh is a small brass symbol of an ancient religion.
It glows with a soft bright light that is soothing to you.

<<20>>
```

</details>

### Step 1312: `Harnessimp: drop ankh`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an ankh.

<<20>>
```

</details>

### Step 1313: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1314: `Harnessimp: load obj 8715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1315: `Harnessimp: look book`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The book has well-worn pages, containing many befuddling riddles
to surprise, confuse, and amuse you.  You find yourself bewildered
by its contents and put it down to sort your head out.

<<20>>
```

</details>

### Step 1316: `Harnessimp: drop book`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a book of riddles.

<<20>>
```

</details>

### Step 1317: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1318: `Harnessimp: load obj 8716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1319: `Harnessimp: look lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The massive paw has straps on it formed of bronze, so that it will
fit snugly over your hand.  As you put it on, it melds with your hand,
becoming an extension of your arm.

<<20>>
```

</details>

### Step 1320: `Harnessimp: drop lion`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a lion's paw.

<<20>>
```

</details>

### Step 1321: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1322: `Harnessimp: load obj 8717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1323: `Harnessimp: look answer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You cannot decipher the strange hieroglyphics that cover the
sheet of parchment.

<<20>>
```

</details>

### Step 1324: `Harnessimp: drop answer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the answer.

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

### Step 1326: `Harnessimp: load obj 8718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1327: `Harnessimp: look treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The treasure is incredibly large, filled with gold coins and valuables, more
wealth than you could ever possibly imagine accumulated in one place.

<<20>>
```

</details>

### Step 1328: `Harnessimp: drop treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the treasure of the sphinx.

<<20>>
```

</details>

### Step 1329: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1330: `Harnessimp: load obj 8719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1331: `Harnessimp: look pile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You think you see some coins and valuables glinting amongst the grains of sand.

<<20>>
```

</details>

### Step 1332: `Harnessimp: drop pile`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pile of sand.

<<20>>
```

</details>

### Step 1333: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1334: `Harnessimp: load obj 8720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1335: `Harnessimp: look curse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Rumor has it that whomever disturbs the grave of the mummy shall be
cursed for all eternity, and that the descendents of that person shall
likewise be cursed for ten generations to follow.

<<20>>
```

</details>

### Step 1336: `Harnessimp: drop curse`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the curse of the mummy.

<<20>>
```

</details>

### Step 1337: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1338: `Harnessimp: load obj 8721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1339: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The elixir is deceptively small.  Something tells you that its
contents are truly quite potent.  Perhaps too potent for ordinary
mortals to attempt to consume.

<<20>>
```

</details>

### Step 1340: `Harnessimp: drop small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small elixir.

<<20>>
```

</details>

### Step 1341: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1342: `Harnessimp: load obj 8722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1343: `Harnessimp: look golden`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This beautiful mask was shaped from solid gold and magically enchanted
to perfectly fit the face of any who choose to wear it, its golden features
and turquoise highlights even moving to match the expressions of the face
of the wearer.

<<20>>
```

</details>

### Step 1344: `Harnessimp: drop golden`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a golden mask.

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

### Step 1346: `Harnessimp: load obj 8723`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1347: `Harnessimp: look diamond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
Aha!

You see a multifaceted gemstone, which strangely reflects no
light, making it very hard to see when it lies on the ground.

<<20>>
```

</details>

### Step 1348: `Harnessimp: drop diamond`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the diamond.

<<20>>
```

</details>

### Step 1349: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1350: `Harnessimp: load obj 8724`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1351: `Harnessimp: look sun`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
This small brass shaft is a holy weapon used by the ancient people of
this land to defend against the deadliest of foes.  It shines with the
brilliant blazing light of the sun.

<<20>>
```

</details>

### Step 1352: `Harnessimp: drop sun`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a blazing sun wand.

<<20>>
```

</details>

### Step 1353: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1354: `Harnessimp: load obj 8725`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1355: `Harnessimp: look sandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The ring is small, smooth, sandy-colored and unremarkable, save that
it gives off a continuous low humming noise that tickles your fingertips.

<<20>>
```

</details>

### Step 1356: `Harnessimp: drop sandy`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a sandy-colored ring.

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

### Step 1358: `Harnessimp: load obj 8726`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1359: `Harnessimp: look golden`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The golden sphinx is incredibly detailed and very small, fitting easily
into the palm of your hand.  You can even make out the expression
of wisdom and peace on its face.

<<20>>
```

</details>

### Step 1360: `Harnessimp: drop golden`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small golden sphinx.

<<20>>
```

</details>

### Step 1361: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1362: `Harnessimp: load obj 8727`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1363: `Harnessimp: look sphinxian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
These magically fashioned leggings impart the strength and stamina
of the mightiest of the ancient sphinxes.  You feel ancient power
emanating from them; they seem to be almost alive.

<<20>>
```

</details>

### Step 1364: `Harnessimp: drop spinhxian`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of sphinxian leggings.

<<20>>
```

</details>

### Step 1365: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1366: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 178, port 178.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1367: `Harnessimp: rngseed 9041`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9041.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1368: `Harnessimp: load obj 7200`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1369: `Harnessimp: look devil`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is indeed a mysterious rod.  It is dark black at the base but has four
very sharp purple tentacles at the end.

<<20>>
```

</details>

### Step 1370: `Harnessimp: drop rod`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the devil rod.

<<20>>
```

</details>

### Step 1371: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1372: `Harnessimp: load obj 7201`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1373: `Harnessimp: look large`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The mace is pretty large with a weight of 10 lbs.  The head is actually four
purple tentacles tied together.

<<20>>
```

</details>

### Step 1374: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the large mace.

<<20>>
```

</details>

### Step 1375: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1376: `Harnessimp: load obj 7202`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1377: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This weapon doesn't look like it does a lot of damage, but then you never know.
It consists of a black handle and a purple head.

<<20>>
```

</details>

### Step 1378: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the small mace.

<<20>>
```

</details>

### Step 1379: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1380: `Harnessimp: load obj 7206`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1381: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You read the number '666'.

<<20>>
```

</details>

### Step 1382: `Harnessimp: look white`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The skull has two small horns in the forehead. You notice some writing on
the inside.

<<20>>
```

</details>

### Step 1383: `Harnessimp: drop skull`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a strange white skull.

<<20>>
```

</details>

### Step 1384: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1385: `Harnessimp: load obj 7208`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1386: `Harnessimp: look letters`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It reads 'Hold me'.

<<20>>
```

</details>

### Step 1387: `Harnessimp: look small`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The small stick does not look interesting at all.  But just as you are going
to throw it away you notice some small letters.

<<20>>
```

</details>

### Step 1388: `Harnessimp: drop stick`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small stick.

<<20>>
```

</details>

### Step 1389: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1390: `Harnessimp: load obj 7209`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1391: `Harnessimp: look The`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1392: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of muddy boots.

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

### Step 1394: `Harnessimp: load obj 7210`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1395: `Harnessimp: look treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This looks like a whole lot of coins.

<<20>>
```

</details>

### Step 1396: `Harnessimp: drop treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge treasure.

<<20>>
```

</details>

### Step 1397: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1398: `Harnessimp: load obj 7216`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1399: `Harnessimp: look claw`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This big claw looks like a part of a dragon.

<<20>>
```

</details>

### Step 1400: `Harnessimp: drop claw`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a red dragon claw.

<<20>>
```

</details>

### Step 1401: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1402: `Harnessimp: load obj 7217`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1403: `Harnessimp: look plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the breast plate you notice a relief of large rose. The metal seems to be
some kind of silver or platinum.

<<20>>
```

</details>

### Step 1404: `Harnessimp: drop plate`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery breast plate.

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

### Step 1406: `Harnessimp: load obj 7218`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1407: `Harnessimp: look leg`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They seem to be made from silver or platinum.  You see the outline of a rose.

<<20>>
```

</details>

### Step 1408: `Harnessimp: drop plates`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some silvery leg plates.

<<20>>
```

</details>

### Step 1409: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1410: `Harnessimp: load obj 7219`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1411: `Harnessimp: look gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The gloves are made of silver threads.

<<20>>
```

</details>

### Step 1412: `Harnessimp: drop gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of silvery gloves.

<<20>>
```

</details>

### Step 1413: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1414: `Harnessimp: load obj 7220`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1415: `Harnessimp: look helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The helmet is made from platinum or silver and has a white fur brush attached
on the top.

<<20>>
```

</details>

### Step 1416: `Harnessimp: drop helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a silvery helmet.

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

### Step 1418: `Harnessimp: load obj 7221`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1419: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
On the shield you see a clear and perfect painting of a dark red rose on a white
background. You also notice the inscription :'Pax Est Sanctuum'.

<<20>>
```

</details>

### Step 1420: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the shield of the rose.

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

### Step 1422: `Harnessimp: load obj 7222`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1423: `Harnessimp: look boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
The boots are made from a silvery metal.

<<20>>
```

</details>

### Step 1424: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of silvery boots.

<<20>>
```

</details>

### Step 1425: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1426: `Harnessimp: load obj 7223`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1427: `Harnessimp: look plates`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
They seem to be made from silver or platinum. You see the outline of a rose.

<<20>>
```

</details>

### Step 1428: `Harnessimp: drop plates`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop some silvery arm plates.

<<20>>
```

</details>

### Step 1429: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1430: `Harnessimp: load obj 7224`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1431: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is a very fine made cloak from an unknown material, in a bright white
color.

<<20>>
```

</details>

### Step 1432: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a white cloak.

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

### Step 1434: `Harnessimp: load obj 7298`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1435: `Harnessimp: look treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Looks like a LOT of coins.

<<20>>
```

</details>

### Step 1436: `Harnessimp: drop treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge treasure.

<<20>>
```

</details>

### Step 1437: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1438: `Harnessimp: load obj 7299`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1439: `Harnessimp: look short`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is a very nice little weapon.

<<20>>
```

</details>

### Step 1440: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a short sword.

<<20>>
```

</details>

### Step 1441: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1442: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 137, port 137.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1443: `Harnessimp: rngseed 9042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1444: `Harnessimp: load obj 7909`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1445: `Harnessimp: look writing`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It reads: "Hi Conan.  No more coins from here, pal. :) Signed, Redferne".

<<20>>
```

</details>

### Step 1446: `Harnessimp: look treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Looks like a LOT of coins.  One of them has writing on it.

<<20>>
```

</details>

### Step 1447: `Harnessimp: drop treasure`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a huge treasure.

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

### Step 1449: `Harnessimp: load obj 7910`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1450: `Harnessimp: look chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
It is a robust chest made from short, heavy planks that have been fastened
together with tenons.  It is equipped with a simple brass lock.

<<20>>
```

</details>

### Step 1451: `Harnessimp: drop chest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a wooden chest.

<<20>>
```

</details>

### Step 1452: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1453: `Harnessimp: load obj 7911`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1454: `Harnessimp: look key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a small, simple brass key with no inscriptions or marks of any kind.

<<20>>
```

</details>

### Step 1455: `Harnessimp: drop key`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a small brass key.

<<20>>
```

</details>

### Step 1456: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1457: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 28, port 28.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1458: `Harnessimp: rngseed 9045`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9045.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1459: `Harnessimp: load obj 3700`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1460: `Harnessimp: look mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a mace of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1461: `Harnessimp: drop mace`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue mace.
A sub issue mace dissolves into smoke.

<<20>>
```

</details>

### Step 1462: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1463: `Harnessimp: load obj 3701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1464: `Harnessimp: look dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a dagger of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1465: `Harnessimp: drop dagger`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue dagger.
A sub issue dagger dissolves into smoke.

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

### Step 1467: `Harnessimp: load obj 3702`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1468: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a sword of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1469: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue sword.
A sub issue sword dissolves into smoke.

<<20>>
```

</details>

### Step 1470: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1471: `Harnessimp: load obj 3703`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1472: `Harnessimp: look vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a vest of great but cheap craftsmanship.  Stamped on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1473: `Harnessimp: drop vest`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue vest.
A sub issue vest dissolves into smoke.

<<20>>
```

</details>

### Step 1474: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1475: `Harnessimp: load obj 3704`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1476: `Harnessimp: look shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a shield of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1477: `Harnessimp: drop shield`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue shield.
A sub issue shield dissolves into smoke.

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

### Step 1479: `Harnessimp: load obj 3705`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1480: `Harnessimp: look cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cloak of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1481: `Harnessimp: drop cloak`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue cloak.
A sub issue cloak dissolves into smoke.

<<20>>
```

</details>

### Step 1482: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1483: `Harnessimp: load obj 3706`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1484: `Harnessimp: look helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a helmet of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1485: `Harnessimp: drop helmet`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue helmet.
A sub issue helmet dissolves into smoke.

<<20>>
```

</details>

### Step 1486: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1487: `Harnessimp: load obj 3707`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1488: `Harnessimp: look leggings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see leggings of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1489: `Harnessimp: drop leggings`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a pair of sub issue leggings.
A pair of sub issue leggings dissolves into smoke.

<<20>>
```

</details>

### Step 1490: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1491: `Harnessimp: load obj 3708`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1492: `Harnessimp: look boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see boots of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1493: `Harnessimp: drop boots`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a pair of sub issue boots.
A pair of sub issue boots dissolves into smoke.

<<20>>
```

</details>

### Step 1494: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1495: `Harnessimp: load obj 3709`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1496: `Harnessimp: look gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see gloves of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1497: `Harnessimp: drop gloves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a pair of sub issue gloves.
A pair of sub issue gloves dissolves into smoke.

<<20>>
```

</details>

### Step 1498: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1499: `Harnessimp: load obj 3710`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1500: `Harnessimp: look sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see sleeves of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1501: `Harnessimp: drop sleeves`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a pair of sub issue sleeves.
A pair of sub issue sleeves dissolves into smoke.

<<20>>
```

</details>

### Step 1502: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1503: `Harnessimp: load obj 3711`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1504: `Harnessimp: look cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a cape of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1505: `Harnessimp: drop cape`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue cape.
A sub issue cape dissolves into smoke.

<<20>>
```

</details>

### Step 1506: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1507: `Harnessimp: load obj 3712`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1508: `Harnessimp: look belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a belt of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1509: `Harnessimp: drop belt`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue belt.
A sub issue belt dissolves into smoke.

<<20>>
```

</details>

### Step 1510: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1511: `Harnessimp: load obj 3713`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1512: `Harnessimp: look bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a bracer of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1513: `Harnessimp: drop bracer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue bracer.
A sub issue bracer dissolves into smoke.

<<20>>
```

</details>

### Step 1514: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1515: `Harnessimp: load obj 3715`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1516: `Harnessimp: look diploma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text
This document shows that you have graduated from Mud School.
It also has magical effects on your abilities if you hold it!

Merc Industries

<<20>>
```

</details>

### Step 1517: `Harnessimp: drop diploma`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a mud school diploma.
A mud school diploma dissolves into smoke.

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

### Step 1519: `Harnessimp: load obj 3716`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1520: `Harnessimp: look banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This is the official Merc war banner to see you through the darkest realm!

<<20>>
```

</details>

### Step 1521: `Harnessimp: drop banner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a war banner.

<<20>>
```

</details>

### Step 1522: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1523: `Harnessimp: load obj 3717`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1524: `Harnessimp: look spear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a spear of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1525: `Harnessimp: drop spear`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue spear.
A sub issue spear dissolves into smoke.

<<20>>
```

</details>

### Step 1526: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1527: `Harnessimp: load obj 3718`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1528: `Harnessimp: look staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a staff of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1529: `Harnessimp: drop staff`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue staff.
A sub issue staff dissolves into smoke.

<<20>>
```

</details>

### Step 1530: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1531: `Harnessimp: load obj 3719`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1532: `Harnessimp: look axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see an axe of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1533: `Harnessimp: drop axe`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue axe.
A sub issue axe dissolves into smoke.

<<20>>
```

</details>

### Step 1534: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1535: `Harnessimp: load obj 3720`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1536: `Harnessimp: look flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a flail of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1537: `Harnessimp: drop flail`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue flail.
A sub issue flail dissolves into smoke.

<<20>>
```

</details>

### Step 1538: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1539: `Harnessimp: load obj 3721`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1540: `Harnessimp: look whip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a whip of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1541: `Harnessimp: drop whip`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue whip.
A sub issue whip dissolves into smoke.

<<20>>
```

</details>

### Step 1542: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1543: `Harnessimp: load obj 3722`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1544: `Harnessimp: look glaive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You see a glaive of great but cheap craftsmanship.  Imprinted on the side is:
Merc Industries

<<20>>
```

</details>

### Step 1545: `Harnessimp: drop glaive`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a sub issue glaive.
A sub issue glaive dissolves into smoke.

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

### Step 1547: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 136, port 136.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1548: `Harnessimp: rngseed 9048`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9048.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1549: `Harnessimp: load obj 10404`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1550: `Harnessimp: look sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text
The blade of the sword is a full meter long and straight as an arrow, with
lightly-fluted sides.  Both edges are keened down to perfect lines, invisibly
sharp.  Perfection like this could have only been forged by a god.  The black
hilt is contrasted only by the faint symbol of a white arrow.
Upon the blade is engraved a poem:

                      Farslayer howls across the world
                      For thy heart, for thy heart, who hast wronged me!
                      Vengeance is his who casts the blade
                      Yet he will in the end no triumph see.


<<20>>
```

</details>

### Step 1551: `Harnessimp: drop sword`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a black-hilted sword called "Farslayer".

<<20>>
```

</details>

### Step 1552: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1553: `Harnessimp: load obj 10449`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1554: `Harnessimp: look fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The fire opal is a nicely-polished round gem, with orange, gold, and red
mixed together like the heart of flame.  You can almost feel the hellfire
from whence it came.

<<20>>
```

</details>

### Step 1555: `Harnessimp: drop fire`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a precious fire opal.

<<20>>
```

</details>

### Step 1556: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1557: `Harnessimp: load obj 10450`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1558: `Harnessimp: look hellstone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
The hellstones are mined from the deepest pits of Hell at the cost of the
blood, sweat, and pain of hundreds of damned souls.  You feel vaguely ill
as you gaze into its lustrous black heart.

<<20>>
```

</details>

### Step 1559: `Harnessimp: drop hellstone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a hellstone.

<<20>>
```

</details>

### Step 1560: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1561: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 27, port 27.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1562: `Harnessimp: rngseed 9049`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9049.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1563: `Harnessimp: load obj 2802`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1564: `Harnessimp: look troll`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This is the skin from a huge (and dead) beast.  It looks bad, smells bad,
and feels bad.

<<20>>
```

</details>

### Step 1565: `Harnessimp: drop trollskin`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop the troll skin.

<<20>>
```

</details>

### Step 1566: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1567: `Harnessimp: load obj 2803`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1568: `Harnessimp: look ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It is a full circle of opal, smooth and simple.

<<20>>
```

</details>

### Step 1569: `Harnessimp: drop ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop an opal ring.

<<20>>
```

</details>

### Step 1570: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1571: `Harnessimp: load obj 2804`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1572: `Harnessimp: look leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
This old, smelly belt looks like it is barely better than rotting cloth.

<<20>>
```

</details>

### Step 1573: `Harnessimp: drop leather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a leather belt.

<<20>>
```

</details>

### Step 1574: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1575: `Harnessimp: load obj 2805`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1576: `Harnessimp: look bone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
This piece of bone looks sturdy enough to be used as a weapon, but you
wouldn't want to entrust your life to it.

<<20>>
```

</details>

### Step 1577: `Harnessimp: drop bone`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a cracked bone.

<<20>>
```

</details>

### Step 1578: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1579: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 29, port 29.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1580: `Harnessimp: rngseed 9051`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 9051.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 1581: `Harnessimp: load obj 1614`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1582: `Harnessimp: look helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
This elegant helm is plated in mithril and silver.
<<20>>
```

</details>

### Step 1583: `Harnessimp: drop helm`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a commander's helm.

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

### Step 1585: `Harnessimp: load obj 1692`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1586: `Harnessimp: look strange`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text
This key is of an unusual shape ... must go to an unusual lock!
<<20>>
```

</details>

### Step 1587: `Harnessimp: drop strange`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a strange key.

<<20>>
```

</details>

### Step 1588: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1589: `Harnessimp: load obj 1701`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1590: `Harnessimp: look short`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
It looks like the bows used by rustin hunters.

<<20>>
```

</details>

### Step 1591: `Harnessimp: drop short`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a short bow.

<<20>>
```

</details>

### Step 1592: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 1593: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 25, port 25.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 1594: `final drain`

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

- **No DRIFT START.** 34 rngcheck steps, and stock and port agree in every one.
- **Coverage (fix round 1, M1).** All 392 extra descriptions of 382 object indexes, reseeded per area, in room 1: load obj, `look <keyword>` for each, then drop and purge.
- **Fixed (commit 686e7ab).** The first run had one hunk: `look The` on object 7209 (muddy boots, sewer.are). Its 'E' block has a sentence for a keyword and an empty description. Stock do_look tests `pdesc != NULL` (act_info.c 1121, 1152, 1173), so it sends the empty text; the port tested the text for truth and said "You do not see that here.". Now the same on both.
- **The 8 hunks not allowed are smoke's login hunks.** The census makes its imp the same way smoke does (create, quit, Levl 60, log in again), so smoke hunks 1.1-1.4, 3.1 and 4.1-4.3 show up here unchanged. Tasks 11 and 12 own them (smoke report triage). They do not block the census, so no temporary Allow was added.
- **Timing.** Port and runner at 686e7ab (the round-5 runner, 8860fb0). The only timing hunk is smoke's 3.1 (`quit`). No step is lagged, and the final drain matches.
- 1594 steps, 1671 passes on each server.
