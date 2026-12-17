# Differential run: `weather`

| | |
|---|---|
| Scenario | `weather` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 48 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 10, 12, 326, 328 |
| Steps | 362, 22012 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Stormy | 13 / 13 |  | telnet |
| 7 | Stormy: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 9 | restart | 0 / 0 |  | same |
| 10 | login Harnessimp | 6 / 6 |  | telnet |
| 11 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 12 | login Stormy | 5 / 5 |  | telnet |
| 13 | Stormy: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Stormy: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: transfer Stormy 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: wiznet resets | 1 (prompt) / 1 (prompt) |  | same |
| 20 | Harnessimp: wiznet ticks | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: rngseed 171001 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: set skill Harnessimp all 100 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 24 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: goto 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: cast 'call lightning' | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 28 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 88 / 88 | same |
| 30 | step 240 | 240 / 240 |  | same |
| 31 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1474 / 1474 | same |
| 32 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: cast 'call lightning' | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 37 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1593 / 1593 | same |
| 39 | step 240 | 240 / 240 |  | same |
| 40 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2988 / 2988 | same |
| 41 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 42 | step 240 | 240 / 240 |  | same |
| 43 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4428 / 4428 | same |
| 44 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 45 | step 240 | 240 / 240 |  | same |
| 46 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5981 / 5981 | same |
| 47 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 49 | step 240 | 240 / 240 |  | same |
| 50 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7430 / 7430 | same |
| 51 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 52 | step 240 | 240 / 240 |  | same |
| 53 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8945 / 8945 | same |
| 54 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 55 | step 240 | 240 / 240 |  | same |
| 56 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10401 / 10401 | same |
| 57 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: rngseed 171018 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | step 240 | 240 / 240 |  | same |
| 60 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1487 / 1487 | same |
| 61 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 63 | step 240 | 240 / 240 |  | same |
| 64 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2956 / 2956 | same |
| 65 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 66 | step 240 | 240 / 240 |  | same |
| 67 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4402 / 4402 | same |
| 68 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 69 | step 240 | 240 / 240 |  | same |
| 70 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5944 / 5944 | same |
| 71 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 72 | step 240 | 240 / 240 |  | same |
| 73 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7399 / 7399 | same |
| 74 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 76 | step 240 | 240 / 240 |  | same |
| 77 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8832 / 8832 | same |
| 78 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 79 | step 240 | 240 / 240 |  | same |
| 80 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10263 / 10263 | same |
| 81 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 82 | step 240 | 240 / 240 |  | same |
| 83 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11688 / 11688 | same |
| 84 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: rngseed 171026 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | step 240 | 240 / 240 |  | same |
| 87 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1451 / 1451 | same |
| 88 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 90 | step 240 | 240 / 240 |  | same |
| 91 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2975 / 2975 | same |
| 92 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 93 | step 240 | 240 / 240 |  | same |
| 94 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4454 / 4454 | same |
| 95 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 96 | step 240 | 240 / 240 |  | same |
| 97 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5891 / 5891 | same |
| 98 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 99 | step 240 | 240 / 240 |  | same |
| 100 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7379 / 7379 | same |
| 101 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 103 | step 240 | 240 / 240 |  | same |
| 104 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8843 / 8843 | same |
| 105 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 106 | step 240 | 240 / 240 |  | same |
| 107 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10271 / 10271 | same |
| 108 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 109 | step 240 | 240 / 240 |  | same |
| 110 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11706 / 11706 | same |
| 111 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: rngseed 171034 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | step 240 | 240 / 240 |  | same |
| 114 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1561 / 1561 | same |
| 115 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 117 | step 240 | 240 / 240 |  | same |
| 118 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3028 / 3028 | same |
| 119 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 120 | step 240 | 240 / 240 |  | same |
| 121 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4478 / 4478 | same |
| 122 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 123 | step 240 | 240 / 240 |  | same |
| 124 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5917 / 5917 | same |
| 125 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 126 | step 240 | 240 / 240 |  | same |
| 127 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7354 / 7354 | same |
| 128 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 130 | step 240 | 240 / 240 |  | same |
| 131 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8759 / 8759 | same |
| 132 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 133 | step 240 | 240 / 240 |  | same |
| 134 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10628 / 10628 | same |
| 135 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 136 | step 240 | 240 / 240 |  | same |
| 137 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12469 / 12469 | same |
| 138 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: rngseed 171042 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | step 240 | 240 / 240 |  | same |
| 141 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1724 / 1724 | same |
| 142 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 144 | step 240 | 240 / 240 |  | same |
| 145 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3486 / 3486 | same |
| 146 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 147 | step 240 | 240 / 240 |  | same |
| 148 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5218 / 5218 | same |
| 149 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 150 | step 240 | 240 / 240 |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6888 / 6888 | same |
| 152 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 153 | step 240 | 240 / 240 |  | same |
| 154 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8578 / 8578 | same |
| 155 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 157 | step 240 | 240 / 240 |  | same |
| 158 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10294 / 10294 | same |
| 159 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 160 | step 240 | 240 / 240 |  | same |
| 161 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12089 / 12089 | same |
| 162 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 163 | step 240 | 240 / 240 |  | same |
| 164 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13749 / 13749 | same |
| 165 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: rngseed 171050 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | step 240 | 240 / 240 |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1710 / 1710 | same |
| 169 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 171 | step 240 | 240 / 240 |  | same |
| 172 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3440 / 3440 | same |
| 173 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 174 | step 240 | 240 / 240 |  | same |
| 175 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5126 / 5126 | same |
| 176 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 177 | step 240 | 240 / 240 |  | same |
| 178 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6806 / 6806 | same |
| 179 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 180 | step 240 | 240 / 240 |  | same |
| 181 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8482 / 8482 | same |
| 182 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 184 | step 240 | 240 / 240 |  | same |
| 185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10278 / 10278 | same |
| 186 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 187 | step 240 | 240 / 240 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11979 / 11979 | same |
| 189 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 190 | step 240 | 240 / 240 |  | same |
| 191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13710 / 13710 | same |
| 192 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: rngseed 171058 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | step 240 | 240 / 240 |  | same |
| 195 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1797 / 1797 | same |
| 196 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 198 | step 240 | 240 / 240 |  | same |
| 199 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3549 / 3549 | same |
| 200 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 201 | step 240 | 240 / 240 |  | same |
| 202 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5279 / 5279 | same |
| 203 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 204 | step 240 | 240 / 240 |  | same |
| 205 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7081 / 7081 | same |
| 206 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 207 | step 240 | 240 / 240 |  | same |
| 208 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8810 / 8810 | same |
| 209 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 211 | step 240 | 240 / 240 |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10514 / 10514 | same |
| 213 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 214 | step 240 | 240 / 240 |  | same |
| 215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14610 / 14610 | same |
| 216 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 217 | step 240 | 240 / 240 |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 16303 / 16303 | same |
| 219 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: rngseed 171066 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | step 240 | 240 / 240 |  | same |
| 222 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4176 / 4176 | same |
| 223 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 225 | step 240 | 240 / 240 |  | same |
| 226 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5885 / 5885 | same |
| 227 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 228 | step 240 | 240 / 240 |  | same |
| 229 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9001 / 9001 | same |
| 230 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 231 | step 240 | 240 / 240 |  | same |
| 232 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10739 / 10739 | same |
| 233 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 234 | step 240 | 240 / 240 |  | same |
| 235 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 13399 / 13399 | same |
| 236 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 238 | step 240 | 240 / 240 |  | same |
| 239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 15269 / 15269 | same |
| 240 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 241 | step 240 | 240 / 240 |  | same |
| 242 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 17127 / 17127 | same |
| 243 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 244 | step 240 | 240 / 240 |  | same |
| 245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 18952 / 18952 | same |
| 246 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: rngseed 171074 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | step 240 | 240 / 240 |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1828 / 1828 | same |
| 250 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 251 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 252 | step 240 | 240 / 240 |  | same |
| 253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3769 / 3769 | same |
| 254 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 255 | step 240 | 240 / 240 |  | same |
| 256 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5593 / 5593 | same |
| 257 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 258 | step 240 | 240 / 240 |  | same |
| 259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7395 / 7395 | same |
| 260 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 261 | step 240 | 240 / 240 |  | same |
| 262 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9196 / 9196 | same |
| 263 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 265 | step 240 | 240 / 240 |  | same |
| 266 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 11050 / 11050 | same |
| 267 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 268 | step 240 | 240 / 240 |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12873 / 12873 | same |
| 270 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 271 | step 240 | 240 / 240 |  | same |
| 272 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14705 / 14705 | same |
| 273 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: rngseed 171082 | 1 (prompt) / 1 (prompt) |  | same |
| 275 | step 240 | 240 / 240 |  | same |
| 276 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1839 / 1839 | same |
| 277 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 279 | step 240 | 240 / 240 |  | same |
| 280 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3648 / 3648 | same |
| 281 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 282 | step 240 | 240 / 240 |  | same |
| 283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5431 / 5431 | same |
| 284 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 285 | step 240 | 240 / 240 |  | same |
| 286 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7235 / 7235 | same |
| 287 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 288 | step 240 | 240 / 240 |  | same |
| 289 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 9053 / 9053 | same |
| 290 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 292 | step 240 | 240 / 240 |  | same |
| 293 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10866 / 10866 | same |
| 294 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 295 | step 240 | 240 / 240 |  | same |
| 296 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 12778 / 12778 | same |
| 297 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 298 | step 240 | 240 / 240 |  | same |
| 299 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 14568 / 14568 | same |
| 300 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: rngseed 171090 | 1 (prompt) / 1 (prompt) |  | same |
| 302 | step 240 | 240 / 240 |  | same |
| 303 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1788 / 1788 | same |
| 304 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 306 | step 240 | 240 / 240 |  | same |
| 307 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3561 / 3561 | same |
| 308 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 309 | step 240 | 240 / 240 |  | same |
| 310 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5330 / 5330 | same |
| 311 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 312 | step 240 | 240 / 240 |  | same |
| 313 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 7101 / 7101 | same |
| 314 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 315 | step 240 | 240 / 240 |  | same |
| 316 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 8860 / 8860 | same |
| 317 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 319 | step 240 | 240 / 240 |  | same |
| 320 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10828 / 10828 | same |
| 321 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 323 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 10828 / 10828 | same |
| 324 | Harnessimp: reboot | 1 (closed) / 1 (closed) |  | same |
| 325 | restart | 0 / 0 |  | same |
| 326 | login Harnessimp | 6 / 6 |  | telnet |
| 327 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 328 | login Stormy | 5 / 5 |  | telnet |
| 329 | Stormy: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Stormy: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: transfer Stormy 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: goto 3014 | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: wiznet on | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: wiznet resets | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: wiznet ticks | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: rngseed 171002 | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: cast 'call lightning' | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: wait_out | 13 (prompt) / 13 (prompt) |  | same |
| 343 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 77 / 77 | same |
| 345 | step 240 | 240 / 240 |  | same |
| 346 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1257 / 1257 | same |
| 347 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 348 | step 240 | 240 / 240 |  | same |
| 349 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2488 / 2488 | same |
| 350 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 351 | step 240 | 240 / 240 |  | same |
| 352 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3790 / 3790 | same |
| 353 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 354 | step 240 | 240 / 240 |  | same |
| 355 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5091 / 5091 | same |
| 356 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Stormy: time | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 358 | step 240 | 240 / 240 |  | same |
| 359 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6505 / 6505 | same |
| 360 | Stormy: weather | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6505 / 6505 | same |
| 362 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Stormy`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Stormy: stock WILL ECHO after 'Give me a password for Stormy: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Stormy: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Stormy has entered the game.

<<20>>
```

