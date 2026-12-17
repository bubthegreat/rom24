# Differential run: `output_caps`

| | |
|---|---|
| Scenario | `output_caps` |
| Seed | 7 |
| Epoch | 1700000000 |
| Stock | ROM 2.4b6 with tools/stock_c/patches (lockstep, ROM_HARNESS=1) |
| Port | git cdf6e84 |
| Rules | same seed and epoch; both servers run the same passes; step cap 200 |
| RNG trace | on: each rngcheck compares every draw since the last check (op, arguments, result, n) |
| Client | raw telnet that answers no negotiation; IAC sequences and ANSI escapes stripped from the text, and each server's sequences compared per step with their place (a note, not a hunk) |
| Result | exit 0: 0 hunks not allowed (0 timing, 0 trace), 5 allowed |
| Lagged steps | none |
| Telnet differs | 1, 4, 7, 9, 11, 636, 702 |
| Steps | 705, 821 passes |

## Summary

| Step | Command | Passes stock / port | RNG stock / port | Result |
|---|---|---|---|---|
| 1 | login Harnessimp | 13 / 13 |  | telnet |
| 2 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 3 | Harnessimp: quit | 1 (closed) / 1 (closed) |  | same |
| 4 | login Harnessimp | 6 / 6 |  | telnet |
| 5 | Harnessimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 6 | Harnessimp: rngseed 360000 | 1 (prompt) / 1 (prompt) |  | same |
| 7 | login Witness | 13 / 13 |  | telnet |
| 8 | Witness: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 9 | login Afker | 13 / 13 |  | telnet |
| 10 | Afker: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 11 | login Stuckimp | 13 / 13 |  | telnet |
| 12 | Stuckimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 13 | Harnessimp: advance stuckimp 58 | 1 (prompt) / 1 (prompt) |  | same |
| 14 | Witness: north | 1 (prompt) / 1 (prompt) |  | same |
| 15 | Witness: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 16 | Afker: north | 1 (prompt) / 1 (prompt) |  | same |
| 17 | Afker: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 18 | Stuckimp: north | 1 (prompt) / 1 (prompt) |  | same |
| 19 | Stuckimp: wait_out | 2 (prompt) / 2 (prompt) |  | same |
| 20 | Harnessimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 21 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 282 / 282 | same |
| 22 | Harnessimp: rngseed 360001 | 1 (prompt) / 1 (prompt) |  | same |
| 23 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 24 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 25 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 26 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 27 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 28 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 29 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 30 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 31 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 32 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 33 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 34 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 35 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 36 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 37 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 38 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 39 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 40 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 41 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 42 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 43 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 44 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 45 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 46 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 47 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 48 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 49 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 50 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 51 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 52 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 53 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 54 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 55 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 56 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 57 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 58 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 59 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 60 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 61 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 62 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 63 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 64 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 65 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 66 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 67 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 68 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 69 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 70 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 71 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 72 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 73 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 74 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 75 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 76 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 77 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 78 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 79 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 80 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 81 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 82 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 83 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 84 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 85 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 86 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 87 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 88 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 89 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 90 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 91 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 92 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 93 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 94 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 95 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 96 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 97 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 98 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 99 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 100 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 101 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 102 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 103 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 104 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 105 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 106 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 107 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 108 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 109 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 110 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 111 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 112 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 113 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 114 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 115 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 116 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 117 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 118 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 119 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 120 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 121 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 122 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 123 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 124 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 125 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 126 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 127 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 128 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 129 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 130 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 131 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 132 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 133 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 134 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 135 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 136 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 137 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 138 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 139 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 140 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 141 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 142 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 143 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 144 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 145 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 146 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 147 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 148 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 149 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 150 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 151 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 152 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 153 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 154 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 155 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 156 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 157 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 158 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 159 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 160 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 161 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 162 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 163 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 164 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 165 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 166 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 167 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 168 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 169 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 170 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 171 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 172 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 173 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 174 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 175 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 176 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 177 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 178 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 179 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 180 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 181 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 182 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 183 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 184 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 185 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 186 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 187 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 188 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 189 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 190 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 191 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 192 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 193 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 194 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 195 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 196 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 197 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 198 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 199 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 200 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 201 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 202 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 203 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 204 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 205 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 206 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 207 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 208 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 209 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 210 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 211 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 212 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 213 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 214 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 215 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 216 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 217 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 218 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 219 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 220 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 221 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 222 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 223 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 224 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 225 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 226 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 227 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 228 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 229 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 230 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 231 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 232 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 233 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 234 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 235 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 236 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 237 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 238 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 239 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 240 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 241 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 242 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 243 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 244 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 245 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 246 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 247 | Harnessimp: load mob 9546 | 1 (prompt) / 1 (prompt) |  | same |
| 248 | Harnessimp: mwhere conan | 1 (prompt) / 1 (prompt) |  | same |
| 249 | Harnessimp: say The link is still open. | 1 (prompt) / 1 (prompt) |  | same |
| 250 | logs: /buffer overflow past size \\d+/ | 0 / 0 |  | same |
| 251 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 6532 / 6532 | same |
| 252 | Harnessimp: rngseed 360002 | 1 (prompt) / 1 (prompt) |  | same |
| 253 | Harnessimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 254 | Harnessimp: string obj bread name zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 255 | Harnessimp: string obj zzcut short a bread with a long label for the buffer cut… | 1 (prompt) / 1 (prompt) |  | same |
| 256 | Harnessimp: set obj zzcut weight 0 | 1 (prompt) / 1 (prompt) |  | same |
| 257 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 258 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 259 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 260 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 261 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 262 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 263 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 264 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 265 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 266 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 267 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 268 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 269 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 270 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 271 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 272 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 273 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 274 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 275 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 276 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 277 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 278 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 279 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 280 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 281 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 282 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 283 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 284 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 285 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 286 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 287 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 288 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 289 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 290 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 291 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 292 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 293 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 294 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 295 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 296 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 297 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 298 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 299 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 300 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 301 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 302 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 303 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 304 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 305 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 306 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 307 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 308 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 309 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 310 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 311 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 312 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 313 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 314 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 315 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 316 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 317 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 318 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 319 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 320 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 321 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 322 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 323 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 324 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 325 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 326 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 327 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 328 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 329 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 330 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 331 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 332 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 333 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 334 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 335 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 336 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 337 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 338 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 339 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 340 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 341 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 342 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 343 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 344 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 345 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 346 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 347 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 348 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 349 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 350 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 351 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 352 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 353 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 354 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 355 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 356 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 357 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 358 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 359 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 360 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 361 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 362 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 363 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 364 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 365 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 366 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 367 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 368 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 369 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 370 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 371 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 372 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 373 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 374 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 375 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 376 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 377 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 378 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 379 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 380 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 381 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 382 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 383 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 384 | Harnessimp: clone obj zzcut | 1 (prompt) / 1 (prompt) |  | same |
| 385 | Harnessimp: load obj 3032 | 1 (prompt) / 1 (prompt) |  | same |
| 386 | Harnessimp: put all.zzcut bag | 1 (prompt) / 1 (prompt) |  | same |
| 387 | Harnessimp: combine | 1 (prompt) / 1 (prompt) |  | same |
| 388 | Harnessimp: look in bag | 1 (prompt) / 1 (prompt) |  | same |
| 389 | Harnessimp: say The link is still open. | 1 (prompt) / 1 (prompt) |  | same |
| 390 | logs: /buffer overflow past size \\d+/ | 0 / 0 |  | same |
| 391 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 144 / 144 | same |
| 392 | Harnessimp: rngseed 360003 | 1 (prompt) / 1 (prompt) |  | same |
| 393 | Afker: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 394 | Afker: afk | 1 / 1 |  | same |
| 395 | Witness: tell afker Tell 01 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 396 | Witness: tell afker Tell 02 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 397 | Witness: tell afker Tell 03 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 398 | Witness: tell afker Tell 04 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 399 | Witness: tell afker Tell 05 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 400 | Witness: tell afker Tell 06 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 401 | Witness: tell afker Tell 07 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 402 | Witness: tell afker Tell 08 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 403 | Witness: tell afker Tell 09 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 404 | Witness: tell afker Tell 10 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 405 | Witness: tell afker Tell 11 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 406 | Witness: tell afker Tell 12 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 407 | Witness: tell afker Tell 13 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 408 | Witness: tell afker Tell 14 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 409 | Witness: tell afker Tell 15 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 410 | Witness: tell afker Tell 16 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 411 | Witness: tell afker Tell 17 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 412 | Witness: tell afker Tell 18 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 413 | Witness: tell afker Tell 19 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 414 | Witness: tell afker Tell 20 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 415 | Witness: tell afker Tell 21 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 416 | Witness: tell afker Tell 22 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 417 | Witness: tell afker Tell 23 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 418 | Witness: tell afker Tell 24 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 419 | Witness: tell afker Tell 25 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 420 | Witness: tell afker Tell 26 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 421 | Witness: tell afker Tell 27 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 422 | Witness: tell afker Tell 28 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 423 | Witness: tell afker Tell 29 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 424 | Witness: tell afker Tell 30 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 425 | Witness: tell afker Tell 31 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 426 | Witness: tell afker Tell 32 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 427 | Witness: tell afker Tell 33 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 428 | Witness: tell afker Tell 34 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 429 | Witness: tell afker Tell 35 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 430 | Witness: tell afker Tell 36 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 431 | Witness: tell afker Tell 37 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 432 | Witness: tell afker Tell 38 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 433 | Witness: tell afker Tell 39 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 434 | Witness: tell afker Tell 40 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 435 | Witness: tell afker Tell 41 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 436 | Witness: tell afker Tell 42 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 437 | Witness: tell afker Tell 43 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 438 | Witness: tell afker Tell 44 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 439 | Witness: tell afker Tell 45 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 440 | Witness: tell afker Tell 46 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 441 | Witness: tell afker Tell 47 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 442 | Witness: tell afker Tell 48 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 443 | Witness: tell afker Tell 49 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 444 | Witness: tell afker Tell 50 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 445 | Witness: tell afker Tell 51 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 446 | Witness: tell afker Tell 52 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 447 | Witness: tell afker Tell 53 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 448 | Witness: tell afker Tell 54 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 449 | Witness: tell afker Tell 55 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 450 | Witness: tell afker Tell 56 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 451 | Witness: tell afker Tell 57 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 452 | Witness: tell afker Tell 58 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 453 | Witness: tell afker Tell 59 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 454 | Witness: tell afker Tell 60 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 455 | Witness: tell afker Tell 61 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 456 | Witness: tell afker Tell 62 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 457 | Witness: tell afker Tell 63 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 458 | Witness: tell afker Tell 64 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 459 | Witness: tell afker Tell 65 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 460 | Witness: tell afker Tell 66 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 461 | Witness: tell afker Tell 67 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 462 | Afker: afk | 1 / 1 |  | same |
| 463 | Afker: replay | 1 (prompt) / 1 (prompt) |  | same |
| 464 | Afker: say The link is still open. | 1 (prompt) / 1 (prompt) |  | same |
| 465 | Afker: replay | 1 (prompt) / 1 (prompt) |  | same |
| 466 | logs: /buffer overflow past size \\d+/ | 0 / 0 |  | same |
| 467 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 100 / 100 | same |
| 468 | Harnessimp: rngseed 360004 | 1 (prompt) / 1 (prompt) |  | same |
| 469 | Afker: scroll 24 | 1 (prompt) / 1 (prompt) |  | same |
| 470 | Afker: afk | 1 / 1 |  | same |
| 471 | Witness: tell afker Tell 01 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 472 | Witness: tell afker Tell 02 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 473 | Witness: tell afker Tell 03 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 474 | Witness: tell afker Tell 04 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 475 | Witness: tell afker Tell 05 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 476 | Witness: tell afker Tell 06 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 477 | Witness: tell afker Tell 07 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 478 | Witness: tell afker Tell 08 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 479 | Witness: tell afker Tell 09 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 480 | Witness: tell afker Tell 10 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 481 | Witness: tell afker Tell 11 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 482 | Witness: tell afker Tell 12 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 483 | Witness: tell afker Tell 13 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 484 | Witness: tell afker Tell 14 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 485 | Witness: tell afker Tell 15 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 486 | Witness: tell afker Tell 16 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 487 | Witness: tell afker Tell 17 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 488 | Witness: tell afker Tell 18 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 489 | Witness: tell afker Tell 19 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 490 | Witness: tell afker Tell 20 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 491 | Witness: tell afker Tell 21 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 492 | Witness: tell afker Tell 22 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 493 | Witness: tell afker Tell 23 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 494 | Witness: tell afker Tell 24 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 495 | Witness: tell afker Tell 25 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 496 | Witness: tell afker Tell 26 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 497 | Witness: tell afker Tell 27 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 498 | Witness: tell afker Tell 28 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 499 | Witness: tell afker Tell 29 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 500 | Witness: tell afker Tell 30 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 501 | Witness: tell afker Tell 31 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 502 | Witness: tell afker Tell 32 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 503 | Witness: tell afker Tell 33 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 504 | Witness: tell afker Tell 34 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 505 | Witness: tell afker Tell 35 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 506 | Witness: tell afker Tell 36 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 507 | Witness: tell afker Tell 37 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 508 | Witness: tell afker Tell 38 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 509 | Witness: tell afker Tell 39 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 510 | Witness: tell afker Tell 40 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 511 | Witness: tell afker Tell 41 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 512 | Witness: tell afker Tell 42 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 513 | Witness: tell afker Tell 43 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 514 | Witness: tell afker Tell 44 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 515 | Witness: tell afker Tell 45 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 516 | Witness: tell afker Tell 46 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 517 | Witness: tell afker Tell 47 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 518 | Witness: tell afker Tell 48 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 519 | Witness: tell afker Tell 49 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 520 | Witness: tell afker Tell 50 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 521 | Witness: tell afker Tell 51 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 522 | Witness: tell afker Tell 52 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 523 | Witness: tell afker Tell 53 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 524 | Witness: tell afker Tell 54 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 525 | Witness: tell afker Tell 55 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 526 | Witness: tell afker Tell 56 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 527 | Witness: tell afker Tell 57 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 528 | Witness: tell afker Tell 58 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 529 | Witness: tell afker Tell 59 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 530 | Witness: tell afker Tell 60 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 531 | Witness: tell afker Tell 61 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 532 | Witness: tell afker Tell 62 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 533 | Witness: tell afker Tell 63 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 534 | Witness: tell afker Tell 64 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 535 | Witness: tell afker Tell 65 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 536 | Witness: tell afker Tell 66 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 537 | Witness: tell afker Tell 67 of the replay test, the quick brown fox jumps over … | 1 (prompt) / 1 (prompt) |  | same |
| 538 | Afker: afk | 1 / 1 |  | same |
| 539 | Afker: replay | 1 (pager) / 1 (pager) |  | 1 allowed |
| 540 | Afker: (empty line, page 2) | 1 (pager) / 1 (pager) |  | 2 allowed |
| 541 | Afker: (empty line, page 3) | 1 (prompt) / 1 (prompt) |  | 2 allowed |
| 542 | Afker: say The link is still open. | 1 (prompt) / 1 (prompt) |  | same |
| 543 | logs: /buffer overflow past size \\d+/ | 0 / 0 |  | same |
| 544 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 86 / 86 | same |
| 545 | Harnessimp: rngseed 360005 | 1 (prompt) / 1 (prompt) |  | same |
| 546 | Stuckimp: scroll 0 | 1 (prompt) / 1 (prompt) |  | same |
| 547 | Stuckimp: combine | 1 (prompt) / 1 (prompt) |  | same |
| 548 | Stuckimp: load obj 3011 | 1 (prompt) / 1 (prompt) |  | same |
| 549 | Stuckimp: string obj bread name zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 550 | Stuckimp: string obj zzbox short a bread with an even longer label for the outp… | 1 (prompt) / 1 (prompt) |  | same |
| 551 | Stuckimp: set obj zzbox weight 0 | 1 (prompt) / 1 (prompt) |  | same |
| 552 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 553 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 554 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 555 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 556 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 557 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 558 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 559 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 560 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 561 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 562 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 563 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 564 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 565 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 566 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 567 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 568 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 569 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 570 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 571 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 572 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 573 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 574 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 575 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 576 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 577 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 578 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 579 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 580 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 581 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 582 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 583 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 584 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 585 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 586 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 587 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 588 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 589 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 590 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 591 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 592 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 593 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 594 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 595 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 596 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 597 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 598 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 599 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 600 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 601 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 602 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 603 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 604 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 605 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 606 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 607 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 608 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 609 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 610 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 611 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 612 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 613 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 614 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 615 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 616 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 617 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 618 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 619 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 620 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 621 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 622 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 623 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 624 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 625 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 626 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 627 | Stuckimp: clone obj zzbox | 1 (prompt) / 1 (prompt) |  | same |
| 628 | Stuckimp: load obj 3033 | 1 (prompt) / 1 (prompt) |  | same |
| 629 | Stuckimp: put all.zzbox box | 1 (prompt) / 1 (prompt) |  | same |
| 630 | Stuckimp: drop box | 1 (prompt) / 1 (prompt) |  | same |
| 631 | Stuckimp: mwhere conan | 1 (prompt) / 1 (prompt) |  | same |
| 632 | Stuckimp: look in box | 1 (prompt) / 1 (prompt) |  | same |
| 633 | Stuckimp: quit | 1 (closed) / 1 (closed) |  | same |
| 634 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 90 / 90 | same |
| 635 | Harnessimp: rngseed 360006 | 1 (prompt) / 1 (prompt) |  | same |
| 636 | login Stuckimp, SO_RCVBUF 2048 | 6 / 6 |  | telnet |
| 637 | Stuckimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 638 | Stuckimp: stall (the session stops reading) | 0 / 0 |  | same |
| 639 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 640 | Stuckimp: look in box | 1 / 1 |  | same |
| 641 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 642 | Stuckimp: look in box | 1 / 1 |  | same |
| 643 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 644 | Stuckimp: look in box | 1 / 1 |  | same |
| 645 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 646 | Stuckimp: look in box | 1 / 1 |  | same |
| 647 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 648 | Stuckimp: look in box | 1 / 1 |  | same |
| 649 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 650 | Stuckimp: look in box | 1 / 1 |  | same |
| 651 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 652 | Stuckimp: look in box | 1 / 1 |  | same |
| 653 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 654 | Stuckimp: look in box | 1 / 1 |  | same |
| 655 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 656 | Stuckimp: look in box | 1 / 1 |  | same |
| 657 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 658 | Stuckimp: look in box | 1 / 1 |  | same |
| 659 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 660 | Stuckimp: look in box | 1 / 1 |  | same |
| 661 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 662 | Stuckimp: look in box | 1 / 1 |  | same |
| 663 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 664 | Stuckimp: look in box | 1 / 1 |  | same |
| 665 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 666 | Stuckimp: look in box | 1 / 1 |  | same |
| 667 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 668 | Stuckimp: look in box | 1 / 1 |  | same |
| 669 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 670 | Stuckimp: look in box | 1 / 1 |  | same |
| 671 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 672 | Stuckimp: look in box | 1 / 1 |  | same |
| 673 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 674 | Stuckimp: look in box | 1 / 1 |  | same |
| 675 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 676 | Stuckimp: look in box | 1 / 1 |  | same |
| 677 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 678 | Stuckimp: look in box | 1 / 1 |  | same |
| 679 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 680 | Stuckimp: look in box | 1 / 1 |  | same |
| 681 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 682 | Stuckimp: look in box | 1 / 1 |  | same |
| 683 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 684 | Stuckimp: look in box | 1 / 1 |  | same |
| 685 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 686 | Stuckimp: look in box | 1 / 1 |  | same |
| 687 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 688 | Stuckimp: look in box | 1 / 1 |  | same |
| 689 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 690 | Stuckimp: look in box | 1 / 1 |  | same |
| 691 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 692 | Stuckimp: look in box | 1 / 1 |  | same |
| 693 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 694 | Stuckimp: look in box | 1 / 1 |  | same |
| 695 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 696 | Stuckimp: look in box | 1 / 1 |  | same |
| 697 | Stuckimp: mwhere conan | 1 / 1 |  | same |
| 698 | Stuckimp: look in box | 1 / 1 |  | same |
| 699 | Stuckimp: unstall (read to the close) | 0 / 0 |  | same |
| 700 | logs: /Buffer overflow\\. Closing\\./ | 0 / 0 |  | same |
| 701 | Witness: look | 1 (prompt) / 1 (prompt) |  | same |
| 702 | login Stuckimp | 4 / 4 |  | telnet |
| 703 | Stuckimp: prompt <<%h>> | 1 (prompt) / 1 (prompt) |  | same |
| 704 | Harnessimp: rngstat | 1 (prompt) / 1 (prompt) | 95 / 95 | same |
| 705 | final drain | 60 / 60 |  | same |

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

