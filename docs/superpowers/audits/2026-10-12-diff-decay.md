# Differential run: `decay`

| | |
|---|---|
| Scenario | `decay` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git 3ccafcb |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 0 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 6, 8 |
| Steps | 288, 1764 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | login Owner | 13 / 13 |  | telnet |
| 7 | Owner: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 8 | login Victim | 13 / 13 |  | telnet |
| 9 | Victim: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 10 | Harnessimp: rngseed 155000 | 1 (prompt) / 1 (prompt) |  | same |
| 11 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 12 | Owner: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Victim: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Harnessimp: holylight | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Harnessimp: advance Owner 10 | 1 (prompt) / 1 (prompt) |  | same |
| 16 | Harnessimp: advance Victim 51 | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Harnessimp: transfer Owner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 18 | Harnessimp: transfer Victim 2 | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 235 / 235 | same |
| 20 | Harnessimp: rngseed 155001 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 22 | Harnessimp: load obj 3083 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: set obj potion timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: give potion Owner | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: load obj 3084 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: set obj serious timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: put serious bag | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: give bag Owner | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: set obj fountain timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load obj 3030 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: drop torch | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: set obj torch timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load obj 25 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: set obj gate timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: put bread bag | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: set obj bag timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: drop bag | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: set obj bread timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: put bread box | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: load obj 23 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: set obj disc timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: set obj disc v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: set obj disc v3 50 | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: give disc Owner | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Owner: wear disc | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load obj 23 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: set obj disc timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: set obj disc v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: set obj disc v3 50 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: give disc Victim | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Victim: wear disc | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: give bread Owner | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Owner: put bread disc | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: load obj 23 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: set obj disc timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: set obj disc v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: set obj disc v3 50 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: set obj disc extra 0 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: put bread disc | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: give disc Owner | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load obj 23 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: set obj disc timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: set obj disc v0 100 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: set obj disc v3 50 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: set obj disc extra 0 | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: put bread disc | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: drop disc | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Owner: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Owner: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: goto 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: set obj bread timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: put bread pit | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: look in pit | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: goto 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: transfer Owner 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: load obj 3043 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: set obj ring timer 2 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: give ring Owner | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Owner: sell ring | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: stat mob grocer | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: transfer Owner 2 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 173 / 173 | same |
| 96 | step 80 | 80 / 80 |  | same |
| 97 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 99 | step 80 | 80 / 80 |  | same |
| 100 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 102 | step 80 | 80 / 80 |  | same |
| 103 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 105 | step 80 | 80 / 80 |  | same |
| 106 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 108 | step 80 | 80 / 80 |  | same |
| 109 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 111 | step 80 | 80 / 80 |  | same |
| 112 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 114 | step 80 | 80 / 80 |  | same |
| 115 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3550 / 3550 | same |
| 118 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Owner: inventory | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Owner: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Owner: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Victim: equipment | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: goto 3054 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: look in pit | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: goto 3010 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: stat mob grocer | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: goto 2 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Owner: drop all | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: rngseed 155002 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: transfer Owner 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: load obj 3135 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: load obj 3031 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: drop lantern | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: drop bread | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: load obj 3129 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: drop cuffs | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: load obj 3001 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: drop bottle | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: load mob 3061 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: flag mob janitor act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 146 | step 10 | 10 / 10 |  | same |
| 147 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 148 | step 10 | 10 / 10 |  | same |
| 149 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 188 / 188 | same |
| 150 | step 10 | 10 / 10 |  | same |
| 151 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 290 / 290 | same |
| 152 | step 10 | 10 / 10 |  | same |
| 153 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 290 / 290 | same |
| 154 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: stat mob janitor | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: rngseed 155003 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: load mob 3065 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: give bread beggar | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: slay beggar | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: load mob 3062 | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: flag mob fido act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 165 | step 10 | 10 / 10 |  | same |
| 166 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 167 | step 10 | 10 / 10 |  | same |
| 168 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 98 / 98 | same |
| 169 | step 10 | 10 / 10 |  | same |
| 170 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 189 / 189 | same |
| 171 | Harnessimp: look | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Owner: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: rngseed 155004 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: set char Victim gold 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: set char Victim silver 1000 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: load mob 3005 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: flag mob thief act + sentinel | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: set char thief level 20 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | step 20 | 20 / 20 |  | same |
| 182 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 202 / 202 | same |
| 183 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 184 | step 20 | 20 / 20 |  | same |
| 185 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 304 / 304 | same |
| 186 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 187 | step 20 | 20 / 20 |  | same |
| 188 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 506 / 506 | same |
| 189 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 190 | step 20 | 20 / 20 |  | same |
| 191 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 601 / 601 | same |
| 192 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 193 | step 20 | 20 / 20 |  | same |
| 194 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 791 / 791 | same |
| 195 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 196 | step 20 | 20 / 20 |  | same |
| 197 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 895 / 895 | same |
| 198 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 199 | step 20 | 20 / 20 |  | same |
| 200 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 992 / 992 | same |
| 201 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 202 | step 20 | 20 / 20 |  | same |
| 203 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1191 / 1191 | same |
| 204 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 205 | step 20 | 20 / 20 |  | same |
| 206 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1286 / 1286 | same |
| 207 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 208 | step 20 | 20 / 20 |  | same |
| 209 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1408 / 1408 | same |
| 210 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 211 | step 20 | 20 / 20 |  | same |
| 212 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1607 / 1607 | same |
| 213 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 214 | step 20 | 20 / 20 |  | same |
| 215 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1708 / 1708 | same |
| 216 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 217 | step 20 | 20 / 20 |  | same |
| 218 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1901 / 1901 | same |
| 219 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 220 | step 20 | 20 / 20 |  | same |
| 221 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 1993 / 1993 | same |
| 222 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 223 | step 20 | 20 / 20 |  | same |
| 224 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2082 / 2082 | same |
| 225 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 226 | step 20 | 20 / 20 |  | same |
| 227 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2279 / 2279 | same |
| 228 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 229 | step 20 | 20 / 20 |  | same |
| 230 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2394 / 2394 | same |
| 231 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 232 | step 20 | 20 / 20 |  | same |
| 233 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2494 / 2494 | same |
| 234 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 235 | step 20 | 20 / 20 |  | same |
| 236 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2698 / 2698 | same |
| 237 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 238 | step 20 | 20 / 20 |  | same |
| 239 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2803 / 2803 | same |
| 240 | Victim: wait_out | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Victim: worth | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Victim: sleep | 1 (prompt) / 1 (prompt) |  | same |
| 244 | step 20 | 20 / 20 |  | same |
| 245 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 2992 / 2992 | same |
| 246 | step 20 | 20 / 20 |  | same |
| 247 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3093 / 3093 | same |
| 248 | step 20 | 20 / 20 |  | same |
| 249 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3195 / 3195 | same |
| 250 | step 20 | 20 / 20 |  | same |
| 251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3399 / 3399 | same |
| 252 | step 20 | 20 / 20 |  | same |
| 253 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3496 / 3496 | same |
| 254 | step 20 | 20 / 20 |  | same |
| 255 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3589 / 3589 | same |
| 256 | step 20 | 20 / 20 |  | same |
| 257 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3788 / 3788 | same |
| 258 | step 20 | 20 / 20 |  | same |
| 259 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3904 / 3904 | same |
| 260 | step 20 | 20 / 20 |  | same |
| 261 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 3998 / 3998 | same |
| 262 | step 20 | 20 / 20 |  | same |
| 263 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4198 / 4198 | same |
| 264 | step 20 | 20 / 20 |  | same |
| 265 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4295 / 4295 | same |
| 266 | step 20 | 20 / 20 |  | same |
| 267 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4391 / 4391 | same |
| 268 | step 20 | 20 / 20 |  | same |
| 269 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4494 / 4494 | same |
| 270 | step 20 | 20 / 20 |  | same |
| 271 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4690 / 4690 | same |
| 272 | step 20 | 20 / 20 |  | same |
| 273 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4791 / 4791 | same |
| 274 | step 20 | 20 / 20 |  | same |
| 275 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 4893 / 4893 | same |
| 276 | step 20 | 20 / 20 |  | same |
| 277 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5087 / 5087 | same |
| 278 | step 20 | 20 / 20 |  | same |
| 279 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5184 / 5184 | same |
| 280 | step 20 | 20 / 20 |  | same |
| 281 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5283 / 5283 | same |
| 282 | step 20 | 20 / 20 |  | same |
| 283 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 5499 / 5499 | same |
| 284 | Victim: wake | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Victim: worth | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: stat mob thief | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: purge | 1 (prompt) / 1 (prompt) |  | same |
| 288 | final drain | 60 / 60 |  | same |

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