</details>

#### Stormy

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Stormy (Y/N)? New character.
Give me a password for Stormy:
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

### Step 7: `Stormy: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 9: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 52389 draws in 13939 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1700371340 and seed 7.

No output.

### Step 10: `login Harnessimp`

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

### Step 11: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 12: `login Stormy`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Stormy: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Stormy has entered the game.

<<20>>
```

</details>

#### Stormy

Same on both (19 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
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
Harnessimp the Swordpupil is here.
You have no unread notes.

<<20>>
```

</details>

### Step 13: `Stormy: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 14: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 15: `Stormy: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 16: `Harnessimp: transfer Stormy 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Stormy disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Stormy

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A cityguard stands here.

<<20>>
```

</details>

### Step 17: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Stormy the Swordpupil is here.
A cityguard stands here.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 18: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 19: `Harnessimp: wiznet resets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see resets on wiznet.

<<20>>
```

</details>

### Step 20: `Harnessimp: wiznet ticks`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will now see ticks on wiznet.

<<20>>
```

</details>

### Step 21: `Harnessimp: rngseed 171001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 22: `Harnessimp: set skill Harnessimp all 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock pm, Day of the Bull, 1st the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:22:25 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock pm, Day of the Bull, 1st the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:22:25 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 23.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 23.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:22:25 2023⏎LF
+The system time is Sun Nov 19 05:22:25 2023
```

### Step 24: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 25: `Harnessimp: goto 3001`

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

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 26: `Harnessimp: cast 'call lightning'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You must be out of doors.