### Step 6: `Harnessimp: rngseed 360000`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360000.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 7: `login Witness`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Witness: stock WILL ECHO after 'Give me a password for Witness: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Witness: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Witness has entered the game.

<<20>>
```

</details>

#### Witness

Same on both (45 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Witness (Y/N)? New character.
Give me a password for Witness:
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

### Step 8: `Witness: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 9: `login Afker`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Afker: stock WILL ECHO after 'Give me a password for Afker: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Afker: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker has entered the game.

<<20>>
```

</details>

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker has entered the game.

<<20>>
```

</details>

#### Afker

Same on both (46 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Afker (Y/N)? New character.
Give me a password for Afker:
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
Witness the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 10: `Afker: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 11: `login Stuckimp`

Passes: stock 13, port 13 (ran 13).

Telnet differs for Stuckimp: stock WILL ECHO after 'Give me a password for Stuckimp: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'Give me a password for Stuckimp: ', WONT ECHO after ''.

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has entered the game.

<<20>>
```

</details>

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has entered the game.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has entered the game.

<<20>>
```

</details>

#### Stuckimp

Same on both (47 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Did I get that right, Stuckimp (Y/N)? New character.
Give me a password for Stuckimp:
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
Afker the Swordpupil is here.
Witness the Swordpupil is here.
Harnessimp the Swordpupil is here.
You have no unread notes.

<20hp 100m 100mv>
```

</details>

### Step 12: `Stuckimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<20>>
```

</details>

### Step 13: `Harnessimp: advance stuckimp 58`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Raising a player's level!

<<20>>
```

</details>

#### Stuckimp

Same on both (5 lines).

<details><summary>output</summary>

```text

**** OOOOHHHHHHHHHH  YYYYEEEESSS ****
You are now level 58.

<<20>>
```

</details>

### Step 14: `Witness: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Witness leaves north.

<<20>>
```

</details>

#### Witness

Same on both (7 lines).

<details><summary>output</summary>

```text
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Witness leaves north.

<<20>>
```

</details>

#### Stuckimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Witness leaves north.

<<20>>
```

</details>

### Step 15: `Witness: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Witness

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 16: `Afker: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker leaves north.

<<20>>
```

</details>

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
Afker has arrived.

<<20>>
```

</details>

#### Afker

Same on both (8 lines).

<details><summary>output</summary>

```text
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).
Witness the Swordpupil is here.