### Step 6: `login Owner`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Owner: stock WILL ECHO after 'Give me a password for Owner: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Owner: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner has entered the game.

<<20>>
```

</details>

#### Owner

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Owner (Y/N)? New character.
Give me a password for Owner:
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

### Step 7: `Owner: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 8: `login Victim`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Victim: stock WILL ECHO after 'Give me a password for Victim: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Victim: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim has entered the game.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim has entered the game.

<<20>>
```

</details>

#### Victim

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Victim (Y/N)? New character.
Give me a password for Victim:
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
Owner the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 9: `Victim: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 10: `Harnessimp: rngseed 155000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 155000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 11: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 12: `Owner: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 13: `Victim: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 14: `Harnessimp: holylight`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Holy light mode on.

<<20>>
```

</details>

### Step 15: `Harnessimp: advance Owner 10`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Owner

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 10.

<<20>>
```

</details>

### Step 16: `Harnessimp: advance Victim 51`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 51.

<<20>>
```

</details>

### Step 17: `Harnessimp: transfer Owner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Owner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Owner

Same on both (9 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 18: `Harnessimp: transfer Victim 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Victim disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim arrives from a puff of smoke.

<<20>>
```

</details>

#### Victim

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Owner the Combatant is here.

<<20>>
```

</details>

### Step 19: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 235, port 235.
RNG trace: 52644 draws in 14136 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 20: `Harnessimp: rngseed 155001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 155001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 21: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Victim the Knight Hero is here.
Owner the Combatant is here.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 22: `Harnessimp: load obj 3083`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure light wounds!

<<20>>
```

</details>

### Step 23: `Harnessimp: set obj potion timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 24: `Harnessimp: give potion Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a potion of cure light wounds to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a potion of cure light wounds.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a potion of cure light wounds to Owner.

<<20>>
```

</details>

### Step 25: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 26: `Harnessimp: load obj 3084`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure serious wounds!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a potion of cure serious wounds!

<<20>>
```

</details>

### Step 27: `Harnessimp: set obj serious timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 28: `Harnessimp: put serious bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a potion of cure serious wounds in a bag.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a potion of cure serious wounds in a bag.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a potion of cure serious wounds in a bag.

<<20>>
```

</details>

### Step 29: `Harnessimp: give bag Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bag to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bag.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bag to Owner.

<<20>>
```

</details>

### Step 30: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<20>>
```

</details>

### Step 31: `Harnessimp: set obj fountain timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 32: `Harnessimp: load obj 3030`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a torch!

<<20>>
```

</details>

### Step 33: `Harnessimp: drop torch`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a torch.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a torch.

<<20>>
```

</details>

### Step 34: `Harnessimp: set obj torch timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 35: `Harnessimp: load obj 25`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a shimmering gate!

<<20>>
```

</details>

### Step 36: `Harnessimp: set obj gate timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 37: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bag!

<<20>>
```

</details>

### Step 38: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 39: `Harnessimp: put bread bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a bag.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread in a bag.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread in a bag.

<<20>>
```

</details>

### Step 40: `Harnessimp: set obj bag timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 41: `Harnessimp: drop bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bag.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bag.

<<20>>
```

</details>

### Step 42: `Harnessimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a box!

<<20>>
```

</details>

### Step 43: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 44: `Harnessimp: set obj bread timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 45: `Harnessimp: put bread box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in a box.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread in a box.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread in a box.

<<20>>
```

</details>

### Step 46: `Harnessimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a box.

<<20>>
```

</details>

### Step 47: `Harnessimp: load obj 23`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

### Step 48: `Harnessimp: set obj disc timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 49: `Harnessimp: set obj disc v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 50: `Harnessimp: set obj disc v3 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 51: `Harnessimp: give disc Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a floating disc to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a floating disc to Owner.

<<20>>
```

</details>

### Step 52: `Owner: wear disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Owner releases a floating disc to float next to him.

<<20>>
```

</details>

#### Owner

Same on both (3 lines).

<details><summary>output</summary>

```text
You release a floating disc and it floats next to you.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner releases a floating disc to float next to him.

<<20>>
```

</details>

### Step 53: `Harnessimp: load obj 23`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

### Step 54: `Harnessimp: set obj disc timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 55: `Harnessimp: set obj disc v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 56: `Harnessimp: set obj disc v3 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 57: `Harnessimp: give disc Victim`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a floating disc to Victim.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a floating disc to Victim.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a floating disc.

<<20>>
```

</details>

### Step 58: `Victim: wear disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim releases a floating disc to float next to him.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Victim releases a floating disc to float next to him.

<<20>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You release a floating disc and it floats next to you.

<<20>>
```

</details>

### Step 59: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 60: `Harnessimp: give bread Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a bread.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to Owner.

<<20>>
```

</details>

### Step 61: `Owner: put bread disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Owner puts a bread on a floating disc.

<<20>>
```

</details>

#### Owner

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread on a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner puts a bread on a floating disc.

<<20>>
```

</details>

### Step 62: `Harnessimp: load obj 23`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

### Step 63: `Harnessimp: set obj disc timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 64: `Harnessimp: set obj disc v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 65: `Harnessimp: set obj disc v3 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 66: `Harnessimp: set obj disc extra 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 67: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 68: `Harnessimp: put bread disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread on a floating disc.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread on a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread on a floating disc.

<<20>>
```

</details>

### Step 69: `Harnessimp: give disc Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a floating disc to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a floating disc to Owner.

<<20>>
```

</details>

### Step 70: `Harnessimp: load obj 23`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a floating disc!

<<20>>
```

</details>

### Step 71: `Harnessimp: set obj disc timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 72: `Harnessimp: set obj disc v0 100`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 73: `Harnessimp: set obj disc v3 50`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 74: `Harnessimp: set obj disc extra 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 75: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<20>>
```

</details>

### Step 76: `Harnessimp: put bread disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread on a floating disc.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread on a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp puts a bread on a floating disc.

<<20>>
```

</details>

### Step 77: `Harnessimp: drop disc`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a floating disc.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a floating disc.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a floating disc.

<<20>>
```

</details>

### Step 78: `Owner: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (7 lines).

<details><summary>output</summary>

```text
You are carrying:
     a floating disc
     a bag
     a potion of cure light wounds
     a map of the city of Midgaard

<<20>>
```

</details>

### Step 79: `Owner: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (8 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword
<floating nearby>   a floating disc

<<20>>
```

</details>

### Step 80: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A floating black disc hangs in the air.
     A small box.
     A small bag.
     A shimmering black gate rises from the ground, leading to parts unknown.
     A large torch.
     A small white fountain gushes forth here.
Victim the Knight Hero is here.
Owner the Combatant is here.

<<20>>
```

</details>

### Step 81: `Harnessimp: goto 3054`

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

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<20>>
```

</details>

### Step 82: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 83: `Harnessimp: set obj bread timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 84: `Harnessimp: put bread pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You put a bread in the donation pit.

<<20>>
```

</details>

### Step 85: `Harnessimp: look in pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The donation pit holds:
     a bread

<<20>>
```

</details>

### Step 86: `Harnessimp: goto 3010`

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

### Step 87: `Harnessimp: transfer Owner 3010`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Owner arrives from a puff of smoke.
Ok.

<<20>>
```

</details>

#### Owner

Same on both (10 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
The General Store
  You are inside the general store.  All sorts of items are stacked on shelves
behind the counter, safely out of your reach.
A small note hangs on the wall.
Harnessimp the Swordpupil is here.
A grocer stands at the counter, with a slightly impatient look on his face.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner disappears in a mushroom cloud.

<<20>>
```

</details>

### Step 88: `Harnessimp: load obj 3043`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a ring of protection!

<<20>>
```

</details>

### Step 89: `Harnessimp: set obj ring timer 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 90: `Harnessimp: give ring Owner`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a ring of protection to Owner.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives you a ring of protection.

<<20>>
```

</details>

### Step 91: `Owner: sell ring`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Owner sells a ring of protection.

<<20>>
```

</details>

#### Owner

Same on both (3 lines).

<details><summary>output</summary>

```text
You sell a ring of protection for 56 silver and 2 gold pieces.

<<20>>
```

</details>

### Step 92: `Harnessimp: stat mob grocer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: grocer
Vnum: 3002  Format: new  Race: human  Group: 0  Sex: male  Room: 3010
Count: 1  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 1000/1000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 900  Gold: 4  Silver: 38  Exp: 0
Armor: pierce: -165  bash: -165  slash: -165  magic: -165
Hit: 1  Dam: 22  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 5  Carry weight: 19
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge kick_dirt
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the grocer
Long  description: A grocer stands at the counter, with a slightly impatient look on his face.

<<20>>
```

</details>

### Step 93: `Harnessimp: transfer Owner 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Owner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Owner

Same on both (16 lines).

<details><summary>output</summary>

```text

Harnessimp has transferred you.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A floating black disc hangs in the air.
     A small box.
     A small bag.
     A shimmering black gate rises from the ground, leading to parts unknown.
     A large torch.
     A small white fountain gushes forth here.
Victim the Knight Hero is here.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner arrives from a puff of smoke.

<<20>>
```

</details>

### Step 94: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (15 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A floating black disc hangs in the air.
     A small box.
     A small bag.
     A shimmering black gate rises from the ground, leading to parts unknown.
     A large torch.
     A small white fountain gushes forth here.
Owner the Combatant is here.
Victim the Knight Hero is here.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<20>>
```

</details>

### Step 95: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 173, port 173.
RNG trace: 173 draws in 151 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 96: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 97: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 98: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 99: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 100: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 101: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 102: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 103: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 104: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 105: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 106: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<25>>
```

</details>

### Step 107: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 108: `step 80`

Passes: stock 80, port 80 (ran 80).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text

A floating disc flickers and vanishes, spilling its contents on the floor.
A floating disc flickers and vanishes.
A floating disc flickers and vanishes, spilling its contents on the floor.
A bag crumbles into dust.
A shimmering gate fades out of existence.
A torch crumbles into dust.
A fountain dries up.

<<20>>
```

</details>

#### Owner

Same on both (12 lines).

<details><summary>output</summary>

```text

A floating disc flickers and vanishes, spilling its contents on the floor.
A floating disc flickers and vanishes, spilling its contents on the floor.
A floating disc flickers and vanishes.
A floating disc flickers and vanishes, spilling its contents on the floor.
A bag crumbles into dust.
A shimmering gate fades out of existence.
A torch crumbles into dust.
A fountain dries up.
A potion of cure light wounds has evaporated from disuse.

<<30>>
```

</details>

#### Victim

Same on both (10 lines).

<details><summary>output</summary>

```text

A floating disc flickers and vanishes, spilling its contents on the floor.
A floating disc flickers and vanishes.
A floating disc flickers and vanishes, spilling its contents on the floor.
A bag crumbles into dust.
A shimmering gate fades out of existence.
A torch crumbles into dust.
A fountain dries up.

<<40>>
```

</details>

### Step 109: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 110: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<40>>
```

</details>

### Step 111: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 112: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 113: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<40>>
```

</details>

### Step 114: `step 80`

Passes: stock 80, port 80 (ran 80).

No output.

### Step 115: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<30>>
```

</details>

### Step 116: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<40>>
```

</details>

### Step 117: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3550, port 3550.
RNG trace: 3377 draws in 2854 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 118: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A loaf of bread is here. It doesn't look too stale.
     A small box.
Owner the Combatant is here.
Victim the Knight Hero is here.

<<20>>
```

</details>

### Step 119: `Harnessimp: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
A box holds:
     Nothing.

<<20>>
```

</details>

### Step 120: `Owner: inventory`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (5 lines).

<details><summary>output</summary>

```text
You are carrying:
     a bag
     a map of the city of Midgaard

<<30>>
```

</details>

### Step 121: `Owner: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<30>>
```

</details>

### Step 122: `Owner: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text
A bag holds:
     Nothing.

<<30>>
```

</details>

### Step 123: `Victim: equipment`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (7 lines).

<details><summary>output</summary>

```text
You are using:
<used as light>     (Glowing) a war banner
<worn on torso>     a sub issue vest
<worn as shield>    a sub issue shield
<wielded>           a sub issue sword

<<40>>
```

</details>

### Step 124: `Harnessimp: goto 3054`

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

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<30>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp leaves in a swirling mist.

<<40>>
```

</details>

### Step 125: `Harnessimp: look in pit`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
The donation pit holds:
     Nothing.

<<20>>
```

</details>

### Step 126: `Harnessimp: goto 3010`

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

### Step 127: `Harnessimp: stat mob grocer`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (22 lines).

<details><summary>output</summary>

```text
Name: grocer
Vnum: 3002  Format: new  Race: human  Group: 0  Sex: male  Room: 3010
Count: 1  Killed: 0
Str: 16(16)  Int: 16(16)  Wis: 16(16)  Dex: 16(16)  Con: 16(16)
Hp: 1000/1000  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 23  Class: mobile  Align: 900  Gold: 4  Silver: 166  Exp: 0
Armor: pierce: -165  bash: -165  slash: -165  magic: -165
Hit: 1  Dam: 22  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d8  Message:  beating
Fighting: (none)
Carry number: 4  Carry weight: 19
Act: npc sentinel no_purge
Comm: no_shout no_tell no_channels
Offense: disarm dodge kick_dirt
Immune: summon charm magic weapon
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the grocer
Long  description: A grocer stands at the counter, with a slightly impatient look on his face.

<<20>>
```

</details>

### Step 128: `Harnessimp: goto 2`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (11 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A loaf of bread is here. It doesn't look too stale.
     A small box.
Owner the Combatant is here.
Victim the Knight Hero is here.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<35>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp appears in a swirling mist.

<<50>>
```

</details>

### Step 129: `Owner: drop all`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Owner drops a bag.
Owner drops a map of the city of Midgaard.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text
You drop a bag.
You drop a map of the city of Midgaard.

<<35>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Owner drops a bag.
Owner drops a map of the city of Midgaard.

<<50>>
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

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<35>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<50>>
```

</details>

### Step 131: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<35>>
```

</details>

### Step 132: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 133: `Harnessimp: rngseed 155002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 155002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 134: `Harnessimp: transfer Owner 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
Owner disappears in a mushroom cloud.
Ok.

<<20>>
```

</details>

#### Owner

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

<<35>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Owner disappears in a mushroom cloud.

<<50>>
```

</details>

### Step 135: `Harnessimp: load obj 3135`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a fountain!

<<50>>
```

</details>

### Step 136: `Harnessimp: load obj 3031`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a hooded brass lantern!

<<50>>
```

</details>

### Step 137: `Harnessimp: drop lantern`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a hooded brass lantern.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a hooded brass lantern.

<<50>>
```

</details>

### Step 138: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<50>>
```

</details>

### Step 139: `Harnessimp: drop bread`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bread.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bread.

<<50>>
```

</details>

### Step 140: `Harnessimp: load obj 3129`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a pair of hand cuffs!

<<50>>
```

</details>

### Step 141: `Harnessimp: drop cuffs`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a pair of hand cuffs.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a pair of hand cuffs.

<<50>>
```

</details>

### Step 142: `Harnessimp: load obj 3001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bottle of beer!

<<50>>
```

</details>

### Step 143: `Harnessimp: drop bottle`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a bottle of beer.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp drops a bottle of beer.

<<50>>
```

</details>

### Step 144: `Harnessimp: load mob 3061`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the janitor!

<<50>>
```

</details>

### Step 145: `Harnessimp: flag mob janitor act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 146: `step 10`

Passes: stock 10, port 10 (ran 10).

No output.

### Step 147: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 206 draws in 174 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 148: `step 10`

Passes: stock 10, port 10 (ran 10).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<50>>
```

</details>

### Step 149: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 188, port 188.
RNG trace: 93 draws in 79 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 150: `step 10`

Passes: stock 10, port 10 (ran 10).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<50>>
```

</details>

### Step 151: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 290, port 290.
RNG trace: 102 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 152: `step 10`

Passes: stock 10, port 10 (ran 10).

No output.

### Step 153: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 290, port 290.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 154: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (12 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A loaf of bread is here. It doesn't look too stale.
     A hooded brass lantern has been left here.
     A small white fountain gushes forth here.
A janitor is walking around, cleaning up.
Victim the Knight Hero is here.

<<20>>
```

</details>

### Step 155: `Harnessimp: stat mob janitor`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (24 lines).

<details><summary>output</summary>

```text
Name: janitor
Vnum: 3061  Format: new  Race: human  Group: 0  Sex: male  Room: 2
Count: 2  Killed: 0
Str: 11(11)  Int: 11(11)  Wis: 11(11)  Dex: 11(11)  Con: 11(11)
Hp: 18/18  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 1  Class: mobile  Align: 900  Gold: 0  Silver: 10  Exp: 0
Armor: pierce: 100  bash: 100  slash: 100  magic: 100
Hit: 0  Dam: 0  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  pound
Fighting: (none)
Carry number: 2  Carry weight: 5
Act: npc sentinel stay_area wimpy
Comm: no_shout no_tell no_channels
Offense: trip assist_vnum
Vulnerable: magic
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Master: (none)  Leader: (none)  Pet: (none)
Short description: the janitor
Long  description: A janitor is walking around, cleaning up.
Mobile has special procedure spec_janitor.
The janitor picks up some trash.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The janitor picks up some trash.

<<50>>
```

</details>

### Step 156: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<50>>
```

</details>

### Step 157: `Harnessimp: rngseed 155003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 155003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 158: `Harnessimp: load mob 3065`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beggar!

<<50>>
```

</details>

### Step 159: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created a bread!

<<50>>
```

</details>

### Step 160: `Harnessimp: give bread beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You give a bread to the beggar.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp gives a bread to the beggar.

<<50>>
```

</details>

### Step 161: `Harnessimp: slay beggar`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text
You slay her in cold blood!
You hear the beggar's death cry.

<<20>>
```

</details>

#### Owner

Same on both (4 lines).

<details><summary>output</summary>

```text

You hear something's death cry.

<<35>>
```

</details>

#### Victim

Same on both (5 lines).

<details><summary>output</summary>

```text

Harnessimp slays the beggar in cold blood!
You hear the beggar's death cry.

<<50>>
```

</details>

### Step 162: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (9 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     The corpse of the beggar is lying here.
Victim the Knight Hero is here.

<<20>>
```

</details>

### Step 163: `Harnessimp: load mob 3062`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created the beastly fido!

<<50>>
```

</details>

### Step 164: `Harnessimp: flag mob fido act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 165: `step 10`

Passes: stock 10, port 10 (ran 10).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido savagely devours a corpse.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

The beastly fido savagely devours a corpse.

<<50>>
```

</details>

### Step 166: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.
RNG trace: 195 draws in 171 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 167: `step 10`

Passes: stock 10, port 10 (ran 10).

No output.

### Step 168: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 98, port 98.
RNG trace: 0 draws in 0 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 169: `step 10`

Passes: stock 10, port 10 (ran 10).

No output.

### Step 170: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 189, port 189.
RNG trace: 91 draws in 80 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 171: `Harnessimp: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (10 lines).

<details><summary>output</summary>

```text
Limbo [Room 2]
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
     A loaf of bread is here. It doesn't look too stale.
A beastly fido is here.
Victim the Knight Hero is here.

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

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<50>>
```

</details>

### Step 173: `Owner: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Owner

Same on both (2 lines).

<details><summary>output</summary>

```text

<<35>>
```

</details>

### Step 174: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 175: `Harnessimp: rngseed 155004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 155004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 176: `Harnessimp: set char Victim gold 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 177: `Harnessimp: set char Victim silver 1000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 178: `Harnessimp: load mob 3005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp has created someone!

<<50>>
```

</details>

### Step 179: `Harnessimp: flag mob thief act + sentinel`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 180: `Harnessimp: set char thief level 20`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 181: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 182: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 202, port 202.
RNG trace: 202 draws in 170 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 183: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 184: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 185: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 304, port 304.
RNG trace: 102 draws in 80 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 186: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 187: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 188: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 506, port 506.
RNG trace: 202 draws in 169 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 189: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 190: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 191: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 601, port 601.
RNG trace: 95 draws in 87 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 192: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 193: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 194: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 791, port 791.
RNG trace: 190 draws in 164 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 195: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<50>>
```

</details>

### Step 196: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 197: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 895, port 895.
RNG trace: 104 draws in 95 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 198: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 199: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 200: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 992, port 992.
RNG trace: 97 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 201: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 202: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 203: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1191, port 1191.
RNG trace: 199 draws in 166 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 204: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 205: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 206: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1286, port 1286.
RNG trace: 95 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 207: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 208: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 209: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1408, port 1408.
RNG trace: 122 draws in 89 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 210: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 211: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 212: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1607, port 1607.
RNG trace: 199 draws in 169 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 213: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 214: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 215: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1708, port 1708.
RNG trace: 101 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 216: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 217: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 218: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1901, port 1901.
RNG trace: 193 draws in 168 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 219: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 220: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 221: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 1993, port 1993.
RNG trace: 92 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 222: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 223: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 224: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2082, port 2082.
RNG trace: 89 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 225: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 226: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 227: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2279, port 2279.
RNG trace: 197 draws in 175 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 228: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<60>>
```

</details>

### Step 229: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 230: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2394, port 2394.
RNG trace: 115 draws in 94 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 231: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<70>>
```

</details>

### Step 232: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 233: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2494, port 2494.
RNG trace: 100 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 234: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<70>>
```

</details>

### Step 235: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 236: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2698, port 2698.
RNG trace: 204 draws in 169 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 237: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<70>>
```

</details>

### Step 238: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 239: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2803, port 2803.
RNG trace: 105 draws in 88 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 240: `Victim: wait_out`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (2 lines).

<details><summary>output</summary>

```text

<<70>>
```

</details>

### Step 241: `Victim: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 1000 gold, 1000 silver, and 51000 experience (1000 exp to level).

<<70>>
```

</details>

### Step 242: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: thief
Vnum: 3005  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 113/113  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -100  Gold: 0  Silver: 53  Exp: 0
Armor: pierce: 5  bash: 25  slash: 15  magic: 55
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  punch
Fighting: (none)
Carry number: 0  Carry weight: 0
Act: npc sentinel scavenger wimpy thief
Comm: no_shout no_tell no_channels
Offense: disarm dodge kick_dirt trip
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the thief
Long  description: A thief, all dressed in black.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 243: `Victim: sleep`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim goes to sleep.

<<20>>
```

</details>

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You go to sleep.

<<70>>
```

</details>

### Step 244: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 245: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 2992, port 2992.
RNG trace: 189 draws in 171 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 246: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 247: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3093, port 3093.
RNG trace: 101 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 248: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 249: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3195, port 3195.
RNG trace: 102 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 250: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 251: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3399, port 3399.
RNG trace: 204 draws in 171 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 252: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 253: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3496, port 3496.
RNG trace: 97 draws in 83 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 254: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 255: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3589, port 3589.
RNG trace: 93 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 256: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 257: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3788, port 3788.
RNG trace: 199 draws in 166 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 258: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 259: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3904, port 3904.
RNG trace: 116 draws in 96 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 260: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 261: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 3998, port 3998.
RNG trace: 94 draws in 85 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 262: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 263: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4198, port 4198.
RNG trace: 200 draws in 175 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 264: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 265: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4295, port 4295.
RNG trace: 97 draws in 89 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 266: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 267: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4391, port 4391.
RNG trace: 96 draws in 88 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 268: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 269: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4494, port 4494.
RNG trace: 203 draws in 176 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 270: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 271: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4690, port 4690.
RNG trace: 96 draws in 84 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 272: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 273: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4791, port 4791.
RNG trace: 101 draws in 88 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 274: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 275: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 4893, port 4893.
RNG trace: 102 draws in 82 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 276: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 277: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5087, port 5087.
RNG trace: 194 draws in 175 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 278: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 279: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5184, port 5184.
RNG trace: 97 draws in 87 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 280: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 281: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5283, port 5283.
RNG trace: 99 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 282: `step 20`

Passes: stock 20, port 20 (ran 20).

No output.

### Step 283: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 5499, port 5499.
RNG trace: 216 draws in 181 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 284: `Victim: wake`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Victim wakes and stands up.

<<20>>
```

</details>

#### Victim

Same on both (9 lines).

<details><summary>output</summary>

```text
You wake and stand up.
Limbo
  You are floating in a formless void, detached from all sensation of physical
matter, surrounded by swirling glowing light, which fades into the relative
darkness around you without any trace of edges or shadow.
   There is a "No Tipping" notice pinned to the darkness.
Harnessimp the Swordpupil is here.

<<150>>
```

</details>

### Step 285: `Victim: worth`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Victim

Same on both (3 lines).

<details><summary>output</summary>

```text
You have 810 gold, 810 silver, and 51000 experience (1000 exp to level).

<<150>>
```

</details>

### Step 286: `Harnessimp: stat mob thief`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (23 lines).

<details><summary>output</summary>

```text
Name: thief
Vnum: 3005  Format: new  Race: human  Group: 0  Sex: female  Room: 2
Count: 3  Killed: 0
Str: 13(13)  Int: 14(14)  Wis: 12(12)  Dex: 16(16)  Con: 13(13)
Hp: 113/113  Mana: 100/100  Move: 100/100  Practices: 0
Lv: 20  Class: mobile  Align: -100  Gold: 190  Silver: 243  Exp: 0
Armor: pierce: 5  bash: 25  slash: 15  magic: 55
Hit: 1  Dam: 1  Saves: 0  Size: medium  Position: standing  Wimpy: 0
Damage: 1d5  Message:  punch
Fighting: (none)
Carry number: 0  Carry weight: 10
Act: npc sentinel scavenger wimpy thief
Comm: no_shout no_tell no_channels
Offense: disarm dodge kick_dirt trip
Form: edible sentient biped mammal
Parts: head arms legs heart brains guts hands feet fingers ears eyes
Affected by sneak hide
Master: (none)  Leader: (none)  Pet: (none)
Short description: the thief
Long  description: A thief, all dressed in black.
Mobile has special procedure spec_thief.

<<20>>
```

</details>

### Step 287: `Harnessimp: purge`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

#### Victim

Same on both (4 lines).

<details><summary>output</summary>

```text

Harnessimp purges the room!

<<150>>
```

</details>

### Step 288: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 397 draws in 340 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