<<20>>
```

</details>

### Step 27: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Stormy the Swordpupil is here.
A cityguard stands here.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 29: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 88, port 88.
RNG trace: 52537 draws in 14059 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 30: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The sun slowly disappears in the west.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.

<<20>>
```

</details>

### Step 31: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1474, port 1474.
RNG trace: 1386 draws in 1146 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 32: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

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

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 34: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 35: `Harnessimp: cast 'call lightning'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text
Mota's lightning strikes your foes!
Your lightning bolt === OBLITERATES === the beggar!
The beggar is DEAD!!
You receive 0 experience points.
You hear the beggar's death cry.

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'call lightning'.
Harnessimp calls Mota's lightning to strike his foes!
Harnessimp's lightning bolt === OBLITERATES === the beggar!
The beggar is DEAD!!
You hear the beggar's death cry.

<<20>>
```

</details>

### Step 36: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
     The corpse of the beggar is lying here.
Stormy the Swordpupil is here.

<<20>>
```

</details>

### Step 38: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1593, port 1593.
RNG trace: 119 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 39: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The night has begun.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The night has begun.

<<20>>
```

</details>

### Step 40: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2988, port 2988.
RNG trace: 1395 draws in 1166 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 41: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 42: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 43: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4428, port 4428.
RNG trace: 1440 draws in 1211 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 44: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.
The mayor has arrived.

<<20>>
```

</details>

### Step 45: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (17 lines).

<details><summary>output</summary>

```text

The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (13 lines).

<details><summary>output</summary>