<<20>>
```

</details>

#### Stuckimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker leaves north.

<<20>>
```

</details>

### Step 17: `Afker: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Afker

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 18: `Stuckimp: north`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp leaves north.

<<20>>
```

</details>

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has arrived.

<<20>>
```

</details>

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
Stuckimp has arrived.

<<20>>
```

</details>

#### Stuckimp

Same on both (9 lines).

<details><summary>output</summary>

```text
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).
Afker the Swordpupil is here.
Witness the Swordpupil is here.

<<20>>
```

</details>

### Step 19: `Stuckimp: wait_out`

Passes: stock 2 (prompt), port 2 (prompt) (ran 2).

#### Stuckimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 20: `Harnessimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 21: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 282, port 282.
RNG trace: 52651 draws in 14148 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 22: `Harnessimp: rngseed 360001`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360001.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 23: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 24: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 25: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 26: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 27: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 28: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 29: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 30: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 31: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 32: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 33: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 34: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 35: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 36: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 37: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 38: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 39: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 40: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 41: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 42: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 43: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 44: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 45: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 46: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 47: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 48: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 49: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 50: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 51: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 52: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 53: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 54: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 55: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 56: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 57: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 58: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 59: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 60: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 61: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 62: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 63: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 64: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 65: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 66: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 67: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 68: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 69: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 70: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 71: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 72: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 73: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 74: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 75: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 76: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 77: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 78: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 79: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 80: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 81: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 82: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 83: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 84: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 85: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 86: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 87: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 88: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 89: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 90: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 91: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 92: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 93: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 94: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 95: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 96: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 97: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 98: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 99: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 100: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 101: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 102: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 103: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 104: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 105: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 106: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 107: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 108: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 109: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 110: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 111: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 112: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 113: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 114: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 115: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 116: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 117: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 118: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 119: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 120: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 121: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 122: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 123: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 124: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 125: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 126: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 127: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 128: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 129: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 130: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 131: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 132: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 133: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 134: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 135: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 136: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 137: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 138: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 139: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 140: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 141: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 142: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 143: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 144: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 145: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 146: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 147: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 148: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 149: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 150: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 151: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 152: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 153: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 154: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 155: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 156: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 157: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 158: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 159: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 160: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 161: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 162: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 163: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 164: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 165: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 166: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 167: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 168: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 169: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 170: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 171: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 172: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 173: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 174: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 175: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 176: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 177: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 178: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 179: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 180: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 181: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 182: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 183: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 184: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 185: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 186: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 187: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 188: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 189: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 190: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 191: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 192: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 193: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 194: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 195: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 196: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 197: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 198: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 199: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 200: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 201: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 202: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 203: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 204: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 205: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 206: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 207: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 208: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 209: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 210: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 211: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 212: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 213: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 214: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 215: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 216: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 217: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 218: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 219: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 220: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 221: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 222: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 223: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 224: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 225: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 226: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 227: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 228: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 229: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 230: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 231: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 232: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 233: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 234: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 235: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 236: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 237: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 238: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 239: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 240: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 241: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 242: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 243: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 244: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 245: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 246: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 247: `Harnessimp: load mob 9546`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 248: `Harnessimp: mwhere conan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (223 lines).

<details><summary>output</summary>

```text
  1) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  2) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  3) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  4) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  5) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  6) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  7) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  8) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  9) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 10) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 11) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 12) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 13) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 14) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 15) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 16) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 17) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 18) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 19) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 20) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 21) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 22) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 23) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 24) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 25) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 26) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 27) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 28) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 29) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 30) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 31) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 32) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 33) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 34) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 35) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 36) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 37) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 38) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 39) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 40) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 41) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 42) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 43) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 44) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 45) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 46) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 47) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 48) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 49) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 50) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 51) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 52) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 53) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 54) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 55) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 56) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 57) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 58) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 59) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 60) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 61) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 62) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 63) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 64) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 65) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 66) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 67) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 68) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 69) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 70) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 71) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 72) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 73) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 74) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 75) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 76) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 77) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 78) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 79) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 80) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 81) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 82) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 83) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 84) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 85) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 86) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 87) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 88) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 89) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 90) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 91) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 92) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 93) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 94) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 95) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 96) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 97) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 98) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 99) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
100) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
101) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
102) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
103) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
104) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
105) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
106) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
107) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
108) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
109) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
110) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
111) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
112) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
113) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
114) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
115) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
116) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
117) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
118) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
119) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
120) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
121) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
122) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
123) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
124) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
125) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
126) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
127) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
128) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
129) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
130) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
131) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
132) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
133) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
134) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
135) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
136) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
137) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
138) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
139) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
140) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
141) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
142) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
143) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
144) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
145) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
146) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
147) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
148) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
149) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
150) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
151) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
152) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
153) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
154) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
155) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
156) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
157) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
158) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
159) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
160) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
161) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
162) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
163) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
164) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
165) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
166) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
167) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
168) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
169) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
170) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
171) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
172) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
173) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
174) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
175) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
176) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
177) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
178) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
179) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
180) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
181) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
182) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
183) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
184) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
185) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
186) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
187) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
188) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
189) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
190) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
191) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
192) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
193) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
194) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
195) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
196) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
197) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
198) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
199) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
200) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
201) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
202) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
203) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
204) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
205) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
206) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
207) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
208) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
209) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
210) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
211) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
212) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
213) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
214) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
215) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
216) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
217) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
218) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
219) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
220) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
221) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School

<<20>>
```

</details>

### Step 249: `Harnessimp: say The link is still open.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'The link is still open.'

<<20>>
```

</details>

### Step 250: `logs: /buffer overflow past size \d+/`

Passes: stock 0, port 0 (ran 0).

#### log /buffer overflow past size \d+/

Same on both (2 lines).

<details><summary>output</summary>

```text
buffer overflow past size 16384