```text

The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

### Step 46: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5981, port 5981.
RNG trace: 1553 draws in 1315 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 47: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 48: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of the Bull, 1st the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:26:36 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of the Bull, 1st the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:26:36 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 48.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 48.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:26:36 2023⏎LF
+The system time is Sun Nov 19 05:26:36 2023
```

### Step 49: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The lightning has stopped.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The lightning has stopped.

<<20>>
```

</details>

### Step 50: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7430, port 7430.
RNG trace: 1449 draws in 1231 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 51: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 52: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 53: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8945, port 8945.
RNG trace: 1515 draws in 1282 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 54: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 55: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

TICK!
The rain stopped.
The corpse of the beggar decays into dust.

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

The rain stopped.
The corpse of the beggar decays into dust.

<<20>>
```

</details>

### Step 56: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10401, port 10401.
RNG trace: 1456 draws in 1252 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 57: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 58: `Harnessimp: rngseed 171018`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171018.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 59: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 60: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1487, port 1487.
RNG trace: 1487 draws in 1264 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 61: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 62: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:30:39 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:30:39 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 62.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 62.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:30:39 2023⏎LF
+The system time is Sun Nov 19 05:30:39 2023
```

### Step 63: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 64: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2956, port 2956.
RNG trace: 1469 draws in 1255 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 65: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 66: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 67: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4402, port 4402.
RNG trace: 1546 draws in 1327 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 68: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 69: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The day has begun.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

### Step 70: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5944, port 5944.
RNG trace: 1442 draws in 1244 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 71: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 72: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The sun rises in the east.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

### Step 73: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7399, port 7399.
RNG trace: 1455 draws in 1230 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 74: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 75: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:34:41 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:34:41 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 75.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 75.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:34:41 2023⏎LF
+The system time is Sun Nov 19 05:34:41 2023
```

### Step 76: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
```

</details>

#### Stormy

Same on both (7 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
```

</details>

### Step 77: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8832, port 8832.
RNG trace: 1433 draws in 1243 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 78: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 79: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text

The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

### Step 80: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10263, port 10263.
RNG trace: 1431 draws in 1217 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 81: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 82: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
It starts to rain.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

It starts to rain.

<<20>>
```

</details>

### Step 83: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11688, port 11688.
RNG trace: 1425 draws in 1234 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 84: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 85: `Harnessimp: rngseed 171026`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171026.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 86: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 87: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1451, port 1451.
RNG trace: 1451 draws in 1248 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 88: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 89: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:38:44 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock am, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:38:44 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 89.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 89.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:38:44 2023⏎LF
+The system time is Sun Nov 19 05:38:44 2023
```

### Step 90: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 91: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2975, port 2975.
RNG trace: 1524 draws in 1324 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 92: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 93: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 94: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4454, port 4454.
RNG trace: 1479 draws in 1268 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 95: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 96: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 97: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5891, port 5891.
RNG trace: 1437 draws in 1256 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 98: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 99: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 100: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7379, port 7379.
RNG trace: 1488 draws in 1261 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 101: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 102: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:42:46 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:42:46 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 102.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 102.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:42:46 2023⏎LF
+The system time is Sun Nov 19 05:42:46 2023
```

### Step 103: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 104: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8843, port 8843.
RNG trace: 1464 draws in 1248 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 105: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 106: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 107: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10271, port 10271.
RNG trace: 1428 draws in 1238 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 108: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 109: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 110: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11706, port 11706.
RNG trace: 1435 draws in 1253 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 111: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 112: `Harnessimp: rngseed 171034`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171034.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 113: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 114: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1561, port 1561.
RNG trace: 1561 draws in 1337 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 115: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 116: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:46:48 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:46:48 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 116.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 116.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:46:48 2023⏎LF
+The system time is Sun Nov 19 05:46:48 2023
```

### Step 117: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The sun slowly disappears in the west.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.

<<20>>
```

</details>

### Step 118: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3028, port 3028.
RNG trace: 1467 draws in 1242 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 119: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 120: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The night has begun.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The night has begun.

<<20>>
```

</details>

### Step 121: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4478, port 4478.
RNG trace: 1450 draws in 1260 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 122: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 123: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