```

</details>

### Step 251: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 6532, port 6532.
RNG trace: 6532 draws in 1397 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 252: `Harnessimp: rngseed 360002`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360002.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 253: `Harnessimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 254: `Harnessimp: string obj bread name zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 255: `Harnessimp: string obj zzcut short a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 256: `Harnessimp: set obj zzcut weight 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 257: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 258: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 259: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 260: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 261: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 262: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 263: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 264: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 265: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 266: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 267: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 268: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 269: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 270: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 271: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 272: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 273: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 274: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 275: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 276: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 277: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 278: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 279: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 280: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 281: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 282: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 283: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 284: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 285: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 286: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 287: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 288: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 289: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 290: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 291: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 292: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 293: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 294: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 295: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 296: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 297: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 298: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 299: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 300: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 301: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 302: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 303: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 304: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 305: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 306: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 307: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 308: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 309: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 310: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 311: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 312: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 313: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 314: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 315: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 316: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 317: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 318: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 319: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 320: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 321: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 322: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 323: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 324: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 325: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 326: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 327: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 328: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 329: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 330: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 331: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 332: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 333: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 334: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 335: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 336: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 337: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 338: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 339: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 340: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 341: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 342: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 343: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 344: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 345: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 346: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 347: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 348: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 349: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 350: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 351: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 352: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 353: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 354: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 355: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 356: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 357: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 358: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 359: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 360: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 361: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 362: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 363: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 364: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 365: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 366: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 367: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 368: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 369: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 370: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 371: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 372: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 373: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 374: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 375: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 376: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 377: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 378: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 379: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 380: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 381: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 382: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 383: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 384: `Harnessimp: clone obj zzcut`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label..

<<20>>
```

</details>

### Step 385: `Harnessimp: load obj 3032`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<20>>
```

</details>

### Step 386: `Harnessimp: put all.zzcut bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (131 lines).

<details><summary>output</summary>

```text
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.
You put a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label. in a bag.

<<20>>
```

</details>

### Step 387: `Harnessimp: combine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Long inventory selected.

<<20>>
```

</details>

### Step 388: `Harnessimp: look in bag`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (130 lines).

<details><summary>output</summary>

```text
A bag holds:
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
a bread with a long label for the buffer cut test a bread with a long label for the buffer cut test a bread with a long label.
<<20>>
```

</details>

### Step 389: `Harnessimp: say The link is still open.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'The link is still open.'

<<20>>
```

</details>

### Step 390: `logs: /buffer overflow past size \d+/`

Passes: stock 0, port 0 (ran 0).

#### log /buffer overflow past size \d+/

Same on both (2 lines).

<details><summary>output</summary>

```text
buffer overflow past size 16384

```

</details>

### Step 391: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 144, port 144.
RNG trace: 144 draws in 144 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 392: `Harnessimp: rngseed 360003`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360003.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 393: `Afker: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<20>>
```

</details>

### Step 394: `Afker: afk`

Passes: stock 1, port 1 (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now in AFK mode.

<AFK>
```

</details>

### Step 395: `Witness: tell afker Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 396: `Witness: tell afker Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 397: `Witness: tell afker Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 398: `Witness: tell afker Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 399: `Witness: tell afker Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 400: `Witness: tell afker Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 401: `Witness: tell afker Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 402: `Witness: tell afker Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 403: `Witness: tell afker Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 404: `Witness: tell afker Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 405: `Witness: tell afker Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 406: `Witness: tell afker Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 407: `Witness: tell afker Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 408: `Witness: tell afker Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 409: `Witness: tell afker Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 410: `Witness: tell afker Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 411: `Witness: tell afker Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 412: `Witness: tell afker Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 413: `Witness: tell afker Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 414: `Witness: tell afker Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 415: `Witness: tell afker Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 416: `Witness: tell afker Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 417: `Witness: tell afker Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 418: `Witness: tell afker Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 419: `Witness: tell afker Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 420: `Witness: tell afker Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 421: `Witness: tell afker Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 422: `Witness: tell afker Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 423: `Witness: tell afker Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 424: `Witness: tell afker Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 425: `Witness: tell afker Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 426: `Witness: tell afker Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 427: `Witness: tell afker Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 428: `Witness: tell afker Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 429: `Witness: tell afker Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 430: `Witness: tell afker Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 431: `Witness: tell afker Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 432: `Witness: tell afker Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 433: `Witness: tell afker Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 434: `Witness: tell afker Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 435: `Witness: tell afker Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 436: `Witness: tell afker Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 437: `Witness: tell afker Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 438: `Witness: tell afker Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 439: `Witness: tell afker Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 440: `Witness: tell afker Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 441: `Witness: tell afker Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 442: `Witness: tell afker Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 443: `Witness: tell afker Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 444: `Witness: tell afker Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 445: `Witness: tell afker Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 446: `Witness: tell afker Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 447: `Witness: tell afker Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 448: `Witness: tell afker Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 449: `Witness: tell afker Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 450: `Witness: tell afker Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 451: `Witness: tell afker Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 452: `Witness: tell afker Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 453: `Witness: tell afker Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 454: `Witness: tell afker Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 455: `Witness: tell afker Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 456: `Witness: tell afker Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 457: `Witness: tell afker Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 458: `Witness: tell afker Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 459: `Witness: tell afker Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 460: `Witness: tell afker Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 461: `Witness: tell afker Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 462: `Afker: afk`

Passes: stock 1, port 1 (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
AFK mode removed. Type 'replay' to see tells.

<<20>>
```

</details>

### Step 463: `Afker: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

Same on both (67 lines).

<details><summary>output</summary>

```text
Witness tells you 'Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the'
Witness tells you 'Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the'
Witness tells you 'Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the'
Witness tells you 'Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the'
Witness tells you 'Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the'
Witness tells you 'Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the'
Witness tells you 'Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the'
Witness tells you 'Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the'
Witness tells you 'Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the'
Witness tells you 'Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the'
Witness tells you 'Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the'
Witness tells you 'Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the'
Witness tells you 'Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the'
Witness tells you 'Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the'
Witness tells you 'Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the'
Witness tells you 'Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the'
Witness tells you 'Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the'
Witness tells you 'Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the'
Witness tells you 'Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the'
Witness tells you 'Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the'
Witness tells you 'Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the'
Witness tells you 'Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the'
Witness tells you 'Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the'
Witness tells you 'Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the'
Witness tells you 'Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the'
Witness tells you 'Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the'
Witness tells you 'Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the'
Witness tells you 'Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the'
Witness tells you 'Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the'
Witness tells you 'Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the'
Witness tells you 'Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the'
Witness tells you 'Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the'
Witness tells you 'Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the'
Witness tells you 'Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the'
Witness tells you 'Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the'
Witness tells you 'Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the'
Witness tells you 'Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the'
Witness tells you 'Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the'
Witness tells you 'Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the'
Witness tells you 'Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the'
Witness tells you 'Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the'
Witness tells you 'Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the'
Witness tells you 'Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the'
Witness tells you 'Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the'
Witness tells you 'Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the'
Witness tells you 'Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the'
Witness tells you 'Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the'
Witness tells you 'Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the'
Witness tells you 'Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the'
Witness tells you 'Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the'
Witness tells you 'Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the'
Witness tells you 'Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the'
Witness tells you 'Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the'
Witness tells you 'Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the'
Witness tells you 'Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the'
Witness tells you 'Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the'
Witness tells you 'Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the'
Witness tells you 'Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the'
Witness tells you 'Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the'
Witness tells you 'Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the'
Witness tells you 'Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the'
Witness tells you 'Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the'
Witness tells you 'Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the'
Witness tells you 'Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the'
Witness tells you 'Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the'

<<20>>
```

</details>

### Step 464: `Afker: say The link is still open.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker says 'The link is still open.'

<<20>>
```

</details>

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'The link is still open.'

<<20>>
```

</details>

#### Stuckimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker says 'The link is still open.'

<<42>>
```

</details>

### Step 465: `Afker: replay`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
You have no tells to replay.

<<20>>
```

</details>

### Step 466: `logs: /buffer overflow past size \d+/`

Passes: stock 0, port 0 (ran 0).

#### log /buffer overflow past size \d+/

Same on both (2 lines).

<details><summary>output</summary>

```text
buffer overflow past size 16384

```

</details>

### Step 467: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 100, port 100.
RNG trace: 100 draws in 98 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 468: `Harnessimp: rngseed 360004`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360004.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 469: `Afker: scroll 24`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
Scroll set to 24 lines.

<<20>>
```

</details>

### Step 470: `Afker: afk`

Passes: stock 1, port 1 (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
You are now in AFK mode.

<AFK>
```

</details>

### Step 471: `Witness: tell afker Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 472: `Witness: tell afker Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 473: `Witness: tell afker Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 474: `Witness: tell afker Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 475: `Witness: tell afker Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 476: `Witness: tell afker Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 477: `Witness: tell afker Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 478: `Witness: tell afker Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 479: `Witness: tell afker Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 480: `Witness: tell afker Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 481: `Witness: tell afker Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 482: `Witness: tell afker Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 483: `Witness: tell afker Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 484: `Witness: tell afker Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 485: `Witness: tell afker Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 486: `Witness: tell afker Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 487: `Witness: tell afker Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 488: `Witness: tell afker Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 489: `Witness: tell afker Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 490: `Witness: tell afker Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 491: `Witness: tell afker Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 492: `Witness: tell afker Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 493: `Witness: tell afker Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 494: `Witness: tell afker Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 495: `Witness: tell afker Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 496: `Witness: tell afker Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 497: `Witness: tell afker Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 498: `Witness: tell afker Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 499: `Witness: tell afker Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 500: `Witness: tell afker Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 501: `Witness: tell afker Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 502: `Witness: tell afker Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 503: `Witness: tell afker Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 504: `Witness: tell afker Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 505: `Witness: tell afker Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 506: `Witness: tell afker Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 507: `Witness: tell afker Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 508: `Witness: tell afker Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 509: `Witness: tell afker Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 510: `Witness: tell afker Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 511: `Witness: tell afker Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 512: `Witness: tell afker Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 513: `Witness: tell afker Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 514: `Witness: tell afker Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 515: `Witness: tell afker Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 516: `Witness: tell afker Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 517: `Witness: tell afker Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 518: `Witness: tell afker Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 519: `Witness: tell afker Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 520: `Witness: tell afker Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 521: `Witness: tell afker Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 522: `Witness: tell afker Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 523: `Witness: tell afker Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 524: `Witness: tell afker Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 525: `Witness: tell afker Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 526: `Witness: tell afker Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 527: `Witness: tell afker Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 528: `Witness: tell afker Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 529: `Witness: tell afker Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 530: `Witness: tell afker Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 531: `Witness: tell afker Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 532: `Witness: tell afker Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 533: `Witness: tell afker Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 534: `Witness: tell afker Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 535: `Witness: tell afker Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 536: `Witness: tell afker Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the replay test, the quick brown fox jumps over the lazy dog Tell 66 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 537: `Witness: tell afker Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the replay test, the quick brown fox jumps over the lazy dog Tell 67 of the`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (3 lines).

<details><summary>output</summary>

```text
He is AFK, but your tell will go through when he returns.

<<20>>
```

</details>

### Step 538: `Afker: afk`

Passes: stock 1, port 1 (ran 1).

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
AFK mode removed. Type 'replay' to see tells.

<<20>>
```

</details>

### Step 539: `Afker: replay`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Afker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Witness tells you 'Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the'
Witness tells you 'Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the'
Witness tells you 'Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the'
Witness tells you 'Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the'
Witness tells you 'Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the'
Witness tells you 'Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the'
Witness tells you 'Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the'
Witness tells you 'Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the'
Witness tells you 'Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the'
Witness tells you 'Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the'
Witness tells you 'Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the'
Witness tells you 'Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the'
Witness tells you 'Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the'
Witness tells you 'Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the'
Witness tells you 'Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the'
Witness tells you 'Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the'
Witness tells you 'Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the'
Witness tells you 'Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the'
Witness tells you 'Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the'
Witness tells you 'Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the'
Witness tells you 'Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the'
Witness tells you 'Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the'⏎LF
[Hit Return to continue]
</pre></td><td><pre>Witness tells you 'Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the replay test, the quick brown fox jumps over the lazy dog Tell 01 of the'
Witness tells you 'Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the replay test, the quick brown fox jumps over the lazy dog Tell 02 of the'
Witness tells you 'Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the replay test, the quick brown fox jumps over the lazy dog Tell 03 of the'
Witness tells you 'Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the replay test, the quick brown fox jumps over the lazy dog Tell 04 of the'
Witness tells you 'Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the replay test, the quick brown fox jumps over the lazy dog Tell 05 of the'
Witness tells you 'Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the replay test, the quick brown fox jumps over the lazy dog Tell 06 of the'
Witness tells you 'Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the replay test, the quick brown fox jumps over the lazy dog Tell 07 of the'
Witness tells you 'Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the replay test, the quick brown fox jumps over the lazy dog Tell 08 of the'
Witness tells you 'Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the replay test, the quick brown fox jumps over the lazy dog Tell 09 of the'
Witness tells you 'Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the replay test, the quick brown fox jumps over the lazy dog Tell 10 of the'
Witness tells you 'Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the replay test, the quick brown fox jumps over the lazy dog Tell 11 of the'
Witness tells you 'Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the replay test, the quick brown fox jumps over the lazy dog Tell 12 of the'
Witness tells you 'Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the replay test, the quick brown fox jumps over the lazy dog Tell 13 of the'
Witness tells you 'Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the replay test, the quick brown fox jumps over the lazy dog Tell 14 of the'
Witness tells you 'Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the replay test, the quick brown fox jumps over the lazy dog Tell 15 of the'
Witness tells you 'Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the replay test, the quick brown fox jumps over the lazy dog Tell 16 of the'
Witness tells you 'Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the replay test, the quick brown fox jumps over the lazy dog Tell 17 of the'
Witness tells you 'Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the replay test, the quick brown fox jumps over the lazy dog Tell 18 of the'
Witness tells you 'Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the replay test, the quick brown fox jumps over the lazy dog Tell 19 of the'
Witness tells you 'Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the replay test, the quick brown fox jumps over the lazy dog Tell 20 of the'
Witness tells you 'Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the replay test, the quick brown fox jumps over the lazy dog Tell 21 of the'
Witness tells you 'Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the'
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 539.1 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-Witness tells you 'Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the'⏎LF
+Witness tells you 'Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the replay test, the quick brown fox jumps over the lazy dog Tell 22 of the'
```

### Step 540: `Afker: (empty line, page 2)`

Passes: stock 1 (pager), port 1 (pager) (ran 1).

#### Afker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>␍Witness tells you 'Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the'
Witness tells you 'Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the'
Witness tells you 'Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the'
Witness tells you 'Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the'
Witness tells you 'Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the'
Witness tells you 'Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the'
Witness tells you 'Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the'
Witness tells you 'Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the'
Witness tells you 'Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the'
Witness tells you 'Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the'
Witness tells you 'Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the'
Witness tells you 'Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the'
Witness tells you 'Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the'
Witness tells you 'Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the'
Witness tells you 'Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the'
Witness tells you 'Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the'
Witness tells you 'Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the'
Witness tells you 'Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the'
Witness tells you 'Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the'
Witness tells you 'Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the'
Witness tells you 'Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the'
[Hit Return to continue]
</pre></td><td><pre>Witness tells you 'Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the'
Witness tells you 'Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the replay test, the quick brown fox jumps over the lazy dog Tell 24 of the'
Witness tells you 'Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the replay test, the quick brown fox jumps over the lazy dog Tell 25 of the'
Witness tells you 'Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the replay test, the quick brown fox jumps over the lazy dog Tell 26 of the'
Witness tells you 'Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the replay test, the quick brown fox jumps over the lazy dog Tell 27 of the'
Witness tells you 'Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the replay test, the quick brown fox jumps over the lazy dog Tell 28 of the'
Witness tells you 'Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the replay test, the quick brown fox jumps over the lazy dog Tell 29 of the'
Witness tells you 'Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the replay test, the quick brown fox jumps over the lazy dog Tell 30 of the'
Witness tells you 'Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the replay test, the quick brown fox jumps over the lazy dog Tell 31 of the'
Witness tells you 'Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the replay test, the quick brown fox jumps over the lazy dog Tell 32 of the'
Witness tells you 'Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the replay test, the quick brown fox jumps over the lazy dog Tell 33 of the'
Witness tells you 'Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the replay test, the quick brown fox jumps over the lazy dog Tell 34 of the'
Witness tells you 'Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the replay test, the quick brown fox jumps over the lazy dog Tell 35 of the'
Witness tells you 'Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the replay test, the quick brown fox jumps over the lazy dog Tell 36 of the'
Witness tells you 'Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the replay test, the quick brown fox jumps over the lazy dog Tell 37 of the'
Witness tells you 'Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the replay test, the quick brown fox jumps over the lazy dog Tell 38 of the'
Witness tells you 'Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the replay test, the quick brown fox jumps over the lazy dog Tell 39 of the'
Witness tells you 'Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the replay test, the quick brown fox jumps over the lazy dog Tell 40 of the'
Witness tells you 'Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the replay test, the quick brown fox jumps over the lazy dog Tell 41 of the'
Witness tells you 'Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the replay test, the quick brown fox jumps over the lazy dog Tell 42 of the'
Witness tells you 'Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the replay test, the quick brown fox jumps over the lazy dog Tell 43 of the'
Witness tells you 'Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the'
[Hit Return to continue]
</pre></td></tr></table>

```diff
@@ hunk 540.1 (changed) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
-␍Witness tells you 'Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the'
+Witness tells you 'Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the replay test, the quick brown fox jumps over the lazy dog Tell 23 of the'
@@ hunk 540.2 (port only) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
+Witness tells you 'Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the'
```

### Step 541: `Afker: (empty line, page 3)`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Afker

<table><tr><th>stock</th><th>port</th></tr>
<tr><td><pre>Witness tells you 'Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the'
Witness tells you 'Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the'
Witness tells you 'Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the'
Witness tells you 'Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the'
Witness tells you 'Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the'
Witness tells you 'Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the'
Witness tells you 'Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the'
Witness tells you 'Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the'
Witness tells you 'Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the'
Witness tells you 'Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the'
Witness tells you 'Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the'
Witness tells you 'Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the'
Witness tells you 'Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the'
Witness tells you 'Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the'
Witness tells you 'Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the'
Witness tells you 'Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the'
Witness tells you 'Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the'
Witness tells you 'Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the'
Witness tells you 'Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the'
Witness tells you 'Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the'
Witness tells you 'Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the'
Witness tells you 'Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the'⏎LF

&lt;&lt;20&gt;&gt;</pre></td><td><pre>Witness tells you 'Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the replay test, the quick brown fox jumps over the lazy dog Tell 45 of the'
Witness tells you 'Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the replay test, the quick brown fox jumps over the lazy dog Tell 46 of the'
Witness tells you 'Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the replay test, the quick brown fox jumps over the lazy dog Tell 47 of the'
Witness tells you 'Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the replay test, the quick brown fox jumps over the lazy dog Tell 48 of the'
Witness tells you 'Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the replay test, the quick brown fox jumps over the lazy dog Tell 49 of the'
Witness tells you 'Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the replay test, the quick brown fox jumps over the lazy dog Tell 50 of the'
Witness tells you 'Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the replay test, the quick brown fox jumps over the lazy dog Tell 51 of the'
Witness tells you 'Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the replay test, the quick brown fox jumps over the lazy dog Tell 52 of the'
Witness tells you 'Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the replay test, the quick brown fox jumps over the lazy dog Tell 53 of the'
Witness tells you 'Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the replay test, the quick brown fox jumps over the lazy dog Tell 54 of the'
Witness tells you 'Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the replay test, the quick brown fox jumps over the lazy dog Tell 55 of the'
Witness tells you 'Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the replay test, the quick brown fox jumps over the lazy dog Tell 56 of the'
Witness tells you 'Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the replay test, the quick brown fox jumps over the lazy dog Tell 57 of the'
Witness tells you 'Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the replay test, the quick brown fox jumps over the lazy dog Tell 58 of the'
Witness tells you 'Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the replay test, the quick brown fox jumps over the lazy dog Tell 59 of the'
Witness tells you 'Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the replay test, the quick brown fox jumps over the lazy dog Tell 60 of the'
Witness tells you 'Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the replay test, the quick brown fox jumps over the lazy dog Tell 61 of the'
Witness tells you 'Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the replay test, the quick brown fox jumps over the lazy dog Tell 62 of the'
Witness tells you 'Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the replay test, the quick brown fox jumps over the lazy dog Tell 63 of the'
Witness tells you 'Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the replay test, the quick brown fox jumps over the lazy dog Tell 64 of the'
Witness tells you 'Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the'

&lt;&lt;20&gt;&gt;</pre></td></tr></table>

```diff
@@ hunk 541.1 (stock only) allowed: PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." Stock show_string (comm.c 2395-2402) stops a full page between the \n and the \r of its last line; the next page starts with that \r and counts it as a line. @@
-Witness tells you 'Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the replay test, the quick brown fox jumps over the lazy dog Tell 44 of the'
@@ hunk 541.2 (changed) allowed: PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied". @@
-Witness tells you 'Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the'⏎LF
+Witness tells you 'Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the replay test, the quick brown fox jumps over the lazy dog Tell 65 of the'
```

### Step 542: `Afker: say The link is still open.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker says 'The link is still open.'

<<20>>
```

</details>

#### Afker

Same on both (3 lines).

<details><summary>output</summary>

```text
You say 'The link is still open.'

<<20>>
```

</details>

#### Stuckimp

Same on both (4 lines).

<details><summary>output</summary>

```text

Afker says 'The link is still open.'

<<42>>
```

</details>

### Step 543: `logs: /buffer overflow past size \d+/`

Passes: stock 0, port 0 (ran 0).

#### log /buffer overflow past size \d+/

Same on both (2 lines).

<details><summary>output</summary>

```text
buffer overflow past size 16384

```

</details>

### Step 544: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 86, port 86.
RNG trace: 86 draws in 86 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 545: `Harnessimp: rngseed 360005`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360005.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 546: `Stuckimp: scroll 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Paging disabled.

<<42>>
```

</details>

### Step 547: `Stuckimp: combine`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Long inventory selected.

<<42>>
```

</details>

### Step 548: `Stuckimp: load obj 3011`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread!

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread!

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<42>>
```

</details>

### Step 549: `Stuckimp: string obj bread name zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<42>>
```

</details>

### Step 550: `Stuckimp: string obj zzbox short a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<42>>
```

</details>

### Step 551: `Stuckimp: set obj zzbox weight 0`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<42>>
```

</details>

### Step 552: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 553: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 554: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 555: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 556: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 557: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 558: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 559: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 560: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 561: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 562: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 563: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 564: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 565: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 566: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 567: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 568: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 569: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 570: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 571: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 572: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 573: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 574: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 575: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 576: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 577: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 578: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 579: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 580: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 581: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 582: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 583: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 584: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 585: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 586: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 587: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 588: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 589: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 590: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 591: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 592: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 593: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 594: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 595: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 596: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 597: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 598: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 599: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 600: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 601: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 602: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 603: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 604: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 605: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 606: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 607: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 608: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 609: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 610: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 611: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 612: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 613: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 614: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 615: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 616: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 617: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 618: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 619: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 620: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 621: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 622: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 623: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 624: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 625: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 626: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 627: `Stuckimp: clone obj zzbox`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You clone a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even..

<<42>>
```

</details>

### Step 628: `Stuckimp: load obj 3033`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a box!

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has created a box!

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Ok.

<<42>>
```

</details>

### Step 629: `Stuckimp: put all.zzbox box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (80 lines).

<details><summary>output</summary>

```text

Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.

<<20>>
```

</details>

#### Afker

Same on both (80 lines).

<details><summary>output</summary>

```text

Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
Stuckimp puts a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.

<<20>>
```

</details>

#### Stuckimp

Same on both (79 lines).

<details><summary>output</summary>

```text
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.
You put a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even. in a box.

<<42>>
```

</details>

### Step 630: `Stuckimp: drop box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp drops a box.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp drops a box.

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
You drop a box.

<<42>>
```

</details>

### Step 631: `Stuckimp: mwhere conan`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (223 lines).

<details><summary>output</summary>

```text
  1) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  2) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  3) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  4) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  5) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  6) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  7) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  8) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
  9) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 10) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 11) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 12) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 13) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 14) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 15) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 16) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 17) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 18) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 19) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 20) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 21) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 22) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 23) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 24) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 25) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 26) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 27) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 28) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 29) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 30) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 31) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 32) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 33) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 34) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 35) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 36) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 37) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 38) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 39) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 40) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 41) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 42) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 43) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 44) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 45) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 46) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 47) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 48) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 49) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 50) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 51) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 52) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 53) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 54) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 55) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 56) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 57) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 58) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 59) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 60) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 61) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 62) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 63) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 64) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 65) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 66) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 67) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 68) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 69) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 70) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 71) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 72) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 73) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 74) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 75) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 76) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 77) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 78) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 79) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 80) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 81) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 82) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 83) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 84) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 85) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 86) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 87) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 88) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 89) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 90) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 91) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 92) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 93) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 94) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 95) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 96) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 97) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 98) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
 99) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
100) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
101) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
102) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
103) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
104) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
105) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
106) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
107) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
108) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
109) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
110) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
111) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
112) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
113) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
114) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
115) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
116) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
117) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
118) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
119) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
120) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
121) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
122) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
123) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
124) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
125) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
126) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
127) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
128) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
129) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
130) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
131) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
132) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
133) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
134) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
135) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
136) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
137) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
138) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
139) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
140) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
141) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
142) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
143) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
144) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
145) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
146) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
147) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
148) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
149) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
150) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
151) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
152) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
153) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
154) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
155) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
156) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
157) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
158) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
159) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
160) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
161) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
162) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
163) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
164) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
165) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
166) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
167) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
168) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
169) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
170) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
171) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
172) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
173) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
174) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
175) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
176) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
177) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
178) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
179) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
180) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
181) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
182) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
183) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
184) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
185) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
186) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
187) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
188) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
189) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
190) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
191) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
192) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
193) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
194) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
195) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
196) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
197) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
198) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
199) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
200) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
201) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
202) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
203) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
204) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
205) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
206) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
207) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
208) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
209) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
210) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
211) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
212) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
213) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
214) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
215) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
216) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
217) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
218) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
219) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
220) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School
221) [ 9546] Conan the Librarian          [ 3700] Entrance to Mud School