### Step 124: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5917, port 5917.
RNG trace: 1439 draws in 1228 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 125: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 126: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (7 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

### Step 127: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7354, port 7354.
RNG trace: 1437 draws in 1239 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 128: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 129: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:50:51 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of Deception, 2nd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:50:51 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 129.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 129.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:50:51 2023⏎LF
+The system time is Sun Nov 19 05:50:51 2023
```

### Step 130: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 131: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8759, port 8759.
RNG trace: 1405 draws in 1222 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 132: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 133: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Midgaard has just been reset.
Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 134: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10628, port 10628.
RNG trace: 1869 draws in 1558 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 135: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 136: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 137: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12469, port 12469.
RNG trace: 1841 draws in 1621 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 138: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 139: `Harnessimp: rngseed 171042`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171042.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 140: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 141: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1724, port 1724.
RNG trace: 1724 draws in 1527 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 142: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 143: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:54:53 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:54:53 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 143.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 143.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:54:53 2023⏎LF
+The system time is Sun Nov 19 05:54:53 2023
```

### Step 144: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The cityguard leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The cityguard leaves east.

<<20>>
```

</details>

### Step 145: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3486, port 3486.
RNG trace: 1762 draws in 1549 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 146: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 147: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 148: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5218, port 5218.
RNG trace: 1732 draws in 1528 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 149: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 150: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The day has begun.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The day has begun.

<<20>>
```

</details>

### Step 151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6888, port 6888.
RNG trace: 1670 draws in 1515 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 152: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 153: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The sun rises in the east.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun rises in the east.

<<20>>
```

</details>

### Step 154: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8578, port 8578.
RNG trace: 1690 draws in 1516 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 155: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 156: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 05:58:55 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 05:58:55 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 156.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 156.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 05:58:55 2023⏎LF
+The system time is Sun Nov 19 05:58:55 2023
```

### Step 157: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (10 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

### Step 158: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10294, port 10294.
RNG trace: 1831 draws in 1628 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 159: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 160: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (7 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

### Step 161: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12089, port 12089.
RNG trace: 1680 draws in 1504 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 162: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 163: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The rain stopped.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The rain stopped.

<<20>>
```

</details>

### Step 164: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13749, port 13749.
RNG trace: 1660 draws in 1508 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 165: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 166: `Harnessimp: rngseed 171050`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171050.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 167: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1710, port 1710.
RNG trace: 1710 draws in 1517 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 169: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 170: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:02:58 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock am, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:02:58 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 170.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 170.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:02:58 2023⏎LF
+The system time is Sun Nov 19 06:02:58 2023
```

### Step 171: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 172: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3440, port 3440.
RNG trace: 1730 draws in 1533 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 173: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 174: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The beastly fido has arrived.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido has arrived.

<<20>>
```

</details>

### Step 175: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5126, port 5126.
RNG trace: 1686 draws in 1519 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 176: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 177: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

### Step 178: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6806, port 6806.
RNG trace: 1680 draws in 1493 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 179: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 180: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
The beastly fido leaves north.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido leaves north.

<<20>>
```

</details>

### Step 181: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8482, port 8482.
RNG trace: 1789 draws in 1596 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 182: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 183: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:07:00 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:07:00 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 183.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 183.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:07:00 2023⏎LF
+The system time is Sun Nov 19 06:07:00 2023
```

### Step 184: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The beastly fido has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido has arrived.

<<20>>
```

</details>

### Step 185: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10278, port 10278.
RNG trace: 1683 draws in 1491 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 186: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 187: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11979, port 11979.
RNG trace: 1701 draws in 1524 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 189: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 190: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The beastly fido leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido leaves east.

<<20>>
```

</details>

### Step 191: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13710, port 13710.
RNG trace: 1731 draws in 1524 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 192: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a cold northern gust blows.

<<20>>
```

</details>

### Step 193: `Harnessimp: rngseed 171058`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171058.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 194: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

The beastly fido has arrived.

<<20>>
Mud school has just been reset.
TICK!
It starts to rain.

<<20>>
```

</details>

#### Stormy

Same on both (9 lines).

<details><summary>output</summary>

```text

The beastly fido has arrived.

<<20>>
It starts to rain.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 195: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1797, port 1797.
RNG trace: 1797 draws in 1554 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 196: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 197: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:11:03 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:11:03 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 197.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 197.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:11:03 2023⏎LF
+The system time is Sun Nov 19 06:11:03 2023
```

### Step 198: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

TICK!
The sun slowly disappears in the west.

<<20>>
The beastly fido leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (9 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.
You are thirsty.
You are hungry.

<<20>>
The beastly fido leaves east.

<<20>>
```

</details>

### Step 199: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3549, port 3549.
RNG trace: 1752 draws in 1539 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 200: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 201: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The night has begun.

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (9 lines).

<details><summary>output</summary>

```text

The night has begun.
You are thirsty.
You are hungry.

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

### Step 202: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5279, port 5279.
RNG trace: 1730 draws in 1531 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 203: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 204: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (14 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
```

</details>

### Step 205: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7081, port 7081.
RNG trace: 1802 draws in 1619 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 206: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 207: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (11 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 208: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8810, port 8810.
RNG trace: 1729 draws in 1528 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 209: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 210: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:15:05 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of Thunder, 3rd the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:15:05 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 210.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 210.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:15:05 2023⏎LF
+The system time is Sun Nov 19 06:15:05 2023
```

### Step 211: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10514, port 10514.
RNG trace: 1704 draws in 1517 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 214: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text

Shire has just been reset.
Arachnos has just been reset.
Astral Plane has just been reset.
Elemental Canyon has just been reset.
Sands of Sorrow has just been reset.
Gnome Village has just been reset.
Marsh has just been reset.
Pyramid has just been reset.
Sewers has just been reset.
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14610, port 14610.
RNG trace: 4096 draws in 2647 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 216: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 217: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 16303, port 16303.
RNG trace: 1693 draws in 1506 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 220: `Harnessimp: rngseed 171066`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171066.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 221: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (13 lines).

<details><summary>output</summary>

```text

Plains has just been reset.
Haon Dor has just been reset.
Galaxy has just been reset.
Graveyard has just been reset.
Holy Grove has just been reset.
New Thalos has just been reset.
Olympus has just been reset.
Mud school has just been reset.
Hell has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 222: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4176, port 4176.
RNG trace: 4176 draws in 2084 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 223: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 224: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:19:07 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:19:07 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 224.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 224.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:19:07 2023⏎LF
+The system time is Sun Nov 19 06:19:07 2023
```

### Step 225: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

### Step 226: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5885, port 5885.
RNG trace: 1829 draws in 1623 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 227: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 228: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (21 lines).

<details><summary>output</summary>

```text

New Ofcol has just been reset.
Catacombs has just been reset.
Chapel has just been reset.
Day Care has just been reset.
Dragon Tower has just been reset.
Machine Dreams has just been reset.
Drow City has just been reset.
Dwarven Kingdom has just been reset.
Mahn-Tor has just been reset.
Mega City One has just been reset.
Old Thalos has just been reset.
Ofcol has just been reset.
Quifael's has just been reset.
Redferne's has just been reset.
Mud school has just been reset.
Smurfville has just been reset.
Troll Den has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 229: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9001, port 9001.
RNG trace: 2996 draws in 2088 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 230: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 231: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

TICK!
The day has begun.

<<20>>
The cityguard leaves north.

<<20>>
```

</details>

#### Stormy

Same on both (9 lines).

<details><summary>output</summary>

```text

The day has begun.
You are thirsty.
You are hungry.

<<20>>
The cityguard leaves north.

<<20>>
```

</details>

### Step 232: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10739, port 10739.
RNG trace: 1738 draws in 1521 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 233: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 234: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text

Valhalla has just been reset.
Midgaard has just been reset.
In the Air has just been reset.
Thalos has just been reset.
Dylan's Area has just been reset.
High Tower has just been reset.
Gangland has just been reset.
Limbo has just been reset.
Miden'nir has just been reset.
Mob Factory has just been reset.
Moria has just been reset.
Nirvana has just been reset.
Mud school has just been reset.
Valley of the Elves has just been reset.
Wyvern's Tower has just been reset.
TICK!
The sun rises in the east.

<<20>>
The cityguard leaves west.

<<20>>
```

</details>

#### Stormy

Same on both (9 lines).

<details><summary>output</summary>

```text

The sun rises in the east.
You are thirsty.
You are hungry.

<<20>>
The cityguard leaves west.

<<20>>
```

</details>

### Step 235: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 13399, port 13399.
RNG trace: 2660 draws in 2005 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 236: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 237: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:23:10 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:23:10 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 237.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 237.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:23:10 2023⏎LF
+The system time is Sun Nov 19 06:23:10 2023
```

### Step 238: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (14 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The beastly fido has arrived.
The mayor leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (15 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The beastly fido has arrived.
The mayor leaves east.

<<20>>
```

</details>

### Step 239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 15269, port 15269.
RNG trace: 1870 draws in 1661 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 240: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 241: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The beastly fido leaves south.
The mayor leaves west.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (12 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The beastly fido leaves south.
The mayor leaves west.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 242: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 17127, port 17127.
RNG trace: 1858 draws in 1663 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 243: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 244: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The cityguard has arrived.

<<20>>
```

</details>

### Step 245: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 18952, port 18952.
RNG trace: 1825 draws in 1648 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 246: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 247: `Harnessimp: rngseed 171074`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171074.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 248: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
The cityguard leaves west.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The cityguard leaves west.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1828, port 1828.
RNG trace: 1964 draws in 1764 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 250: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 251: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:27:12 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock am, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:27:12 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 251.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 251.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:27:12 2023⏎LF
+The system time is Sun Nov 19 06:27:12 2023
```

### Step 252: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 253: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3769, port 3769.
RNG trace: 1805 draws in 1625 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 254: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 255: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 256: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5593, port 5593.
RNG trace: 1824 draws in 1654 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 257: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 258: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The cityguard has arrived.

<<20>>
The cityguard leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (11 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The cityguard has arrived.

<<20>>
The cityguard leaves east.

<<20>>
```

</details>

### Step 259: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7395, port 7395.
RNG trace: 1802 draws in 1644 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 260: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 261: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 262: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9196, port 9196.
RNG trace: 1801 draws in 1630 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 263: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 264: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 2 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:31:14 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 2 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:31:14 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 264.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 264.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:31:14 2023⏎LF
+The system time is Sun Nov 19 06:31:14 2023
```

### Step 265: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The beastly fido has arrived.

<<20>>
The beastly fido leaves east.

<<20>>
```

</details>

#### Stormy

Same on both (11 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The beastly fido has arrived.

<<20>>
The beastly fido leaves east.

<<20>>
```

</details>

### Step 266: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 11050, port 11050.
RNG trace: 1854 draws in 1639 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 267: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 268: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12873, port 12873.
RNG trace: 1823 draws in 1634 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 270: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 271: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 272: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14705, port 14705.
RNG trace: 1954 draws in 1778 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 273: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 274: `Harnessimp: rngseed 171082`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171082.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 275: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 276: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1839, port 1839.
RNG trace: 1839 draws in 1679 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 277: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 278: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 6 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:35:17 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 6 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:35:17 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 278.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 278.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:35:17 2023⏎LF
+The system time is Sun Nov 19 06:35:17 2023
```

### Step 279: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The sun slowly disappears in the west.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 280: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3648, port 3648.
RNG trace: 1809 draws in 1654 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 281: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 282: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The night has begun.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The night has begun.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 283: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5431, port 5431.
RNG trace: 1783 draws in 1646 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 284: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 285: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (19 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

#### Stormy

Same on both (20 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

### Step 286: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7235, port 7235.
RNG trace: 1804 draws in 1629 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 287: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 288: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 289: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 9053, port 9053.
RNG trace: 1818 draws in 1633 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 290: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 291: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:39:19 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of Freedom, 4th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:39:19 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 291.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 291.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:39:19 2023⏎LF
+The system time is Sun Nov 19 06:39:19 2023
```

### Step 292: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
The beastly fido has arrived.

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
The beastly fido has arrived.

<<20>>
```

</details>

### Step 293: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10866, port 10866.
RNG trace: 1813 draws in 1638 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 294: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 295: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

TICK!

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 296: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 12778, port 12778.
RNG trace: 1912 draws in 1728 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 297: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 298: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond has arrived.

<<20>>
Mud school has just been reset.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond has arrived.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 299: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 14568, port 14568.
RNG trace: 1790 draws in 1619 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 300: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 301: `Harnessimp: rngseed 171090`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171090.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 302: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The cityguard has arrived.

<<20>>
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

The cityguard has arrived.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 303: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1788, port 1788.
RNG trace: 1788 draws in 1598 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 304: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 305: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 3 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:43:22 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 3 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:43:22 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 305.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 305.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:43:22 2023⏎LF
+The system time is Sun Nov 19 06:43:22 2023
```

### Step 306: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
The beastly fido leaves north.
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The beastly fido leaves north.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 307: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3561, port 3561.
RNG trace: 1773 draws in 1613 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 308: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 309: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text

TICK!
The day has begun.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The day has begun.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 310: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5330, port 5330.
RNG trace: 1769 draws in 1603 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 311: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 312: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (6 lines).

<details><summary>output</summary>

```text

Mud school has just been reset.
TICK!
The sun rises in the east.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The sun rises in the east.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 313: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 7101, port 7101.
RNG trace: 1771 draws in 1603 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 314: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 315: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (7 lines).

<details><summary>output</summary>

```text

The vagabond leaves south.

<<20>>
TICK!

<<20>>
```

</details>

#### Stormy

Same on both (8 lines).

<details><summary>output</summary>

```text

The vagabond leaves south.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 316: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 8860, port 8860.
RNG trace: 1759 draws in 1597 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 317: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is rainy and a cold northern gust blows.

<<20>>
```

</details>

### Step 318: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 7 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:47:24 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 7 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:47:24 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 318.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 318.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:47:24 2023⏎LF
+The system time is Sun Nov 19 06:47:24 2023
```

### Step 319: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (25 lines).

<details><summary>output</summary>

```text

The cityguard leaves south.

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Midgaard has just been reset.
Mud school has just been reset.
TICK!
Lightning flashes in the sky.

<<20>>
```

</details>

#### Stormy

Same on both (24 lines).

<details><summary>output</summary>

```text

The cityguard leaves south.

<<20>>
The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
Lightning flashes in the sky.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 320: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10828, port 10828.
RNG trace: 1968 draws in 1766 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 321: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is lit by flashes of lightning and a cold northern gust blows.

<<20>>
```

</details>

### Step 322: `Harnessimp: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 8 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023⏎LF

The system time is Sun Nov 19 06:48:25 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 8 o'clock am, Day of the Great Gods, 5th the Month of the Sun.
ROM started up at Sun Nov 19 05:22:20 2023

The system time is Sun Nov 19 06:48:25 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 322.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Sun Nov 19 05:22:20 2023⏎LF
+ROM started up at Sun Nov 19 05:22:20 2023
@@ hunk 322.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Sun Nov 19 06:48:25 2023⏎LF
+The system time is Sun Nov 19 06:48:25 2023
```

### Step 323: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 10828, port 10828.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 324: `Harnessimp: reboot`

Passes: stock 1 (closed), port 1 (closed) (ran 1).
Each server exited by itself: stock 0, port 0.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
global> Reboot by Harnessimp.
[connection closed]

```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Reboot by Harnessimp.
[connection closed]

```

</details>

### Step 325: `restart`

Passes: stock 0, port 0 (ran 0).
RNG trace: 0 draws in 0 lines on both, the same.
Both servers booted again on the data the last run left, with epoch 1700774540 and seed 4.

No output.

### Step 326: `login Harnessimp`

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
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A cityguard stands here.
You have no unread notes.

<<20>>
```

</details>

### Step 327: `Harnessimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 328: `login Stormy`

Passes: stock 5, port 5 (ran 5).

Telnet differs for Stormy: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Stormy has entered the game.

<<20>>
```

</details>

#### Stormy

Same on both (19 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
* You are responsible for knowing the rules (type 'rules').  Ignorance of
  the rules is no excuse.
* Important commands: help, commands, news, notes
* Use the delete command to erase unwanted characters

[Hit Return to continue]

Welcome to ROM 2.4.  Please do not feed the mobiles.
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Harnessimp the Swordpupil is here.
A cityguard stands here.
You have no unread notes.

<<20>>
```

</details>

### Step 329: `Stormy: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 330: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 331: `Stormy: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 332: `Harnessimp: transfer Stormy 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (5 lines).

<details><summary>output</summary>

```text
Stormy disappears in a mushroom cloud.
Stormy arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Stormy

Same on both (11 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Harnessimp the Swordpupil is here.
A cityguard stands here.

<<20>>
```

</details>

### Step 333: `Harnessimp: goto 3014`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
Stormy the Swordpupil is here.
A cityguard stands here.

<<20>>
```

</details>

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.
Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 334: `Harnessimp: wiznet on`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Welcome to Wiznet!

<<20>>
```

</details>

### Step 335: `Harnessimp: wiznet resets`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see resets on wiznet.

<<20>>
```

</details>

### Step 336: `Harnessimp: wiznet ticks`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You will no longer see ticks on wiznet.

<<20>>
```

</details>

### Step 337: `Harnessimp: rngseed 171002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 171002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 338: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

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

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<20>>
```

</details>

### Step 340: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<20>>
```

</details>

### Step 341: `Harnessimp: cast 'call lightning'`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You need bad weather.

<<20>>
```

</details>

#### Stormy

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp utters the words, 'call lightning'.

<<20>>
```

</details>

### Step 342: `Harnessimp: wait_out`

Passes: stock 13 (prompt), port 13 (prompt) (ran 13).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 343: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Market Square
  You are standing on the market square, the famous Square of Midgaard.
A large, peculiar looking statue is standing in the middle of the square.
Roads lead in every direction, north to the temple square, south to the
common square, east and westbound is the main street.
A beggar is here, asking for a few coins.
Stormy the Swordpupil is here.

<<20>>
```

</details>

### Step 344: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 77, port 77.
RNG trace: 52322 draws in 14034 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 345: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The sun slowly disappears in the west.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 346: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1257, port 1257.
RNG trace: 1180 draws in 1032 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 347: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 348: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The night has begun.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The night has begun.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 349: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2488, port 2488.
RNG trace: 1231 draws in 1079 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 350: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 351: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Stormy

Same on both (5 lines).

<details><summary>output</summary>

```text

You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 352: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3790, port 3790.
RNG trace: 1302 draws in 1146 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 353: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a cold northern gust blows.

<<20>>
```

</details>

### Step 354: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (16 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
```

</details>

#### Stormy

Same on both (20 lines).

<details><summary>output</summary>

```text

The mayor has arrived.

<<20>>
The mayor says 'Good day, citizens!'

<<20>>
The mayor leaves east.

<<20>>
The mayor has arrived.

<<20>>
The mayor leaves west.

<<20>>
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 355: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5091, port 5091.
RNG trace: 1301 draws in 1147 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 356: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudless and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 357: `Stormy: time`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>It is 10 o'clock pm, Day of the Bull, 1st the Month of Winter.
ROM started up at Thu Nov 23 21:22:20 2023⏎LF

The system time is Thu Nov 23 21:26:32 2023⏎LF
.

&lt;&lt;20&gt;&gt;</pre></td><td><pre>It is 10 o'clock pm, Day of the Bull, 1st the Month of Winter.
ROM started up at Thu Nov 23 21:22:20 2023

The system time is Thu Nov 23 21:26:32 2023
.

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 357.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-ROM started up at Thu Nov 23 21:22:20 2023⏎LF
+ROM started up at Thu Nov 23 21:22:20 2023
@@ hunk 357.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-The system time is Thu Nov 23 21:26:32 2023⏎LF
+The system time is Thu Nov 23 21:26:32 2023
```

### Step 358: `step 240`

Passes: stock 240, port 240 (ran 240).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The sky is getting cloudy.

<<20>>
```

</details>

#### Stormy

Same on both (6 lines).

<details><summary>output</summary>

```text

The sky is getting cloudy.
You are thirsty.
You are hungry.

<<20>>
```

</details>

### Step 359: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6505, port 6505.
RNG trace: 1414 draws in 1249 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 360: `Stormy: weather`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stormy

Same on both (3 lines).

<details><summary>output</summary>

```text
The sky is cloudy and a warm southerly breeze blows.

<<20>>
```

</details>

### Step 361: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6505, port 6505.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 362: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 266 draws in 238 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