<<42>>
```

</details>

### Step 632: `Stuckimp: look in box`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (80 lines).

<details><summary>output</summary>

```text
A box holds:
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.
a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even longer label for the output close test a bread with an even.

<<42>>
```

</details>

### Step 633: `Stuckimp: quit`

Passes: stock 1 (closed), port 1 (closed) (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has left the game.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has left the game.

<<20>>
```

</details>

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Alas, all good things must come to an end.
[connection closed]

```

</details>

### Step 634: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 90, port 90.
RNG trace: 90 draws in 90 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 635: `Harnessimp: rngseed 360006`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
Seeded both servers with 360006.

#### Harnessimp

Same on both (2 lines).

<details><summary>output</summary>

```text

<<20>>
```

</details>

### Step 636: `login Stuckimp, SO_RCVBUF 2048`

Passes: stock 6, port 6 (ran 6).

Telnet differs for Stuckimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has entered the game.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has entered the game.

<<20>>
```

</details>

#### Stuckimp

Same on both (33 lines).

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
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).
A small box.
Afker the Swordpupil is here.
Witness the Swordpupil is here.
You have no unread notes.

<<42>>
```

</details>

### Step 637: `Stuckimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<42>>
```

</details>

### Step 638: `Stuckimp: stall (the session stops reading)`

Passes: stock 0, port 0 (ran 0).

No output.

### Step 639: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 640: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 641: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 642: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 643: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 644: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 645: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 646: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 647: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 648: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 649: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 650: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 651: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 652: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 653: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 654: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 655: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 656: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 657: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 658: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 659: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 660: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 661: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 662: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 663: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 664: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 665: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 666: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 667: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 668: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 669: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 670: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 671: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 672: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 673: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 674: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 675: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 676: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 677: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 678: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 679: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 680: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 681: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 682: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 683: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 684: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 685: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 686: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 687: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 688: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 689: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 690: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 691: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 692: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 693: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 694: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 695: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 696: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 697: `Stuckimp: mwhere conan`

Passes: stock 1, port 1 (ran 1).

No output.

### Step 698: `Stuckimp: look in box`

Passes: stock 1, port 1 (ran 1).

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has lost his link.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has lost his link.

<<20>>
```

</details>

### Step 699: `Stuckimp: unstall (read to the close)`

Passes: stock 0, port 0 (ran 0).
Read after the stall: stock 944838 bytes, then the server closed it, port 944838 bytes, then the server closed it.

#### Stuckimp

Same on both (2 lines).

<details><summary>output</summary>

```text
[connection closed]

```

</details>

### Step 700: `logs: /Buffer overflow\. Closing\./`

Passes: stock 0, port 0 (ran 0).

#### log /Buffer overflow\. Closing\./

Same on both (2 lines).

<details><summary>output</summary>

```text
Buffer overflow. Closing.

```

</details>

### Step 701: `Witness: look`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Witness

Same on both (10 lines).

<details><summary>output</summary>

```text
A Room in Mud School
  You are in a room in Mud School.  Paintings of the heroic graduates of mud
school adorn the walls. To the west is Furey's Training Room, and to the east
is Zump's Guild Room.  North of you is the next Station of Mud School.
There is a sign on the wall (type 'LOOK SIGN' to read it).
     A small box.
Stuckimp the Supreme Master of War is here.
Afker the Swordpupil is here.

<<20>>
```

</details>

### Step 702: `login Stuckimp`

Passes: stock 4, port 4 (ran 4).

Telnet differs for Stuckimp: stock WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''; port DO TTYPE after 'By what name do you wish to be known? ', DO NAWS after 'By what name do you wish to be known? ', WILL ECHO after 'By what name do you wish to be known? Password: ', WONT ECHO after ''.

#### Witness

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has reconnected.

<<20>>
```

</details>

#### Afker

Same on both (4 lines).

<details><summary>output</summary>

```text

Stuckimp has reconnected.

<<20>>
```

</details>

#### Stuckimp

Same on both (4 lines).

<details><summary>output</summary>

```text
By what name do you wish to be known? Password:
Reconnecting. Type replay to see missed tells.

<<53>>
```

</details>

### Step 703: `Stuckimp: prompt <<%h>>`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).

#### Stuckimp

Same on both (3 lines).

<details><summary>output</summary>

```text
Prompt set to <<%h>>

<<53>>
```

</details>

### Step 704: `Harnessimp: rngstat`

Passes: stock 1 (prompt), port 1 (prompt) (ran 1).
RNG calls stock 95, port 95.
RNG trace: 95 draws in 92 lines on both, the same.

#### Harnessimp

Same on both (3 lines).

<details><summary>output</summary>

```text
RNG calls: N

<<20>>
```

</details>

### Step 705: `final drain`

Passes: stock 60, port 60 (ran 60).
RNG trace: 68 draws in 68 lines on both, the same.
The drain ended after 60 passes with no output.

No output.

## Triage

One row per hunk that is not allowed. Class: DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED (Diff Protocol).

| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |
|---|---|---|---|---|---|---|---|
| - | - | - | - | - | none | | |
